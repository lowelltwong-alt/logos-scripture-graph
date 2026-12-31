"""Sitting 4 of the confirm lane FC: the items earlier sittings found false, incomplete or cannot_tell, shown again from the installed record, with the witness each class lacked
(the orchestrating session's ruling 2: one lane, successive sittings; OW-40: the factual fix b8 is confirmed here). Item ids are kept from packets.v1.
- R (row field): NOW = the field as it now stands in ROWS; witness = the packets.v1 witness (RP, SBLGNT and WEB lines).
- A (THIN items): NOW unchanged; witness = packets.v1 witness + each position of the installed entry, its sentences naming a rival or what one loses on (v2, fix_s4a.py), since the item speaks of what the entry carries.
- S (story sentences): NOW = the delta's new sentence, asserted present in the installed entry's story fields; witness = packets.v1 witness + routed items naming the passage (id and from; not the FC lane's own earlier findings, FCTHIN-*/FCROW-*, v6) + the row's confidence and strongest_rejected_alternative.
- E (entry parts): NOW = the installed position with the same 'who' (asserted equal to packets.v1 unless the record changed); witness = packets.v1 witness + each confirm A-file edge record whose 'why' the part quotes + shown_before.v3 places of the confirm readers that the part names.
usage: mk_fc_s4.py SP_MATT ITEMS.json ROWS DISPUTES OUTDIR PARTCHARS ID... [--delta FILE ...]   (OUTDIR create-only; writes sitting_4_part_N.md and items.json)"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); a = sys.argv[1:]; dl = [a[i + 1] for i, x in enumerate(a) if x == "--delta"]; a = [x for i, x in enumerate(a) if x != "--delta" and (i == 0 or a[i - 1] != "--delta")]
B, IT, ROWS, DIS, O, PX, ids = Path(a[0]), a[1], a[2], a[3], Path(a[4]), int(a[5]), a[6:]
its = {x["id"]: x for x in json.load(open(IT, encoding="utf-8"))}; R = {json.loads(l)["decision_id"][-3:]: json.loads(l) for l in open(ROWS, encoding="utf-8") if l.strip()}
E = {e["decision_id"][-3:]: e for e in json.load(open(DIS, encoding="utf-8"))["entries"]}; D = {d["item"]: d for f in dl for d in json.load(open(f, encoding="utf-8"))}
RT = [json.loads(l) for f in sorted((B / "fable_end_review").glob("routed_items*.jsonl")) for l in open(f, encoding="utf-8") if l.strip()]
AE = [(f.relative_to(B).as_posix(), e) for f in sorted((B / "review/r1/confirm").glob("C*/A*.json")) for e in json.load(open(f, encoding="utf-8")).get("edges", [])]
SH = {w: x["shown_places"] for w, x in json.load(open(B / "decision_trail/readers/shown_before.v3.json", encoding="utf-8"))["readers"].items() if w.startswith("confirm")}
cut = lambda s, n: s if len(s) <= n else s[:n] + " [...]"
ATT = json.load(open(B / "decision_trail/entry_attachments.v1.json", encoding="utf-8"))["attach"]
def tsv(n): return {tuple(map(int, a.split(".")[1:])): b for a, b in (l.split("\t", 1) for l in (B / n).read_text(encoding="utf-8").splitlines() if "\t" in l)}
RPV, SBV = tsv("Matt_rp.txt"), tsv("Matt_sbl.txt")
def verses(s):
    vs = list(dict.fromkeys((int(c), int(v)) for c, v in re.findall(r"\b(\d+):(\d+)\b", s)))[:6]
    return ["rp:Matt.%d.%d %s" % (c, v, RPV[(c, v)]) for c, v in vs if (c, v) in RPV] + ["sbl:Matt.%d.%d %s" % (c, v, SBV[(c, v)]) for c, v in vs if (c, v) in SBV]
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "." + k)
    elif isinstance(o, list):
        for j, v in enumerate(o): yield from walk(v, p + "[%d]" % j)
    elif isinstance(o, str): yield p, o
def shared(s, e, skip=""):
    win = {s.lower()[k:k + 40] for k in range(0, max(1, len(s) - 39), 20)}; out = []
    for p, txt in walk(e):
        if skip and p.startswith(skip): continue
        for z in re.split(r"(?<=[.;])\s+", txt):
            if any(wd in z.lower() for wd in win) and z not in s: out.append("entry %s, a sentence sharing its words: %s" % (p.lstrip("."), cut(z, 1500)))
    return list(dict.fromkeys(out))[:8]
out = []
for i in ids:
    if i not in its and i.endswith("s") and i[:-1] in D:
        z = D[i[:-1]]; d = z["decision"]; st = " ".join(str(E[d].get(k, "")) for k in ("story", "still_open", "would_change_it", "outcome")); assert z["new"] in st, (i, "new sentence not in the installed entry")
        out.append({"id": i, "kind": "S", "decision": d, "where": "story %s (a correction found from item %s, shown in sitting 4)" % (z["field"], i[:-1]), "now": z["new"], "witness": [cut(s, 3000) for s in shared(z["was"] + " " + z["new"], E[d], ".story") + verses(z["new"])]}); continue
    x = dict(its[i]); d = x["decision"]; w = list(x["witness"]); note = "shown again in sitting 4"
    if x["kind"] == "R":
        f = x["where"].split("row field ")[1]; v = R[d][f]; now = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False); note += "; the field as it now stands (rows b8)"
    elif x["kind"] == "A":
        now = x["now"]; w += ["entry position %d (%s), its sentences naming a rival or what one loses on: %s" % (k, p.get("who", ""), cut(" ".join(s for s in re.split(r"(?<=[.;])\s+", (p.get("view") or "") + " " + (p.get("evidence") or "")) if re.search(r"[Rr]ival|\blos[et]s?\b|defeated|rejected|declin", s)), 2400)) for k, p in enumerate(E[d]["positions"])]; note += "; witness adds the entry's positions: their sentences naming a rival or what one loses on"
    elif x["kind"] == "S":
        now = D[i]["new"]; st = " ".join(str(E[d].get(k, "")) for k in ("story", "still_open", "would_change_it", "outcome")); assert now in st, (i, "new sentence not in the installed entry")
        w += ["routed item %s (from: %s)" % (r["id"], r.get("from", "")) for r in RT if any(str(z).endswith(d) for z in r.get("decision_ids", [])) and not r["id"].startswith(("FCTHIN-", "FCROW-"))]
        w += ["row M8-Matt-%s confidence: %s" % (d, R[d].get("confidence")), "row M8-Matt-%s strongest_rejected_alternative: %s" % (d, cut(R[d].get("strongest_rejected_alternative", ""), 1500))]; note += "; the corrected sentence (corrections.v14)"
    else:
        if x["where"] == "confirm":
            who = json.loads(re.match(r'\{"who": ("(?:[^"\\]|\\.)*")', x["now"]).group(1)); new = [p for p in E[d]["positions"] if p.get("who") == who]; assert len(new) == 1, (i, who, len(new)); now = json.dumps(new[0], ensure_ascii=False); t = " ".join(str(new[0].get(k, "")) for k in ("view", "evidence"))
        elif x["where"] == "escalation": now = t = E[d]["escalation"] if isinstance(E[d]["escalation"], str) else json.dumps(E[d]["escalation"], ensure_ascii=False)
        else:
            def walk(o, p=""):
                if isinstance(o, dict):
                    for k, v in o.items(): yield from walk(v, p + "." + k)
                elif isinstance(o, list):
                    for j, v in enumerate(o): yield from walk(v, p + "[%d]" % j)
                elif isinstance(o, str): yield p, o
            hit = [(p, s) for p, s in walk(E[d]) if x["now"][:150] in s]; assert len(hit) >= 1, (i, "text not found in the installed entry")
            m = re.match(r"\.positions\[(\d+)\]", hit[0][0])
            if m: pos = E[d]["positions"][int(m.group(1))]; now = json.dumps(pos, ensure_ascii=False); t = " ".join(str(pos.get(k, "")) for k in ("view", "evidence")); note += "; the whole position %s of the entry" % m.group(1); w += shared(t, E[d], ".positions[%s]" % m.group(1))
            else: now = t = hit[0][1]; note += "; the whole text of the entry's %s" % hit[0][0].lstrip(".")
        if now != x["now"]: note += "; the part as it now stands, whole"
        w += ["decision_trail/entry_attachments.v1.json: %s" % json.dumps(r, ensure_ascii=False) for r in ATT if r.get("decision") == d]
        if x["where"] == "escalation": w += ["row M8-Matt-%s strongest_rejected_alternative: %s" % (d, cut(R[d].get("strongest_rejected_alternative", ""), 2000))]
        w += ["%s edges: %s" % (f, json.dumps(e, ensure_ascii=False)) for f, e in AE if e.get("why") and e["why"] in t]
        w += ["decision_trail/readers/shown_before.v3.json, %s, shown_places: %s" % (k, ", ".join(p for p in v if p in t)) for k, v in SH.items() if any(p in t for p in v)]; note += "; witness adds the confirm reader's edge records and its shown places"
    out.append({"id": i, "kind": x["kind"], "decision": d, "where": x["where"] + " (" + note + ")", "now": now, "witness": [cut(s, 3000) for s in w]})
text = lambda x: "### %s | passage %s | %s\nNOW:\n%s\nWITNESS:\n%s\n\n" % (x["id"], x["decision"], x["where"], x["now"], "\n".join("- " + s for s in x["witness"]) or "- (none found by script)")
O.mkdir(); m, cur, sizes = 1, "", []
for x in out:
    t = text(x); assert len(t) <= PX, (x["id"], len(t))
    if cur and len(cur) + len(t) > PX: (O / ("sitting_4_part_%d.md" % m)).open("x", encoding="utf-8", newline="\n").write(cur); sizes.append(len(cur)); m, cur = m + 1, ""
    cur += t
(O / ("sitting_4_part_%d.md" % m)).open("x", encoding="utf-8", newline="\n").write(cur); sizes.append(len(cur))
(O / "items.json").open("x", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(len(out), "items", {k: sum(1 for x in out if x["kind"] == k) for k in "RASE"}, "| parts", sizes, "| total", sum(sizes))
