"""Where the quotations in the writers' fields live. For every quotation (between “ ” or « ») in reason (writer's), still_open,
would_change_it and story, report whether it stands byte for byte in the compact view's block for that entry, else in the entry's
end_review_items words, else elsewhere in the full entry, else nowhere. Also: for would_change_it (not UNAVAILABLE), whether the row's
strongest_rejected_alternative or counterevidence text is shown in the compact view (writer's position view), and where it is in the
full entry.
usage: quote_home.py DISPUTES.json VIEWDIR ROWS.jsonl OUT.json"""
import json, re, sys
from collections import Counter
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
dp, vd, rp, op = sys.argv[1:5]
E = json.load(open(dp, encoding="utf-8"))["entries"]; R = {json.loads(l)["decision_id"]: json.loads(l) for l in open(rp, encoding="utf-8") if l.strip()}
V = "".join(p.read_text(encoding="utf-8") for p in sorted(Path(vd).glob("view_D*.md")))
blocks = {m.group(1): m.group(0) for m in re.finditer(r"## (M8-Acts-\d{3}) .*?(?=\n## M8-Acts-|\Z)", V, re.S)}
unwrap = lambda t: t.replace("\n    ", " ")  # noqa: E731
Q = re.compile(r"“([^”]+)”|«([^»]+)»"); home, nowhere, wci = Counter(), [], Counter(); wci_list = []
for e in E:
    k = e["decision_id"]; b = unwrap(blocks[k]); rec = b.split("### The record (compact)", 1)[1]
    eri = " ".join(x["words"] for x in e.get("end_review_items", [])); full = json.dumps({x: y for x, y in e.items() if x not in ("still_open", "would_change_it", "story")}, ensure_ascii=False)
    fields = {"still_open": e["still_open"], "story": e["story"]}
    if e["would_change_it"] != "UNAVAILABLE": fields["would_change_it"] = e["would_change_it"]
    if str(e["ruling"].get("reason_written_by", "")).startswith("the story writer"): fields["reason"] = e["ruling"]["reason"]
    for f, t in fields.items():
        for m in Q.finditer(t):
            q = m.group(1) or m.group(2)
            h = "view_record" if q in rec else "end_review_items" if q in eri else "full_entry_only" if q in full else "nowhere"
            home[(f, h)] += 1
            if h in ("nowhere", "full_entry_only"): nowhere.append({"entry": k, "field": f, "home": h, "quote": q})
    if "would_change_it" in fields:
        r = R[k]; srcs = {s: str(r.get(s) or "") for s in ("strongest_rejected_alternative", "counterevidence")}
        shown = any(v and v[:80] in rec for v in srcs.values()); infull = any(v and v[:80] in full for v in srcs.values())
        wci[("rival_or_counter_in_view" if shown else "in_full_entry_only" if infull else "in_neither")] += 1
        if not shown: wci_list.append(k)
res = {"quote_homes": {f"{a}|{b}": n for (a, b), n in sorted(home.items())}, "not_in_view_or_items": nowhere, "would_change_it_sources": dict(wci), "wci_source_not_in_view": wci_list}
open(op, "w", encoding="utf-8", newline="\n").write(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"quote_homes": res["quote_homes"], "not_in_view_or_items": len(nowhere), "would_change_it_sources": dict(wci)}))
