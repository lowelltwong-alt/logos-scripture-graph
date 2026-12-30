"""What the three readers first marked at the edges of a section, from their own lists, as one or two plain sentences."""
import json, re
from pathlib import Path
B = next(p for p in [Path.cwd() / "Mark", *Path(__file__).resolve().parents] if (p / "review/r1/fix_out_v2/rows_fixed.jsonl").is_file())
R = [json.loads(x) for x in (B / "review/r1/fix_out_v2/rows_fixed.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
WHO = {"F": "the Fable reader", "S": "the Sonnet reader", "C": "the confirm reader"}
c = lambda q: tuple(map(int, q.split(".")[1:])); t = lambda v: "%d:%d" % v; load = lambda g: [json.loads(p.read_text(encoding="utf-8")) for p in sorted(B.glob(g))]
UNSURE = {k: {s for d in load("review/r1/reader_%s/S*.json" % k) for s in d["unsure"]} for k in "FS"}
UNSURE["C"] = {t(c(x["after"])) + "/" + t(c(x["before"])) for d in load("review/r1/confirm_C*_out/D*.json") for x in d["unsure"]}
ASKED = {x["decision_id"] for x in json.loads((B / "review/r1/confirm/confirm.json").read_text(encoding="utf-8"))["rows"]}
EDGES, GRADE = {}, {r["decision_id"]: r["confidence"] for r in R}
for i, r in enumerate(R):
    a, b = (c(x) for x in r["span"].split("-"))
    EDGES[r["decision_id"]] = ([t(c(R[i - 1]["span"].split("-")[1])) + "/" + t(a)] if i else []) + ([t(b) + "/" + t(c(R[i + 1]["span"].split("-")[0]))] if i + 1 < len(R) else [])


def join(L): return L[0] if len(L) == 1 else ", ".join(L[:-1]) + " and " + L[-1]


def sentence(u, e):
    """'' where no reader was unsure of an edge. Refuses an entry that doesn't already record that each of them kept the section."""
    out = {}
    for s in EDGES[u]:
        k = "".join(q for q in "FSC" if s in UNSURE[q])
        if k: out.setdefault(k, []).append(s)
    if not out: return ""
    seen = "".join(q for q in "FSC" if any(q in k for k in out))
    for q in seen:
        v = " ".join(p["view"] for p in e["positions"] if WHO[q].split()[1] in p["who"])
        if q == "C": assert u not in ASKED or "corrected passage: pass" in v, (u, v[-200:])
        else: assert "After reading them it kept" in v or re.findall(r'"kind": "(\w+)"', v) and set(re.findall(r'"kind": "(\w+)"', v)) <= {"fact", "form", "wording", "evidence"}, (u, q, v[-200:])     # asked for a change, but not of an edge
    up = lambda w: w[0].upper() + w[1:]
    x = " ".join(up("%s %s unsure of %s at first." % (join([WHO[q] for q in k]), "was" if len(k) == 1 else "were", join(L))) for k, L in out.items())
    fs, conf = [WHO[q] for q in seen if q != "C"], "C" in seen
    act = [("it" if len(seen) == 1 else "both" if seen == "FS" else join(fs)) + " kept the section's edges"] if fs else []
    if conf and u in ASKED: act.append("the confirm reader passed the section" if fs else "it passed the section")
    if act: x += " After reading the reasons " + " and ".join(act) + "."
    return x + (" The confirm reader wasn't asked to judge this section." if conf and u not in ASKED else "")


OLD = {r["decision_id"]: r for r in (json.loads(x) for x in (B / "review/r1/reviewed_rows.jsonl").read_text(encoding="utf-8").splitlines() if x.strip())}
WAS = {"W8-001": ["W8-001", "W8-002"], "W9-014": ["W9-007"]}     # sections that Fable's ruling joined or divided


def numbers(u):
    """The two whole lists of Greek word numbers: in the rows the readers saw, and now."""
    f = "strong_or_hebrew_tags_used"; w = WAS.get(u, [u]); short = lambda sp: (lambda a, z: t(a) + "-" + (str(z[1]) if a[0] == z[0] else t(z)))(*(c(x) for x in sp.split("-")))
    return {"before": OLD[w[0]][f] if len(w) == 1 else ["%s: %s" % (short(OLD[x]["span"]), ", ".join(OLD[x][f]) or "none") for x in w], "after": next(r for r in R if r["decision_id"] == u)[f]}
