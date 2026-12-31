"""Facts measured in the mirror only (OUT/mirror/M8). Prints short slices."""
import ast, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B"
ROOT = os.path.join(OUT, "mirror", "M8"); MSP = os.path.join(ROOT, "sp_durable")
rd = lambda rel: open(os.path.join(MSP, rel.replace("/", os.sep)), "rb").read().decode("utf-8")
jl = lambda rel: [json.loads(x) for x in rd(rel).split("\n") if x.strip()]
facts = {}
# 1. the duty sentence
lp = json.loads(rd("Rev/close/lane_params.v1.json"))
sys.path.insert(0, os.path.join(MSP, "campaign", "close_kit"))
import ruling_duties
said, n = ruling_duties.found(os.path.join(MSP, "Rev", "review"), "rev", lp["rulings"])
for s in said:
    f = lp["rulings"][int(s["round"][1:]) - 1]
    d = json.loads(rd(f))
    idx = int(s["where"].split("/")[2])
    print("DUTY", s["round"], f, s["where"], s["sha256"][:12])
    print("  ENTRY", json.dumps(d["unresolved_uncertainty"][idx], ensure_ascii=False)[:1500])
    facts["duty"] = {"file": f, "where": s["where"], "sha256": s["sha256"], "text": s["text"], "entry": d["unresolved_uncertainty"][idx]}
# 2. support frame
rows = jl("Rev/rows_v1_final.jsonl")
read = {"L1": set(), "L1F": set()}; defect = {"L1": {}, "L1F": {}}
for L in read:
    for i in range(1, 11):
        d = json.loads(rd("Rev/review/landed/lens_%s_W%d.json" % (L, i)))
        p = d["rows_file"]["path"].replace("\\", "/"); p = p[p.index("sp_durable/") + 11:] if "sp_durable/" in p else p
        span = {r["decision_id"]: r["span"] for r in jl(p)}
        for r in d["rows_checked"]:
            read[L].add(span[r["row_id"]])
        for f in d["findings"]:
            if f.get("kind") == "DEFECT" and f.get("row_id") in span:
                defect[L].setdefault(span[f["row_id"]], []).append("%s W%d %s" % (L, i, f.get("id") or f.get("finding_id") or f.get("row_id")))
both = read["L1"] & read["L1F"]; bad = set(defect["L1"]) | set(defect["L1F"])
frame = sorted(r["decision_id"] for r in rows if r["span"] in both and r["span"] not in bad)
f1 = sorted(r["decision_id"] for r in rows if r["span"] in read["L1"] and r["span"] not in defect["L1"])
print("FRAME", len(frame), "L1", len(f1), "sample", len(frame[::5]), frame[::5])
for r in rows:
    if r["decision_id"] in set(f1) - set(frame):
        s = r["span"]
        print("  L1-ONLY", r["decision_id"], s, "L1F read" if s in read["L1F"] else "L1F did not read this span", defect["L1F"].get(s))
print("  not-both", sorted(r["decision_id"] for r in rows if r["span"] not in both), "defect rows", len([r for r in rows if r["span"] in bad]))
print("  conf", {c: sum(1 for r in rows if r["confidence"] == c) for c in sorted({r["confidence"] for r in rows})})
# 3. decision trail names anywhere in the mirror (a walk of my own mirror)
hits = {}
for dp, dn, fn in os.walk(ROOT):
    for f in fn:
        p = os.path.join(dp, f)
        if os.path.getsize(p) > 3_000_000 or not f.endswith((".json", ".py", ".md", ".jsonl", ".txt")):
            continue
        t = open(p, "rb").read().decode("utf-8", "replace")
        for m in re.finditer(r"[\w./\\-]*(?:disputes|decision_index|decision_trail)[\w./\\-]*", t):
            hits.setdefault(m.group(0), set()).add(os.path.relpath(p, MSP))
for k in sorted(hits)[:60]:
    print("TRAIL", k, "<-", sorted(hits[k])[:3], len(hits[k]))
