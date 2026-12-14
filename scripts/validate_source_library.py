#!/usr/bin/env python3
"""Validate the T960 Bible source library under data/raw/library/.

The library holds owner-approved public-domain and open-licence Bible texts and
manuscript transcriptions, stored for future use. They are NOT pipeline input.

Checks, per source directory:
  - exactly source_manifest.yaml plus one declared archive under raw/
  - sha256 and size match the manifest
  - licence is in the Group A allow set (no non-commercial licence ever)
  - owner rights decision recorded; every authority flag false; pipeline_input false
  - licence-filtered packages list their exclusions, and no kept file says "noncommercial"
Also checks the catalogue of non-stored sources (Groups B and C) carries no text.
"""
from __future__ import annotations

import hashlib
import re
import sys
import zipfile
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "data" / "raw" / "library"
CATALOG = ROOT / "data" / "candidate" / "source_catalog" / "bible_source_library_catalog.yaml"

ALLOWED_LICENCES = {"public-domain", "CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0"}
REQUIRED = (
    "id", "title", "language", "source_family", "format", "archive_path", "sha256", "size_bytes",
    "license", "license_url", "source_url", "download_url", "downloaded_at", "attribution",
)
NC = re.compile(rb"noncommercial|by-nc", re.I)


class SourceLibraryError(ValueError):
    pass


def _sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def validate_manifest(src_dir: Path, root: Path = ROOT) -> dict[str, Any]:
    rel = src_dir.relative_to(root).as_posix()
    mpath = src_dir / "source_manifest.yaml"
    if not mpath.is_file():
        raise SourceLibraryError(f"{rel}: missing source_manifest.yaml")
    m = yaml.safe_load(mpath.read_text(encoding="utf-8")) or {}
    for k in REQUIRED:
        if m.get(k) in (None, ""):
            raise SourceLibraryError(f"{rel}: missing {k}")
    if m["id"] != src_dir.name:
        raise SourceLibraryError(f"{rel}: id must equal directory name")
    if m["license"] not in ALLOWED_LICENCES:
        raise SourceLibraryError(f"{rel}: licence {m['license']!r} is not allowed in Git (Group A only)")
    if m.get("rights_group") != "A_storable_in_git":
        raise SourceLibraryError(f"{rel}: rights_group must be A_storable_in_git")
    dec = m.get("owner_rights_decision") or {}
    if not dec.get("decided_by") or not dec.get("decided_at"):
        raise SourceLibraryError(f"{rel}: owner_rights_decision must name who decided and when")
    if m.get("pipeline_input") is not False:
        raise SourceLibraryError(f"{rel}: pipeline_input must be false")
    auth = m.get("authority")
    if not isinstance(auth, dict) or not auth or any(v is not False for v in auth.values()):
        raise SourceLibraryError(f"{rel}: every authority flag must be false")
    archive = root / m["archive_path"]
    if archive.parent != src_dir / "raw" or not archive.is_file():
        raise SourceLibraryError(f"{rel}: archive must exist under {rel}/raw/")
    files = {p for p in src_dir.rglob("*") if p.is_file()}
    extra = files - {mpath, archive}
    if extra:
        raise SourceLibraryError(f"{rel}: unexpected files: " + ", ".join(sorted(p.name for p in extra)))
    if archive.stat().st_size != int(m["size_bytes"]):
        raise SourceLibraryError(f"{rel}: size does not match manifest")
    if _sha(archive) != m["sha256"]:
        raise SourceLibraryError(f"{rel}: sha256 does not match manifest")
    pack = m.get("packaging") or {}
    if m["source_family"] == "manuscript_transcription":
        with zipfile.ZipFile(archive) as z:
            for name in z.namelist():
                if name.lower().endswith(".xml") and NC.search(z.read(name)):
                    raise SourceLibraryError(f"{rel}: {name} carries a non-commercial licence statement")
        if pack.get("kind") == "licence_filtered_subset":
            for k in ("upstream_archive", "upstream_sha256", "excluded_files", "kept_files"):
                if k not in pack:
                    raise SourceLibraryError(f"{rel}: filtered package must record {k}")
    return m


def validate_catalog(path: Path = CATALOG) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if data.get("object_type") != "bible_source_library_catalog":
        raise SourceLibraryError(f"{path.name}: object_type is wrong")
    for e in data.get("sources") or []:
        g = e.get("rights_group")
        if g not in {"A_storable_in_git", "B_noncommercial_private_external_only", "C_reference_link_only"}:
            raise SourceLibraryError(f"catalog {e.get('id')}: bad rights_group {g!r}")
        if g != "A_storable_in_git" and e.get("stored_in_git") is not False:
            raise SourceLibraryError(f"catalog {e.get('id')}: group {g} must have stored_in_git: false")
        if "text" in e or "body" in e:
            raise SourceLibraryError(f"catalog {e.get('id')}: catalogue entries carry no text")
    return data


def validate(root: Path = ROOT) -> list[dict[str, Any]]:
    lib = root / "data" / "raw" / "library"
    if not lib.exists():
        return []
    out = []
    for d in sorted(p for p in lib.iterdir() if p.is_dir()):
        out.append(validate_manifest(d, root))
    stray = [p for p in lib.iterdir() if p.is_file() and p.name != "README.md"]
    if stray:
        raise SourceLibraryError("unexpected files in data/raw/library: " + ", ".join(p.name for p in stray))
    cat = root / "data" / "candidate" / "source_catalog" / "bible_source_library_catalog.yaml"
    if cat.exists():
        data = validate_catalog(cat)
        stored = {e["id"] for e in data.get("sources") or [] if e.get("rights_group") == "A_storable_in_git" and e.get("stored_in_git")}
        missing = stored - {m["id"] for m in out}
        if missing:
            raise SourceLibraryError("catalog lists stored sources with no library directory: " + ", ".join(sorted(missing)))
    return out


def main() -> int:
    try:
        out = validate()
    except SourceLibraryError as exc:
        print(f"SOURCE LIBRARY VALIDATION FAILED: {exc}")
        return 1
    print(f"Source library validation passed ({len(out)} sources).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
