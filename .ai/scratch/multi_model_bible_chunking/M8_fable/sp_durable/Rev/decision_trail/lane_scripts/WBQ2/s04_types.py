"""Q6: which rows carry a unit_type whose use line names a seeing or hearing verb, and hold none in RP.
Search is on the accent-stripped, lower-cased RP text (NFD, combining marks removed)."""
import json, os, re, sys, unicodedata, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ2\work"
ROWFILES = ["W1_rows.jsonl", "W2_rows.jsonl", "W3_rows.jsonl", "draft_W4_rows.jsonl", "W5_rows.jsonl",
            "draft_W6_rows.jsonl", "W7_rows.jsonl", "W8_rows.jsonl", "W9_rows.jsonl", "W10_rows.jsonl"]
def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower().replace("ς", "σ")
rp = {}
order = []
with open(os.path.join(SP, "Rev", "Rev_rp.txt"), "r", encoding="utf-8") as f:
    for line in f:
        m = re.match(r"^Rev\.(\d+)\.(\d+)\t(.*)$", line.rstrip("\n"))
        if m:
            k = (int(m.group(1)), int(m.group(2)))
            rp[k] = strip(m.group(3))
            order.append(k)
SEE = ["ειδον", "ωφθη", "εδειξ", "βλεπω"]   # I saw / was seen / he showed / (I) see
HEAR = ["ηκουσα"]
rows = []
for fn in ROWFILES:
    with open(os.path.join(WORK, fn), "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                rows.append(json.loads(line))
tally = collections.Counter(r["unit_type"] for r in rows)
print("rows", len(rows), "unit types", dict(tally))
def span(r):
    m = re.match(r"^Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"])
    a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
    return [k for k in order if a <= k <= b]
def hits(vs, needles):
    return [(k, n) for k in vs for n in needles if n in rp[k]]
print("-- vision_report rows with no seeing verb (I saw / was seen / he showed) in their RP span:")
n = 0
for r in rows:
    vs = span(r)
    if r["unit_type"] == "vision_report":
        n += 1
        if not hits(vs, SEE):
            h = hits(vs, HEAR)
            print("  ", r["decision_id"], r["span"], r["confidence"], "| hearing verb at", ["%d:%d" % k for k, _ in h], "|", r["literature_type_guess"][:90])
print("vision_report rows in all:", n)
print("-- audition rows with no first-person hearing verb in span:")
for r in rows:
    if r["unit_type"] == "audition" and not hits(span(r), HEAR):
        print("  ", r["decision_id"], r["span"], "|", r["literature_type_guess"][:90])
print("-- rows named on the command line:")
for want in sys.argv[1:]:
    for r in rows:
        if r["span"].startswith("Rev." + want):
            print("  ", r["decision_id"], r["span"], r["unit_type"], r["confidence"], "|", r["literature_type_guess"][:100])
print("-- last seeing verb before 18:21:", [("%d:%d" % k) for k in order if k < (18, 21) and any(x in rp[k] for x in SEE)][-1],
      "| seeing or hearing verbs in 18:21-18:24:", hits([k for k in order if (18, 21) <= k <= (18, 24)], SEE + HEAR))
