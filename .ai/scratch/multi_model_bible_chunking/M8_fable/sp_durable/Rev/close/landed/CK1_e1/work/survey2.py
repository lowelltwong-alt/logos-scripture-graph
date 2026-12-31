"""Second survey: top-level shapes of the Revelation records the close generators read (exact paths from pinned files)."""
import json, re, hashlib
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
FILES = ["Rev/close/reviewed_book_changes.v1.json", "Rev/review/landed/fixup_W3_changes.json", "Rev/review/landed/fixup_W5_changes.json",
         "Rev/review/landed/ruling_PB_W1.json", "Rev/review/coverage/ruling_WBQ1.json", "Rev/review/coverage/ruling_WBC.json",
         "Rev/review/coverage/confirm_WBF.json", "Rev/review/coverage/confirm_WBF_followup.json"]


def brief(v):
    if isinstance(v, dict):
        return "{%d: %s}" % (len(v), ",".join(list(v)[:8]))
    if isinstance(v, list):
        return "[%d]%s" % (len(v), (" " + brief(v[0])[:140]) if v else "")
    return json.dumps(v, ensure_ascii=False)[:90]


for rel in FILES:
    b = (SP / rel).read_bytes()
    d = json.loads(b.decode("utf-8"))
    print("==", rel, hashlib.sha256(b).hexdigest()[:16], len(b))
    for k, v in d.items():
        print("  ", k, brief(v))
for rel in ("Rev/close/gen_reviewed_book_joined_rev.py", "Rev/close/gen_row_id_crosswalk_rev.py"):
    t = (SP / rel).read_text(encoding="utf-8").split("\n")
    print("==", rel)
    for i, s in enumerate(t[:60]):
        if re.search(r"WRITE|OUT ?=|usage|\.jsonl|\.json\"|manifest", s):
            print("  %d: %s" % (i + 1, s[:170]))
rom = json.loads((SP / "Rom/close/close_spec.v1.json").read_bytes().decode("utf-8"))
print("ROM LANES", rom["facts"].get("LANES"), "| ROM CLOSE_EVIDENCE", rom["facts"].get("CLOSE_EVIDENCE_REL"), "| ROM item10", rom["facts"]["TEXT"].get("item10_authority"))
rev = json.loads((SP / "Rev/close/close_spec.v1.json").read_bytes().decode("utf-8"))
print("REV LANES", rev["facts"].get("LANES"), "| NEXT", rev["facts"].get("NEXT_BOOK_EXPECTED"))
print("REV measure", json.dumps(rev["measure"])[:700])
