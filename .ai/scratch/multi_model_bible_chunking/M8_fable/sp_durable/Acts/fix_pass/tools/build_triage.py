"""E1 triage file (the coordinating session's ruling, 2026-12-22): every FLAG of the given confirm verdicts and every field the sittings
listed as unresolved, grouped by entry, beside that entry's sources: each reader's view and position evidence, the writer's rival and
counterevidence (row fields), the confirm reader's position evidence where present, and the end-review items' words.
usage: build_triage.py DISPUTES.json ROWS.jsonl OUT.md VERDICTS.jsonl ...   (the unresolved lists are fixed below, copied from the sittings' final messages)"""
import json, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
NO_UNRES = "--no-unres" in sys.argv   # FLAGs only (used for CD4 e2, whose unresolved list names a pattern, not fields)
args = [x for x in sys.argv[1:] if x != "--no-unres"]
dp, rp, op = args[0:3]; vs = args[3:]
E = {e["decision_id"]: e for e in json.load(open(dp, encoding="utf-8"))["entries"]}
R = {json.loads(l)["decision_id"]: json.loads(l) for l in open(rp, encoding="utf-8") if l.strip()}
UNRES = {  # sitting: [(entry, field), ...]
    "CD1": [(x, "still_open") for x in ("004", "007", "011", "014", "015", "020", "025")],
    "CD2": [(x, "story") for x in ("032", "037", "040", "044")] + [(x, "still_open") for x in ("038", "040", "041", "051", "056", "058", "061", "062")],
    "CD3": [(x, f) for x in ("075", "088", "099", "107", "111", "116") for f in ("still_open", "story")]}
want = defaultdict(list)
for vf in vs:
    sit = [p for p in vf.replace("\\", "/").split("/") if p.startswith("lane_CD")][0][5:]
    for l in open(vf, encoding="utf-8"):
        if not l.strip(): continue
        x = json.loads(l)
        if x.get("verdict") == "FLAG": want[x["entry"]].append((x["field"], f"FLAG by {sit}: {x.get('reason', '')}", x.get("sentence", "")))
for sit, L in ({} if NO_UNRES else UNRES).items():
    for k, f in L: want["M8-Acts-" + k].append((f, f"listed as unresolved by {sit}", ""))
out = [f"# E1 triage: {sum(len(v) for v in want.values())} items in {len(want)} entries (scripted; read whole)\n"]
for k in sorted(want):
    e = E[k]; r = R[k]
    out.append(f"\n## {k} ({', '.join(e['spans'])})\n")
    for f, why, s in want[k]:
        txt = e["ruling"]["reason"] if f == "reason" else e.get(f, "")
        out.append(f"### ITEM {f} | {why}\n- flagged sentence: {s or '(none given)'}\n- field as it stands: {txt}\n")
    out.append("### SOURCES")
    for p in e["positions"]:
        if "writer" in p["who"]: continue
        out.append(f"- {p['who']} view: {p['view']}")
        if str(p.get("evidence") or "").strip(): out.append(f"- {p['who']} evidence: {p['evidence']}")
    out.append(f"- writer's rival (row): {r.get('strongest_rejected_alternative')}")
    out.append(f"- writer's counterevidence (row): {r.get('counterevidence')}")
    for it in e.get("end_review_items", []): out.append(f"- end-review item {it['item']}: {it['words']}")
    out.append("")
t = "\n".join(out) + "\n"
open(op, "w", encoding="utf-8", newline="\n").write(t)
print(json.dumps({"entries": len(want), "items": sum(len(v) for v in want.values()), "chars": len(t), "lines": t.count("\n")}))