print("REV top", sorted(os.listdir(os.path.join(MSP, "Rev"))))
print("REV close", sorted(os.listdir(os.path.join(MSP, "Rev", "close"))))
print("REV review", [x for x in sorted(os.listdir(os.path.join(MSP, "Rev", "review"))) if not x.startswith(("BRIEF_", "launch_message", "lane_spec"))][:60])
# 4. E-65 words
src = rd("Rev/review/build_close_launch_rev.py")
OB = None
for nd in ast.parse(src).body:
    if isinstance(nd, ast.Assign) and getattr(nd.targets[0], "id", None) == "OTHER_BOOK":
        OB = eval(compile(ast.Expression(nd.value), "x", "eval"), {"re": re})
words = ["Mark", "Acts", "Job", "Ruth", "Kings", "Psalm", "Psalms", "Numbers", "Judges", "Jonah", "Hebrews", "Song", "John", "Titus", "Jude", "Revelation"]
print("OB", {w: bool(OB.search(w)) for w in words})
NEW = re.compile(r"\b(?:Mark|Acts|Job|Ruth|Kings|Psalm)\b")
for rel in ["campaign/close_kit/task_D1.md", "campaign/close_kit/task_D2.md", "campaign/close_kit/task_D3.md", "campaign/close_kit/task_D5.md",
            "campaign/close_kit/task_MERGED.md", "Rev/review/BRIEF_CLOSE.template.md", "Rev/review/task_MERGED_rev_addendum.md",
            "Rev/close/lane_params.v1.json", "Rev/close/gen_merged_params_rev.py", "campaign/close_kit/close_kit_lanes.v1.json",
            "campaign/close_kit/make_merged_lanes.py"]:
    t = rd(rel)
    print("NEWWORDS", rel, [(m.group(0), t[max(0, m.start() - 30):m.end() + 20].replace("\n", " ")) for m in NEW.finditer(t)][:4],
          "CK1list", [m.group(0) for m in OB.finditer(t)][:6])
# 5. receipts
rc = jl("Rev/review/rev_review_attempt_receipts.jsonl")
comp = [r for r in rc if r.get("record_kind") == "completion"]; la = [r for r in rc if r.get("record_kind") == "launch"]
print("RCPT rows", len(rc), "completions", len(comp), "with tool_uses", sum("tool_uses" in r for r in comp), "with tokens_notification_unit",
      sum("tokens_notification_unit" in r for r in comp), "launch with output_dir", sum("output_dir" in r for r in la), "of", len(la))
print("  last completion keys", sorted(comp[-1]))
print("  launch models", sorted({str(r.get("model")) for r in la}))
# 6. build_launch constants
bl = rd("Rev/phase0_lanes/build_launch.py")
for nd in ast.parse(bl).body:
    if isinstance(nd, ast.Assign) and getattr(nd.targets[0], "id", None) in ("OPUS_LINE", "OPUS_CHECK_LINE", "FABLE_CHECK_LINE", "FABLE_BOSS_LINE", "FABLE_ARCH_LINE", "MESSAGE"):
        v = ast.literal_eval(nd.value)
        if nd.targets[0].id == "MESSAGE":
            print("MESSAGE fields", sorted(set(re.findall(r"\{(\w+)\}", v))), len(v))
        else:
            print(nd.targets[0].id, "=", v)
# 7. carrier
c4 = json.loads(rd("campaign/grader_models.v4.json")); spec = json.loads(rd("Rev/close/close_spec.v1.json"))
print("V4 map", json.dumps(c4["book_close_lane_models"]["Rev"]["lanes"]), "facts ok",
      all(c4.get(k) == v for k, v in spec["facts"]["CARRIER_FACTS"].items() if k != "downgrade_statement_sha256"),
      hashlib.sha256(str(c4.get("downgrade_statement", "")).encode()).hexdigest() == spec["facts"]["CARRIER_FACTS"]["downgrade_statement_sha256"])
print("SPEC sha", hashlib.sha256(rd("Rev/close/close_spec.v1.json").encode()).hexdigest()[:12], "TEXT keys", list(spec["facts"]["TEXT"]))
print("item10", spec["facts"]["TEXT"]["item10_authority"])
raw = rd("Rev/close/close_spec.v1.json")
print("spec counts", {k: raw.count(k) for k in ['"CARRIER_REL": "campaign/grader_models.v3.json"', '"CARRIER_GEN_REL": "campaign/gen_grader_models_v3.py"', "grader_models.v3", "OW-25"]})
json.dump(facts, open(os.path.join(OUT, "work", "facts1.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
