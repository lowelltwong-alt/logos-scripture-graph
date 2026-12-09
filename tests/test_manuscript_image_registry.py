"""Tests for the manuscript image registry validator (T940)."""
from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

import pytest

from scripts.validate_manuscript_image_registry import BASE, SCHEMA, validate

JPEG = b"\xff\xd8\xff\xe0" + b"0" * 64


def _row(image_id: str, tier: str, licence: str, commercial: bool, local: str | None) -> dict:
    return {
        "schema_version": "manuscript_image_record.v1",
        "image_id": image_id,
        "tier": tier,
        "witness": {"common_name": "Test papyrus", "sigla": ["P0"], "holding_institution": "Test library",
                    "shelfmark": "Inv. 1", "material": "papyrus", "format": "codex",
                    "languages": ["Greek"], "date_catalog": "3rd century"},
        "image": {"view": "recto", "passage_catalog": None, "passage_status": "not_identified", "caption": "Test"},
        "source": {"object_record_url": "https://example.org/obj"},
        "rights": {"licence_id": licence, "licence_url": "https://creativecommons.org/",
                   "licence_evidence": "test", "licence_evidence_url": "https://example.org/obj",
                   "licence_checked_at": "2026-12-09", "attribution_text": "Test library",
                   "commercial_use_allowed": commercial, "endorsement_implied": False},
        "owner_rights_decision": {"decision_id": "OWNER-IMG-20261209-001", "decided_by": "owner",
                                  "decided_at": "2026-12-09"},
        "asset": {"local_path": local, "fetch_url": "https://example.org/img.jpg"},
        "notes": "",
    }


@pytest.fixture()
def base(tmp_path: Path) -> Path:
    b = tmp_path / "manuscript_images"
    for tier in ("open", "noncommercial", "link_only"):
        (b / tier).mkdir(parents=True)
        (b / tier / "registry.jsonl").write_text("", encoding="utf-8")
    shutil.copy(BASE / "OWNER_RIGHTS_DECISION.yaml", b / "OWNER_RIGHTS_DECISION.yaml")
    shutil.copy(BASE / "noncommercial" / "LICENCE_NOTICE.md", b / "noncommercial" / "LICENCE_NOTICE.md")
    return b


def _write(base: Path, tier: str, rows: list[dict]) -> None:
    (base / tier / "registry.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")


def _add_file(base: Path, tier: str, row: dict) -> None:
    p = base / tier / row["asset"]["local_path"]
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(JPEG)
    row["asset"].update({"bytes": len(JPEG), "sha256": hashlib.sha256(JPEG).hexdigest(), "media_type": "image/jpeg"})


def test_repository_registry_is_valid():
    assert validate() == []


def test_valid_open_and_noncommercial_rows(base):
    o = _row("a", "open", "PDM-1.0", True, "images/a.jpg")
    n = _row("b", "noncommercial", "CC-BY-NC-4.0", False, "images/b.jpg")
    _add_file(base, "open", o)
    _add_file(base, "noncommercial", n)
    _write(base, "open", [o])
    _write(base, "noncommercial", [n])
    assert validate(base, SCHEMA) == []


def test_noncommercial_licence_rejected_in_open_tier(base):
    _write(base, "open", [_row("a", "open", "CC-BY-NC-4.0", False, None)])
    assert any("open tier needs" in e for e in validate(base, SCHEMA))


def test_noncommercial_file_cannot_sit_in_open_folder(base):
    stray = base / "open" / "images" / "stray.jpg"
    stray.parent.mkdir(parents=True)
    stray.write_bytes(JPEG)
    assert any("not referenced" in e for e in validate(base, SCHEMA))


def test_image_outside_tier_folder_rejected(base):
    (base / "loose.jpg").write_bytes(JPEG)
    assert any("outside a tier images/ folder" in e for e in validate(base, SCHEMA))


def test_checksum_mismatch_rejected(base):
    o = _row("a", "open", "CC0-1.0", True, "images/a.jpg")
    _add_file(base, "open", o)
    o["asset"]["sha256"] = "0" * 64
    _write(base, "open", [o])
    assert any("does not match" in e for e in validate(base, SCHEMA))


def test_link_only_cannot_hold_file(base):
    _write(base, "link_only", [_row("a", "link_only", "restricted-institution-terms", False, "images/a.jpg")])
    assert any("link_only rows must not" in e for e in validate(base, SCHEMA))


def test_unknown_owner_decision_rejected(base):
    r = _row("a", "open", "CC0-1.0", True, None)
    r["owner_rights_decision"]["decision_id"] = "OWNER-IMG-20990101-001"
    _write(base, "open", [r])
    assert any("decision not found" in e for e in validate(base, SCHEMA))
