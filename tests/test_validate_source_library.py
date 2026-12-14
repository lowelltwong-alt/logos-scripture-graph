"""T960: source library validator."""
from __future__ import annotations

import shutil
from pathlib import Path

import pytest
import yaml

from scripts.validate_source_library import SourceLibraryError, validate, validate_manifest

ROOT = Path(__file__).resolve().parent.parent
SMALL = "grc-tr-boyd"


def test_committed_library_passes() -> None:
    out = validate(ROOT)
    assert len(out) >= 22
    assert all(m["pipeline_input"] is False for m in out)


def _copy(tmp_path: Path) -> Path:
    src = ROOT / "data" / "raw" / "library" / SMALL
    dst = tmp_path / "data" / "raw" / "library" / SMALL
    shutil.copytree(src, dst)
    return dst


def _edit(d: Path, **changes) -> None:
    p = d / "source_manifest.yaml"
    m = yaml.safe_load(p.read_text(encoding="utf-8"))
    m.update(changes)
    p.write_text(yaml.safe_dump(m, sort_keys=False), encoding="utf-8")


def test_noncommercial_licence_rejected(tmp_path: Path) -> None:
    d = _copy(tmp_path)
    _edit(d, license="CC-BY-NC-4.0")
    with pytest.raises(SourceLibraryError, match="not allowed"):
        validate_manifest(d, tmp_path)


def test_checksum_mismatch_rejected(tmp_path: Path) -> None:
    d = _copy(tmp_path)
    _edit(d, sha256="0" * 64)
    with pytest.raises(SourceLibraryError, match="sha256"):
        validate_manifest(d, tmp_path)


def test_pipeline_input_must_be_false(tmp_path: Path) -> None:
    d = _copy(tmp_path)
    _edit(d, pipeline_input=True)
    with pytest.raises(SourceLibraryError, match="pipeline_input"):
        validate_manifest(d, tmp_path)


def test_stray_file_rejected(tmp_path: Path) -> None:
    d = _copy(tmp_path)
    (d / "raw" / "notes.txt").write_text("x", encoding="utf-8")
    with pytest.raises(SourceLibraryError, match="unexpected"):
        validate_manifest(d, tmp_path)
