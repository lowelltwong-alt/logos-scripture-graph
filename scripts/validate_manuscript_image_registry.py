#!/usr/bin/env python3
"""Validate the manuscript image registry (T940). Offline; no network.

Checks
- every row matches schemas/manuscript_image_record.schema.json;
- image ids are unique across tiers, and each row sits in the registry of its tier;
- licence class matches tier: ``open`` holds only public-domain / open licences
  that allow commercial use, ``noncommercial`` holds only non-commercial licences,
  ``link_only`` never has a local file;
- every row cites an owner rights decision recorded in OWNER_RIGHTS_DECISION.yaml
  that covers its tier;
- every committed image is referenced by exactly one row in its own tier, matches
  its recorded bytes and SHA-256, and (when given) its expected SHA-256;
- no image file exists anywhere under the registry except in a tier's images/ folder,
  so non-commercial files cannot leak into the open tier;
- the non-commercial tier carries its licence notice.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "data" / "candidate" / "manuscript_images"
SCHEMA = ROOT / "schemas" / "manuscript_image_record.schema.json"
DECISION = BASE / "OWNER_RIGHTS_DECISION.yaml"
TIERS = ("open", "noncommercial", "link_only")
IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp", ".gif", ".jp2"}
OPEN_LICENCES = {"CC0-1.0", "PDM-1.0", "NoC-US", "NKC-1.0", "public-domain-institution-statement", "CC-BY-4.0", "CC-BY-SA-4.0"}
NC_LICENCES = {"CC-BY-NC-4.0", "CC-BY-NC-3.0", "CC-BY-NC-SA-4.0"}


def validate(base: Path = BASE, schema_path: Path = SCHEMA) -> list[str]:
    errors: list[str] = []
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, format_checker=FormatChecker())

    decision_path = base / "OWNER_RIGHTS_DECISION.yaml"
    if not decision_path.exists():
        return [f"missing {decision_path.name}"]
    decision_doc = yaml.safe_load(decision_path.read_text(encoding="utf-8")) or {}
    decisions = {d["decision_id"]: d for d in decision_doc.get("decisions", [])}

    if not (base / "noncommercial" / "LICENCE_NOTICE.md").exists():
        errors.append("noncommercial/LICENCE_NOTICE.md is missing")

    seen: dict[str, str] = {}
    referenced: set[Path] = set()
    for tier in TIERS:
        reg = base / tier / "registry.jsonl"
        if not reg.exists():
            errors.append(f"missing {tier}/registry.jsonl")
            continue
        for n, line in enumerate(reg.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            where = f"{tier}/registry.jsonl:{n}"
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{where}: invalid JSON ({exc})")
                continue
            for err in sorted(validator.iter_errors(row), key=lambda e: list(e.path)):
                errors.append(f"{where}: {'/'.join(map(str, err.path)) or '<row>'}: {err.message}")
            iid = row.get("image_id", f"<line {n}>")
            where = f"{where} ({iid})"
            if iid in seen:
                errors.append(f"{where}: duplicate image_id (also in {seen[iid]})")
            seen[iid] = tier
            if row.get("tier") != tier:
                errors.append(f"{where}: row tier {row.get('tier')!r} is in the {tier} registry")
            rights = row.get("rights") or {}
            lic = rights.get("licence_id")
            if tier == "open" and (lic not in OPEN_LICENCES or rights.get("commercial_use_allowed") is not True):
                errors.append(f"{where}: open tier needs an open licence allowing commercial use, got {lic}")
            if tier == "noncommercial" and (lic not in NC_LICENCES or rights.get("commercial_use_allowed") is not False):
                errors.append(f"{where}: noncommercial tier needs a non-commercial licence, got {lic}")
            dec = decisions.get((row.get("owner_rights_decision") or {}).get("decision_id"))
            if not dec:
                errors.append(f"{where}: owner rights decision not found in OWNER_RIGHTS_DECISION.yaml")
            elif tier not in dec.get("tiers_covered", []):
                errors.append(f"{where}: decision {dec['decision_id']} does not cover tier {tier}")
            asset = row.get("asset") or {}
            local = asset.get("local_path")
            if tier == "link_only":
                if local:
                    errors.append(f"{where}: link_only rows must not have a local file")
                continue
            if not local:
                continue
            path = (base / tier / local).resolve()
            referenced.add(path)
            if not path.exists():
                if asset.get("sha256"):
                    errors.append(f"{where}: recorded file {local} is missing")
                continue
            data = path.read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            if asset.get("sha256") != digest or asset.get("bytes") != len(data):
                errors.append(f"{where}: {local} does not match recorded bytes/sha256")
            if asset.get("expected_sha256") and asset["expected_sha256"] != digest:
                errors.append(f"{where}: {local} does not match expected_sha256 from the source record")

    for path in base.rglob("*"):
        if path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES:
            rel = path.relative_to(base)
            if len(rel.parts) != 3 or rel.parts[0] not in ("open", "noncommercial") or rel.parts[1] != "images":
                errors.append(f"image file outside a tier images/ folder: {rel}")
            elif path.resolve() not in referenced:
                errors.append(f"image file not referenced by any {rel.parts[0]} row: {rel}")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("manuscript image registry: FAIL")
        for e in errors:
            print(f"  - {e}")
        return 1
    counts = {}
    for tier in TIERS:
        reg = BASE / tier / "registry.jsonl"
        counts[tier] = sum(1 for l in reg.read_text(encoding="utf-8").splitlines() if l.strip())
    print(f"manuscript image registry: OK {counts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
