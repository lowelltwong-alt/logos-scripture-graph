"""T611: the campaign status refresher honours post-close repair receipts."""
import hashlib
import importlib.util
import json
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "docs" / "bible-chunking-campaign" / "refresh_campaign_status.py"


def _load():
    spec = importlib.util.spec_from_file_location("refresh_campaign_status", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _setup(tmp_path, rows_post, pin_current=True):
    chunks = tmp_path / "book_chunks" / "Job" / "chunks.jsonl"
    chunks.parent.mkdir(parents=True)
    chunks.write_bytes(b'{"a": 1}\n{"a": 2}\n')
    digest = hashlib.sha256(chunks.read_bytes()).hexdigest() if pin_current else "0" * 64
    receipts = tmp_path / "receipts"
    receipts.mkdir()
    (receipts / "OW2_repairs_Job.v1.json").write_text(
        json.dumps({"shipped_corpus": {"post_sha256": digest, "rows_post": rows_post}}), encoding="utf-8"
    )


def test_repair_receipt_pinning_current_corpus_is_used(tmp_path, monkeypatch):
    mod = _load()
    _setup(tmp_path, 2)
    monkeypatch.setattr(mod, "M8", str(tmp_path))
    assert mod.post_repair_rows("Job") == 2


def test_repair_receipt_not_pinning_current_corpus_is_ignored(tmp_path, monkeypatch):
    mod = _load()
    _setup(tmp_path, 2, pin_current=False)
    monkeypatch.setattr(mod, "M8", str(tmp_path))
    assert mod.post_repair_rows("Job") is None


def test_missing_repair_receipt_is_ignored(tmp_path, monkeypatch):
    mod = _load()
    monkeypatch.setattr(mod, "M8", str(tmp_path))
    assert mod.post_repair_rows("Gen") is None
