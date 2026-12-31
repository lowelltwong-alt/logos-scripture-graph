"""Make append_find_row.py (DTF2 recorder) from append_confirm_row.py, in scratch. Every change is an exact counted replacement."""
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); s = (SP / "Rom/review/append_confirm_row.py").read_text(encoding="utf-8")
R = [('"""Receipt rows for the one blind confirm lane after the close (OW-40 rule 3; Sonnet by the coordinating session\'s choice), on rom_review_attempt_receipts.jsonl.\nMade 2026-12-22 from append_judge_row.py, which stays as it is.',
      '"""Receipt rows for the one find-test reader after the close (OW-54 item 4, "yes I approve all four", 2026-12-21T15:26:58.774Z; Sonnet by the coordinating session\'s choice), on rom_review_attempt_receipts.jsonl.\nMade 2026-12-22 from append_confirm_row.py, which stays as it is; the lanes stand in dtf2/find_lanes.v1.json.', 1),
     ('HERE / "rejudge" / "tf7" / "confirm_lanes.v1.json"', 'HERE / "dtf2" / "find_lanes.v1.json"', 1),
     ('"confirm_" + a.lane', '"find_" + a.lane', 2),
     ("as the one blind confirm reader, by OW-40 rule 3", "as the one find-test reader, by OW-54 item 4", 1),
     ("OW-40 rule 3 after-close grant", "OW-54 item 4 after-close grant", 1),
     ('"one blind confirm reader (not a BOSS ruling), by OW-40 rule 3"', '"one find-test reader (not a judge and not a BOSS ruling), by OW-54 item 4"', 1),
     ('"per": "OW-40 rule 3"', '"per": "OW-54 item 4"', 1)]
for a, b, k in R:
    assert s.count(a) == k, (a[:50], s.count(a)); s = s.replace(a, b)
assert "OW-40" not in s.split('"""', 2)[2], "OW-40 left in code"
Path("append_find_row.py").write_bytes(s.encode()); print("ok", len(s))
