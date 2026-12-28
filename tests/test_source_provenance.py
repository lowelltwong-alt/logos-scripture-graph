"""Tests for scripts/validate_source_provenance.py (T990 provenance)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest
import yaml

from scripts import validate_source_provenance as sp

ARCHIVE = b"archive bytes"
SHA = hashlib.sha256(ARCHIVE).hexdigest()


def _manifest(**over):
    m = {
        "id": "demo", "title": "Demo Text", "source_family": "bible_translation",
        "format": "USFM", "license": "public-domain", "attribution": "Demo, via Example",
        "source_url": "https://example.org/demo", "download_url": "https://example.org/demo.zip",
        "license_url": "https://example.org/licence", "publisher": "Example Press",
        "downloaded_at": "2026-12-09T19:20:00+00:00", "sha256": SHA, "size_bytes": len(ARCHIVE),
        "archive_path": "data/raw/demo/raw/demo.zip", "task_id": "T1", "status": "verified",
        "owner_rights_decision": {"record": "docs/decisions/x.md"},
    }
    m.update(over)
    return {k: v for k, v in m.items() if v is not None}


def _write(root: Path, manifest: dict, supplement: dict | None = None, archive: bytes | None = ARCHIVE,
           name: str = "demo") -> None:
    d = root / "data" / "raw" / name
    (d / "raw").mkdir(parents=True, exist_ok=True)
    (d / "source_manifest.yaml").write_text(yaml.safe_dump(manifest), encoding="utf-8")
    if archive is not None:
        (root / manifest["archive_path"]).write_bytes(archive)
    if supplement is not None:
        out = root / sp.SUPPLEMENT_REL
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(yaml.safe_dump({"entries": supplement}), encoding="utf-8")


MANIFEST_REL = "data/raw/demo/source_manifest.yaml"


def _fill(key: str, value: str) -> dict:
    return {MANIFEST_REL: {key: {"value": value, "basis": "stated in the manifest text", "task_id": "T990"}}}


def test_repository_passes():
    errors, _warnings = sp.check(sp.ROOT)
    assert errors == []


def test_main_ok_on_repository(capsys):
    assert sp.main([]) == 0
    assert "Source provenance OK" in capsys.readouterr().out


def test_clean_fixture_has_no_errors_or_warnings(tmp_path):
    _write(tmp_path, _manifest())
    assert sp.check(tmp_path) == ([], [])


@pytest.mark.parametrize("key", ["id", "title", "source_url", "publisher", "downloaded_at", "sha256",
                                 "license", "attribution"])
def test_missing_required_field_is_an_error(tmp_path, key):
    _write(tmp_path, _manifest(**{key: None, "sha256": None if key == "sha256" else SHA}), archive=ARCHIVE)
    errors, _ = sp.check(tmp_path)
    assert any(f"missing {key}" in e for e in errors), errors


def test_bad_sha256_format(tmp_path):
    _write(tmp_path, _manifest(sha256="abc123"))
    errors, _ = sp.check(tmp_path)
    assert any("64 hex" in e for e in errors)


def test_bad_date_and_url(tmp_path):
    _write(tmp_path, _manifest(downloaded_at="yesterday", source_url="http://example.org/x"))
    errors, _ = sp.check(tmp_path)
    assert any("ISO date" in e for e in errors) and any("https" in e for e in errors)


def test_missing_publisher_fails_without_supplement_and_passes_with(tmp_path):
    _write(tmp_path, _manifest(publisher=None))
    assert any("missing publisher" in e for e in sp.check(tmp_path)[0])
    _write(tmp_path, _manifest(publisher=None), supplement=_fill("publisher", "Example Press"))
    assert sp.check(tmp_path)[0] == []
    rec = sp.load_provenance(tmp_path)["demo"]
    assert rec["publisher"] == "Example Press"
    assert rec["supplemented"]["publisher"]["task_id"] == "T990"
    assert "Example Press" in rec["citation"]


def test_supplement_may_not_override_the_manifest(tmp_path):
    _write(tmp_path, _manifest(), supplement=_fill("publisher", "Someone Else"))
    errors, _ = sp.check(tmp_path)
    assert any("overrides" in e for e in errors), errors
    assert sp.load_provenance(tmp_path)["demo"]["publisher"] == "Example Press"


def test_supplement_for_missing_manifest(tmp_path):
    _write(tmp_path, _manifest(), supplement={"data/raw/ghost/source_manifest.yaml":
                                              {"publisher": {"value": "X", "basis": "b", "task_id": "T990"}}})
    errors, _ = sp.check(tmp_path)
    assert any("does not exist" in e for e in errors)


def test_supplement_needs_basis_task_and_allowed_key(tmp_path):
    _write(tmp_path, _manifest(publisher=None), supplement={MANIFEST_REL: {
        "publisher": {"value": "Example Press"}, "sha256": {"value": "x", "basis": "b", "task_id": "T990"}}})
    errors, _ = sp.check(tmp_path)
    assert any("publisher needs basis" in e for e in errors)
    assert any("publisher needs task_id" in e for e in errors)
    assert any("not allowed" in e for e in errors)


def test_archive_mismatch_and_missing(tmp_path):
    _write(tmp_path, _manifest(), archive=b"tampered")
    assert any("does not match" in e for e in sp.check(tmp_path)[0])
    assert sp.check(tmp_path, verify_archives=False)[0] == []
    (tmp_path / "data/raw/demo/raw/demo.zip").unlink()
    assert any("not on disk" in e for e in sp.check(tmp_path)[0])


def test_archive_not_stored_in_git_is_a_warning(tmp_path):
    _write(tmp_path, _manifest(source_text_storage_allowed=False), archive=None)
    errors, warnings = sp.check(tmp_path)
    assert errors == []
    assert any("not stored in git" in w for w in warnings)


def test_warnings_pass_but_strict_fails(tmp_path, capsys):
    _write(tmp_path, _manifest(download_url=None, license_url=None, task_id=None, owner_rights_decision=None,
                               format="repository_zip"))
    errors, warnings = sp.check(tmp_path)
    assert errors == []
    joined = " | ".join(warnings)
    for expected in ("no download_url", "no license_url", "no owner_rights_decision", "no task_id", "resolved_commit"):
        assert expected in joined
    assert sp.main([str(tmp_path)]) == 0
    assert sp.main([str(tmp_path), "--strict"]) == 1
    assert "FAIL" in capsys.readouterr().err


def test_citation_is_deterministic_and_overridable(tmp_path):
    _write(tmp_path, _manifest())
    first = sp.load_provenance(tmp_path)["demo"]["citation"]
    assert first == sp.load_provenance(tmp_path)["demo"]["citation"]
    assert first == (f"Demo Text. Example Press. https://example.org/demo "
                     f"(retrieved 2026-12-09; sha256 {SHA[:12]}; licence public-domain)")
    _write(tmp_path, _manifest(), supplement=_fill("citation", "Demo Text, as the owner wants it cited"))
    assert sp.load_provenance(tmp_path)["demo"]["citation"] == "Demo Text, as the owner wants it cited"


def test_load_provenance_on_repository_and_json(capsys):
    prov = sp.load_provenance()
    assert {"eng-kjv1769", "lat-vulgate-clementine", "tanach_us_uxlc", "sblgnt", "grc-lxx-brenton",
            "grc-tischendorf8"} <= set(prov)
    for rec in prov.values():
        assert rec["publisher"] and rec["citation"] and rec["manifest_path"].startswith("data/raw/")
    assert prov["tanach_us_uxlc"]["supplemented"]["publisher"]["basis"]
    assert sp.main(["--json"]) == 0
    assert "eng-kjv1769" in json.loads(capsys.readouterr().out)


def test_supplement_fills_only_missing_fields_in_the_repository():
    supplement = sp.load_supplement(sp.ROOT)
    assert supplement
    for rel, entry in supplement.items():
        manifest = yaml.safe_load((sp.ROOT / rel).read_text(encoding="utf-8"))
        for key, spec in entry.items():
            assert key in sp.SUPPLEMENT_KEYS
            assert spec["basis"] and spec["task_id"] == "T990"
            assert not manifest.get(key), (rel, key)


def test_citation_does_not_double_the_publisher_full_stop():
    cite = sp.citation_for({"title": "T", "publisher": "Tanach.us Inc.", "source_url": "https://x.org",
                            "downloaded_at": "2026-12-09", "sha256": SHA, "license": "L"})
    assert "Inc.. " not in cite and cite.startswith("T. Tanach.us Inc. https://x.org")
