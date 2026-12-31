import os, re, json, hashlib

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_close\rev_close_D5"
ev = json.load(open(OUT + r"\work\evidence_checks.json", encoding="utf-8"))
allowed = {f["path"] for f in ev["files_opened"] if f["sha256"]}


def P(rel):
    return os.path.join(M8, rel.replace("/", os.sep))


def J(rel):
    assert rel in allowed, rel
    return json.load(open(P(rel), encoding="utf-8"))


def sh(s, n):
    s = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...[%d]" % len(s)


C = "sp_durable/Rev/review/coverage/"
L = "sp_durable/Rev/review/landed/"
print("## rows: morphology layer")
rows = [json.loads(x) for x in open(SP + r"\Rev\rows_v1_final.jsonl", encoding="utf-8") if x.strip()]
for r in rows:
    for k, v in r.items():
        t = json.dumps(v, ensure_ascii=False)
        for m in re.finditer(r"(?i)morpholog\w*", t):
            a = max(0, m.start() - 110)
            print(" ", r.get("unit_id") or r.get("row_id") or r.get("id"), k, "|", t[a:m.end() + 90].replace("\\n", " "))
print("## summaries")
for rel in (C + "comparison_PBRW2.json", C + "ruling_PBRW2.json", C + "ruling_PBRW4.json", C + "ruling_PBRW4B.json", C + "comparison_PBRW4B.json"):
    d = J(rel)
    print(rel.split("/")[-1], "keys:", list(d.keys())[:30])
    print("  summary:", sh(d.get("summary"), 1100))
print("## partial-reading words in opened json files")
for rel in sorted(allowed):
    if not rel.endswith(".json"):
        continue
    t = open(P(rel), encoding="utf-8").read()
    for pat in (r"157 fields", r"partial reading", r"read only in part", r"read_coverage", r"was shown"):
        for m in list(re.finditer(pat, t))[:2]:
            print(" ", rel.split("/")[-1], "|", t[max(0, m.start() - 160):m.end() + 160].replace("\n", " "))
print("## script-not-pinned rough recount")
n_l = n_r = 0
for rel in sorted(allowed):
    b = rel.split("/")[-1]
    if not (b.startswith("lens_") or b.startswith("ruling_")):
        continue
    d = J(rel)
    hit = any(re.search(r"\.py", u if isinstance(u, str) else json.dumps(u, ensure_ascii=False)) and re.search(r"not pinned|not among|not a pinned|cannot be re-?run|could not (be )?(open|see|re-?run)|not (given|held|available)|unpinned|UNAVAILABLE", u if isinstance(u, str) else json.dumps(u, ensure_ascii=False)) for u in (d.get("unresolved_uncertainty") or []))
    if b.startswith("lens_"):
        n_l += hit
    else:
        n_r += hit
print("  lens packets with such an entry (rough pattern):", n_l, "rulings opened so far with one:", n_r)
print("## proposals log")
lg = [json.loads(x) for x in open(M8 + r"\method_change_proposals.v1.jsonl", encoding="utf-8") if x.strip()]
print("rows", len(lg), "keys", list(lg[0].keys()))
for r in lg:
    a = r.get("adjudication") or {}
    print(" ", r.get("proposal_id"), "|", (a.get("verdict") if isinstance(a, dict) else a), "|", (a.get("rating") if isinstance(a, dict) else ""), "|", r.get("landed_in_version"), "|", sh(r.get("target_section"), 70))
print("  last adjudication keys:", list((lg[-1].get("adjudication") or {}).keys()) if isinstance(lg[-1].get("adjudication"), dict) else lg[-1].get("adjudication"))
print("## proposer notes")
pn = json.load(open(SP + r"\Rev\close\landed\D3_e1\proposer_notes.json", encoding="utf-8"))
print(" boss audit pinned to proposer:", [x["path"][-60:] for x in pn["pinned_inputs_read"] if "boss_audit" in x["path"]])
for o in pn["observations_not_proposed"]:
    print(" OBS:", sh(o, 420))
for o in pn["limits"]:
    print(" LIM:", sh(o, 300))
print("## close gate item 23")
t = open(M8 + r"\CAMPAIGN_CLOSE_GATE.v1.md", encoding="utf-8").read()
for m in list(re.finditer(r"(?m)^.*\b23\b.*$", t))[:6]:
    print(" ", sh(m.group(0), 700))
