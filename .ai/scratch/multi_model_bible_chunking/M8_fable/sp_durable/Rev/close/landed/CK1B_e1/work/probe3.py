"""Models the receipts record, per lane kind (mirror copies only), and whether the source book pinned a carrier for its merged lanes."""
import collections, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MSP = os.path.join(OUT, "mirror", "M8_fable", "sp_durable")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
jl = lambda rel: [json.loads(x) for x in open(os.path.join(MSP, rel.replace("/", os.sep)), encoding="utf-8").read().split("\n") if x.strip()]
res = {}
for rel in ("Rev/review/rev_review_attempt_receipts.jsonl", "Rev/rev_phase0_attempt_receipts.jsonl", "Rev/rev_writer_attempt_receipts.jsonl"):
    c = collections.Counter()
    for r in jl(rel):
        if r.get("record_kind") == "launch":
            kind = re.sub(r"_?W?\d+[A-Z]?$", "", str(r.get("lane")))
            c[(kind, str(r.get("model")))] += 1
    res[rel] = sorted(("%s on %s" % k, v) for k, v in c.items())
    print(rel, len(res[rel]))
    print("  ", res[rel])
allrows = [r for rel in res for r in jl(rel)]
for tag in ("WBQ", "WBC", "WBF", "PBRW", "PB2", "PB_"):
    hit = sorted({(str(r.get("lane")), str(r.get("model"))) for r in allrows if r.get("record_kind") == "launch" and tag in (str(r.get("lane")) + str(r.get("attempt_id")) + str(r.get("brief")))})
    print("TAG", tag, hit[:8])
for f in ("Rev/review/coverage/ruling_WBQ1.json", "Rev/review/coverage/ruling_WBC.json", "Rev/review/coverage/confirm_WBF.json", "Rev/review/landed/ruling_PB_W1.json"):
    d = json.load(open(os.path.join(MSP, f.replace("/", os.sep)), encoding="utf-8"))
    print("FILE", f, {k: d[k] for k in d if "model" in k.lower()} or "no model key", "attempt", d.get("attempt_id"))
rom = json.load(open(os.path.join(SP, "Rom", "close", "merged_params.v1.json"), encoding="utf-8"))
print("ROM merged pins naming carrier/closer/dry/census:", [p[0] for p in rom["pins"] if re.search(r"grader_models|_close_book|dry|census|check_atlas|gen_proposals|dimension", p[0])])
json.dump(res, open(os.path.join(OUT, "work", "facts3.json"), "w", encoding="utf-8", newline="\n"), indent=1)
