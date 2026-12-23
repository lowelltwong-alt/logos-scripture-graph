#!/usr/bin/env python3
"""Validate where every source we hold came from (T990 provenance).

Reads every data/raw/**/source_manifest.yaml (read-only) and checks that each one
says who published the source, where it was retrieved, when, under what licence,
with which checksum, and that the archive on disk matches that checksum. A small
supplement (config/sources/source_provenance_supplement.yaml) may fill a field a
manifest lacks, each fill carrying its basis and task id; it may never override a
manifest.

load_provenance() is the one reader other code uses (the custody graph builder
builds its SourceCopy nodes from it, so nothing is hard-coded).

Non-authorizing: it reads files and reports; it never edits data.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
RAW_REL = Path("data") / "raw"
SUPPLEMENT_REL = Path("config") / "sources" / "source_provenance_supplement.yaml"

SUPPLEMENT_KEYS = ("publisher", "attribution", "download_url", "license_url", "citation")
SHA256 = re.compile(r"^[a-fA-F0-9]{64}$")
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2})?)?$")
HTTPS = re.compile(r"^https://[^\s/]+\S*$")
# Fields every held copy must state after the supplement is applied.
REQUIRED = ("id", "title", "source_url", "publisher", "downloaded_at", "sha256", "license", "attribution")
# Fields mirrored onto a SourceCopy node (manifest spellings).
MIRRORED = ("title", "source_url", "download_url", "publisher", "downloaded_at", "sha256",
            "license", "license_url", "attribution", "size_bytes", "resolved_commit")


def _load(path: Path) -> Any:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def manifest_paths(root: Path) -> list[Path]:
    return sorted((root / RAW_REL).glob("**/source_manifest.yaml"))


def _blank(value: Any) -> bool:
    return value is None or (isinstance(value, str) and not value.strip())


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def archive_not_stored_in_git(manifest: dict) -> bool:
    """The repo's own marker for an archive that is legitimately absent.

    Manifests that cannot ship the archive say so with source_text_storage_allowed:
    false, or a storage_mode that is not a stored one. Today every manifest stores
    its archive, so this is a guard for future rights-limited sources.
    """
    if manifest.get("source_text_storage_allowed") is False:
        return True
    mode = str(manifest.get("storage_mode") or "")
    return bool(mode) and not mode.startswith("library_stored")


def citation_for(rec: dict) -> str:
    date = str(rec.get("downloaded_at") or "")[:10]
    sha = str(rec.get("sha256") or "")[:12]
    return (f"{rec.get('title')}. {str(rec.get('publisher') or '').rstrip('.')}. {rec.get('source_url')} "
            f"(retrieved {date}; sha256 {sha}; licence {rec.get('license')})")


def load_supplement(root: Path) -> dict[str, dict]:
    path = root / SUPPLEMENT_REL
    if not path.is_file():
        return {}
    return (_load(path) or {}).get("entries") or {}


def _merge(root: Path, mpath: Path, supplement: dict[str, dict], errors: list[str]) -> dict:
    """One record: the manifest plus any supplement fills, with provenance of each fill."""
    rel = mpath.relative_to(root).as_posix()
    manifest = _load(mpath) or {}
    rec = dict(manifest)
    rec["manifest_path"] = rel
    rec["supplemented"] = {}
    entry = supplement.get(rel) or {}
    for key, spec in entry.items():
        if key not in SUPPLEMENT_KEYS:
            errors.append(f"supplement {rel}: key {key!r} is not allowed (allowed: {', '.join(SUPPLEMENT_KEYS)})")
            continue
        if not isinstance(spec, dict) or _blank(spec.get("value")):
            errors.append(f"supplement {rel}: {key} needs a value")
            continue
        for need in ("basis", "task_id"):
            if _blank(spec.get(need)):
                errors.append(f"supplement {rel}: {key} needs {need}")
        if key != "citation" and not _blank(manifest.get(key)):
            errors.append(f"supplement {rel}: {key} overrides a value the manifest already has (stale supplement)")
            continue
        rec[key] = spec["value"]
        rec["supplemented"][key] = {"basis": spec.get("basis"), "task_id": spec.get("task_id")}
    if _blank(rec.get("citation")):
        rec["citation"] = citation_for(rec)
    decision = manifest.get("owner_rights_decision")
    if isinstance(decision, dict) and decision.get("record"):
        rec["rights_decision_ref"] = decision["record"]
    return rec


def load_provenance(root: Path = ROOT) -> dict[str, dict]:
    """Return {manifest id: record} for every source manifest, supplement applied.

    Each record has the manifest's own spellings (title, source_url, download_url,
    publisher, downloaded_at, sha256, license, license_url, attribution, size_bytes,
    resolved_commit, archive_path), plus manifest_path (repo-relative, posix),
    citation (deterministic, or the supplement's), rights_decision_ref and
    supplemented (field -> basis). Reads files only; raises ValueError on a
    duplicate manifest id.
    """
    supplement = load_supplement(root)
    out: dict[str, dict] = {}
    for mpath in manifest_paths(root):
        rec = _merge(root, mpath, supplement, [])
        mid = rec.get("id")
        if mid in out:
            raise ValueError(f"duplicate source manifest id {mid!r}")
        out[mid] = rec
    return out


def check(root: Path = ROOT, *, verify_archives: bool = True) -> tuple[list[str], list[str]]:
    """Return (errors, warnings)."""
    errors: list[str] = []
    warnings: list[str] = []
    supplement = load_supplement(root)
    existing = {p.relative_to(root).as_posix() for p in manifest_paths(root)}
    for rel in supplement:
        if rel not in existing:
            errors.append(f"supplement {rel}: names a manifest that does not exist")
    ids: set[Any] = set()
    for mpath in manifest_paths(root):
        rec = _merge(root, mpath, supplement, errors)
        rel = rec["manifest_path"]
        for key in REQUIRED:
            if _blank(rec.get(key)):
                errors.append(f"{rel}: missing {key}")
        if rec.get("id") in ids:
            errors.append(f"{rel}: duplicate id {rec.get('id')!r}")
        ids.add(rec.get("id"))
        if not _blank(rec.get("source_url")) and not HTTPS.match(str(rec["source_url"])):
            errors.append(f"{rel}: source_url must be an https URL")
        if not _blank(rec.get("downloaded_at")) and not ISO_DATE.match(str(rec["downloaded_at"])):
            errors.append(f"{rel}: downloaded_at {rec['downloaded_at']!r} is not an ISO date or datetime")
        if not _blank(rec.get("sha256")) and not SHA256.match(str(rec["sha256"])):
            errors.append(f"{rel}: sha256 must be 64 hex characters")
        archive_rel = rec.get("archive_path")
        if _blank(archive_rel):
            errors.append(f"{rel}: missing archive_path")
        else:
            archive = root / str(archive_rel)
            if not archive.is_file():
                msg = f"{rel}: archive {archive_rel} is not on disk"
                if archive_not_stored_in_git(rec):
                    warnings.append(msg + " (manifest marks it as not stored in git)")
                else:
                    errors.append(msg)
            elif verify_archives and SHA256.match(str(rec.get("sha256") or "")):
                if _sha256_file(archive) != str(rec["sha256"]).lower():
                    errors.append(f"{rel}: archive sha256 does not match the manifest")
        for key in ("download_url", "license_url"):
            if _blank(rec.get(key)):
                warnings.append(f"{rel}: no {key}")
            elif not HTTPS.match(str(rec[key])):
                warnings.append(f"{rel}: {key} is not an https URL")
        if not isinstance(rec.get("owner_rights_decision"), dict):
            warnings.append(f"{rel}: no owner_rights_decision")
        if _blank(rec.get("task_id")):
            warnings.append(f"{rel}: no task_id")
        if rec.get("format") == "repository_zip" and _blank(rec.get("resolved_commit")):
            warnings.append(f"{rel}: repository zip without resolved_commit")
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("root", nargs="?", default=str(ROOT), help="repository root (default: this repo)")
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    ap.add_argument("--json", action="store_true", help="print load_provenance() as JSON and exit")
    ap.add_argument("--skip-archive-hash", action="store_true", help="do not hash archives")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    if args.json:
        print(json.dumps(load_provenance(root), indent=2, sort_keys=True, ensure_ascii=False, default=str))
        return 0
    errors, warnings = check(root, verify_archives=not args.skip_archive_hash)
    if args.strict:
        errors, warnings = errors + warnings, []
    for w in warnings:
        print(f"WARN: {w}")
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    n = len(manifest_paths(root))
    print(f"Source provenance OK: {n} manifests, {len(warnings)} warnings")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
