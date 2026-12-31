import json, re, sys, base64, subprocess
from pathlib import Path
D = Path(sys.argv[1]); R = sys.argv[2]; j = json.loads((D / "main_tree.json").read_text(encoding="utf-8")); P = ".ai/scratch/multi_model_bible_chunking/M8_fable/"
B = {x["path"][len(P):]: x["sha"] for x in j["tree"] if x["path"].startswith(P) and x["type"] == "blob"}
books = sorted({t.split("/")[1].split(".")[0] for t in B if t.startswith("book_chunks/") and t.endswith(".jsonl")}); full = {t.split("/")[1][:-16] for t in B if re.match(r"receipts/[^/]+_completion\.json$", t)}
lean = [b for b in books if b not in full]; print("books with rows on main", len(books), "| lean", len(lean), lean)
print("lean receipts", [t for t in B if t.startswith("receipts/") and any(re.match(r"receipts/%s[_.]" % b, t) for b in lean)][:30])
print("reviews kept", {b: sum(("sp_durable/%s/%s" % (b, f)) in B for f in ("review.json", "confirm.json", "NOTES.md")) for b in lean})
print("lean files", [t for t in B if "lean" in t.lower()][:20])
for t, s in B.items():
    if t.endswith("lean_close_book.py") or t == "LEAN_BOOK_PROCESS.v1.md":
        r = subprocess.run(["gh", "api", "repos/%s/git/blobs/%s" % (R, s)], capture_output=True); x = json.loads(r.stdout); Path(D / ("main_" + t.split("/")[-1])).write_bytes(base64.b64decode(x["content"])); print("saved", t, s[:12], x["size"])
