import collections, json
from pathlib import Path
M = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"); SP = M / "sp_durable"
def rows(p):
    try: return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
    except Exception as e: return []
tot = collections.Counter(); low_by = {}
for r in sorted((M / "receipts").glob("*_completion.json")):
    b = r.name[:-16]; f = sorted((M / "book_chunks").glob("%s*" % b)); R = []
    for p in f:
        if p.is_dir(): q = sorted(p.glob("*.jsonl"));  R = max([rows(x) for x in q] or [[]], key=len)
        elif p.suffix == ".jsonl" and not R: R = rows(p)
    why = sum(bool(x.get("boundary_rationale")) for x in R); rej = sum(bool(x.get("strongest_rejected_alternative")) for x in R)
    conf = collections.Counter(str(x.get("confidence")) for x in R); fr = sum(bool(x.get("frontier_flag_considered")) for x in R)
    rv = len(list((M / "reviews").glob("%s*" % b))); sr = (SP / b / "scholar_record").is_dir(); fer = (SP / b / "fable_end_review").is_dir(); cs = (SP / b / "freeze/CYCLE_STATE.md").exists()
    print("%-6s rows %4d why %4d rejected %4d | %s | flagged %d | reviews %d log %s end_review %s scholar %s | %s" % (b, len(R), why, rej, dict(conf.most_common()), fr, rv, "Y" if cs else "-", "Y" if fer else "-", "Y" if sr else "-", f[0].name if f else "NO FILE"))
    tot["books"] += 1; tot["rows"] += len(R); tot["why"] += why; tot["rej"] += rej; tot["low"] += conf.get("low", 0); tot["ml"] += conf.get("medium_low", 0); tot["scholar"] += sr; tot["log"] += cs
print(dict(tot))
