"""Packets for Matthew's ONE blind confirm lane (the orchestrating session's ruling of 2026-12-22: successive sittings, the fixed parts plus the witness lines, 99% shown).
Each item is a part of the record as it now stands (NOW) and the lines it rests on (WITNESS), taken by script from the filed files. The reader is shown no earlier finding, no old wording and no reason for the change.
 R: the row fields rows_fixed.b7 changed (FIX_LIST.b7), whole, with the RP, SBLGNT and WEB lines of every verse they name.
 S: each story sentence of corrections.v13 and the three new stories (third_writing/b04.json), with the facts it cites (gen_disputes.v_k14 --facts, filed inputs).
 A: the items of routed_items.addendum_4, with the lines their claims rest on.
 E: each part of disputes.json that answers a record reader's entry mark, located by class, with witness lines from the files that class is built from.
usage: mk_confirm_packets.py SP_MATT FACTS DISPOSE OPEN_TESTS OUTDIR MAXCHARS PARTCHARS   (OUTDIR create-only)"""
import glob, json, re, sys
from pathlib import Path
B = Path(sys.argv[1]); FA = json.load(open(sys.argv[2], encoding="utf-8")); DI = json.load(open(sys.argv[3], encoding="utf-8")); OT = json.load(open(sys.argv[4], encoding="utf-8")); O = Path(sys.argv[5]); MX = int(sys.argv[6]); PX = int(sys.argv[7])
J = lambda p: json.loads((B / p).read_text(encoding="utf-8")); L = lambda p: [json.loads(l) for l in (B / p).read_text(encoding="utf-8").split("\n") if l.strip()]
F = {f["decision_id"][-3:]: f["facts"] for f in FA}; E = {e["decision_id"][-3:]: e for e in J("disputes.json")["entries"]}
R7 = {r["decision_id"][-3:]: r for r in L("review/r1/rows_fixed.b7.jsonl")}; FIX = {x["n"]: x for x in J("review/r1/FIX_LIST.b1-b7.json")["items"]}
RT = [x for p in [B / "fable_end_review/routed_items.v1.jsonl"] + sorted((B / "fable_end_review").glob("routed_items.addendum_*.jsonl")) for x in L(p.relative_to(B))]
RV = {k: {r["decision_id"][-3:]: r for r in J("decision_trail/readers/%s/review_%s.json" % (k, k))["rows"]} for k in ("RS", "RF")}
RU, FI, SEEN = J("decision_trail/judge/RULING.json"), J("decision_trail/judge/FIRST.json"), J("decision_trail/readers/seen_note.v4.json")
CONF = [(p.relative_to(B).as_posix(), json.loads(p.read_text(encoding="utf-8"))) for p in sorted((B / "review/r1/confirm").glob("C[0-9]*/[EA][0-9][0-9].json"))]
TX = {}
for n, f in (("RP", "Matt_rp.txt"), ("SBLGNT", "Matt_sbl.txt")):
    for l in (B / f).read_text(encoding="utf-8").split("\n"):
        if "\t" in l: k, t = l.split("\t", 1); TX[(n, k.replace("Matt.", "").replace(".", ":"))] = t
ch = 0
for l in (B / "Matt_web_clean.txt").read_text(encoding="utf-8").split("\n"):
    m = re.match(r"===== MATTHEW (\d+) =====", l); ch = int(m.group(1)) if m else ch; m = re.match(r"\[v\] (\d+) (.*)", l)
    if m: TX[("WEB", "%d:%s" % (ch, m.group(1)))] = m.group(2)
VS = lambda t: sorted(set(re.findall(r"(?<![\d:.])(\d{1,2}:\d{1,2})(?![\d])", t)), key=lambda v: tuple(map(int, v.split(":"))))
cut = lambda t, n: t if len(t) <= n else t[:n] + " [... cut at %d of %d characters]" % (n, len(t))
def strs(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from strs(v, p + "." + k)
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from strs(v, p + "[%d]" % i)
    elif isinstance(x, str): yield p, x
def verses_text(vs, n=8): return ["%s %s: %s" % (w, v, TX.get((w, v), "(no such verse line)")) for v in vs[:n] for w in ("RP", "SBLGNT", "WEB")]
def fixitems(t): return ["change list item %d: %s" % (n, cut(json.dumps({k: FIX[n][k] for k in FIX[n] if k in ("rows", "kind", "fields", "wrong", "evidence", "new", "to")}, ensure_ascii=False), 700)) for n in sorted({int(x) for x in re.findall(r"items? (\d+)(?:, (\d+))?", t) for x in x if x}) if n in FIX]
def w_confirm(d, now):
    vs = set(VS(now)); out = []
    for p, j in CONF:
        for i, ps in enumerate(j.get("passages", [])):
            for kind in ("starts", "doubts"):
                for s in ps.get(kind, []):
                    if s.get("at") in vs: out.append("%s passages[%d] (%s-%s).%s: %s" % (p, i, ps.get("from"), ps.get("to"), kind, json.dumps(s, ensure_ascii=False)))
        for r in j.get("rows", []):
            if r.get("decision_id", "")[-3:] == d: out.append("%s rows %s: %s" % (p, r["decision_id"], json.dumps({k: r[k] for k in r if k != "decision_id"}, ensure_ascii=False)))
    return out
import ast
_g = (B / "p0_scripts/trail/gen_disputes.v_k14.py").read_text(encoding="utf-8"); _a = next(n for n in ast.parse(_g).body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "CREDIT")
CREDIT = eval(compile(ast.Expression(_a.value), "gen_disputes.v_k14.py", "eval"), {"re": re})
RVW = {}
for _r in L("review/r1/reviewed_rows.jsonl"): RVW.setdefault(_r["span"], []).append(_r)
def w_writer(d, now):
    js = lambda s: json.dumps(s, ensure_ascii=False)[1:-1]; out = []
    for sp in E[d]["spans"][1:] or E[d]["spans"]:
        for r in RVW.get(sp, []):
            for k in ("strongest_rejected_alternative", "boundary_rationale", "device_notes"):
                v = r.get(k)
                if not isinstance(v, str) or not v: continue
                c = CREDIT.sub("", v).strip(); ok = "yes" if (v in now or js(v) in now) else ("yes, all but the witness-credit sentence, which the generator leaves out" if c and (c in now or js(c) in now) else "NO")
                out.append("By script: the writer's first draft (reviewed_rows.jsonl, %s %s) field %s (%d characters) stands whole and byte for byte in NOW: %s" % (r["decision_id"], r["span"], k, len(v), ok))
    return out + fixitems(now)
def w_reader(d, now):
    ids = {d} | {x[-3:] for x in re.findall(r"M8-Matt-\d{3}", now)}; vs = VS(now); out = []
    for k in ("RS", "RF"):
        for i in sorted(ids):
            if i in RV[k]: out += ["review_%s.json %s%s: %s" % (k, RV[k][i]["decision_id"], p, s) for p, s in strs(RV[k][i]) if any(v in s for v in vs)]
    return out + fixitems(now)
def w_judge(d, now): vs = VS(now); return ["judge/%s%s: %s" % (n, p, s) for n, j in (("RULING.json", RU), ("FIRST.json", FI)) for p, s in strs(j) if sum(v in s for v in vs) >= 2 or (len(vs) == 1 and vs[0] in s)]
IDRX = re.compile(r"\b(?:R178-[A-Za-z0-9-]+|[A-Z][A-Z0-9]*-\d+[A-Za-z]?)\b")
def w_esc(d, now):
    ids = set(IDRX.findall(now)); out = ["%s | from: %s | decision_ids: %s | order: %s" % (x["id"], x.get("from"), ",".join(i[-3:] for i in x.get("decision_ids", [])), cut(str(x.get("order")), 600)) for x in RT if x["id"] in ids]
    if now.startswith("Not escalated"):
        a, b = [tuple(map(int, v.split(":"))) for v in re.findall(r"\.(\d+\.\d+)", R7[d]["span"])[0:2] for v in [v.replace(".", ":")]]
        hit = [x["id"] for x in RT if "M8-Matt-" + d in x.get("decision_ids", []) or any(a <= tuple(map(int, v.split(":"))) <= b for v in VS(str(x.get("order"))))]
        out.append("By script: routed items that list this passage or name a verse inside %s: %s" % (R7[d]["span"], ", ".join(hit) or "none"))
    return out
def w_ruling(d, now):
    a, b = [tuple(map(int, v.replace(".", ":").split(":"))) for v in re.findall(r"\.(\d+\.\d+)", R7[d]["span"])]
    return ["judge/RULING.json%s: %s" % (p, s) for p, s in strs(RU) if p.startswith(".places") and any(a <= tuple(map(int, v.split(":"))) <= b for v in VS(s)) and p.endswith((".division[0]", ".why", ".against", ".place"))]
def w_shown(d, now): return ["readers/seen_note.v4.json %s: %s" % ("M8-Matt-" + d, json.dumps(SEEN.get("M8-Matt-" + d), ensure_ascii=False))]
def w_ba(d, now): return fixitems(" ".join("item %d" % i["n"] for i in json.loads(now).get("fix_list_items", [])))
WIT = {"confirm": w_confirm, "writer": w_writer, "reader": w_reader, "judge": w_judge, "escalation": w_esc, "ruling_by": w_ruling, "shown": w_shown, "before_after": w_ba}
def now_of(d, cls, rx=None):
    e = E[d]; P = e["positions"]; pick = lambda f: [json.dumps(p, ensure_ascii=False) for p in P if f(p.get("who", ""))]
    if cls == "confirm": return " || ".join(pick(lambda w: "confirm reader" in w))
    if cls == "writer": return " || ".join(pick(lambda w: w.startswith("the writer")))
    if cls == "judge": return " || ".join(pick(lambda w: "judge" in w))
    if cls == "escalation": return e["escalation"]
    if cls == "ruling_by": return json.dumps({k: e["ruling"][k] for k in ("by", "decision", "reason")}, ensure_ascii=False)
    if cls == "shown": return json.dumps(e.get("shown_beforehand"), ensure_ascii=False)
    if cls == "before_after": return json.dumps(e.get("before_after"), ensure_ascii=False)
    if cls == "reader":
        t = json.dumps(P, ensure_ascii=False); m = re.search(rx, t, re.S) if rx else None
        return t[max(0, m.start() - 700):m.end() + 700] if m else " || ".join(pick(lambda w: "blind reader" in w))
CLS = {"P2/P3/P4/P10": "confirm", "P1 ": "writer", "P9 ": "escalation", "P7 ": "before_after", "P11": "judge"}
TCL = {"0": "confirm", "1": "reader", "3": "confirm", "4": "escalation", "5": "escalation", "6": "confirm", "7": "escalation", "8": "confirm", "9": "escalation", "10": "ruling_by", "12": "confirm", "12b": "escalation", "13": "escalation", "14": "reader", "16": "reader", "17": "reader", "18": "judge", "19": "confirm", "20": "writer", "21": "writer", "22": "shown", "23": "reader", "25": "reader", "27": "confirm", "28": "confirm", "29": "writer"}
TRX = {"1": r"review of the row before it", "14": r"half|full stop", "16": r"edge 18:9/18:10, in its review", "17": r"22:2", "23": r"Change list item 34", "25": r"Change list item 34"}
items, seen = [], set()
DI = sorted(DI, key=lambda x: x["decision"]); OT = sorted(OT, key=lambda t: t[1])
def add(kind, d, where, now, wit):
    key = (kind, d, where)
    if key in seen: return
    seen.add(key); items.append({"kind": kind, "decision": d, "where": where, "now": now, "witness": wit})
for x in DI:
    c = next((v for k, v in CLS.items() if str(x.get("disposition", "")).startswith(k)), None)
    if c: add("E", x["decision"], c, cut(now_of(x["decision"], c), 3000), [cut(w, 900) for w in WIT[c](x["decision"], now_of(x["decision"], c))][:14])
for t in OT:
    n, d = t[0], t[1]
    if n in TCL: c = TCL[n]; nw = now_of(d, c, TRX.get(n)); add("E", d, c if c != "reader" else "reader: " + TRX.get(n, ""), cut(nw, 3000), [cut(w, 900) for w in WIT[c](d, nw)][:14])
for x in J("review/r1/FIX_LIST.b7.json")["items"]:
    for rid in x["rows"]:
        d = rid[-3:]
        for f in x["fields"]:
            t = R7[d][f] if isinstance(R7[d][f], str) else json.dumps(R7[d][f], ensure_ascii=False); add("R", d, "row field " + f, t, verses_text(VS(t), 10))
K = J("decision_trail/stories/corrections.v13.json")["corrections"]; flat = lambda s: [k for g in s for k in (g if isinstance(g, list) else [g])]
shownf = set()
def facts_once(d, keys):
    out = []
    for s in dict.fromkeys(keys):
        if (d, s) in shownf: out.append("fact %s: (shown above for this passage)" % s)
        else: shownf.add((d, s)); out.append("fact %s: %s" % (s, cut(str(F[d].get(s, {}).get("text", "(no such fact)")), 2500)))
    return out
for i, k in sorted(enumerate(K), key=lambda ik: ik[1]["decision"]):
    add("S", k["decision"], "story %s, sentence %d of corrections.v13" % (k["field"], i + 1), k["new"], facts_once(k["decision"], flat(k["sources"])))
for d, s in J("decision_trail/stories/third_writing/b04.json").items():
    for f in ("reason", "story", "would_change_it", "still_open"):
        add("S", d, "story %s (new story)" % f, s[f], facts_once(d, flat(s["sources"][f])))
for x in L("fable_end_review/routed_items.addendum_4.jsonl"):
    w = []
    if x["id"].startswith("THIN-"):
        d = x["decision_ids"][0][-3:]; st = J("decision_trail/stories/third_writing/" + next(p.name for p in sorted((B / "decision_trail/stories/third_writing").glob("b[0-9][0-9].json")) if d in J("decision_trail/stories/third_writing/" + p.name)))[d]
        w = ["the passage's story, still_open as it now stands: " + st["still_open"]]
    elif x["id"] == "ROWQ-24": w = ["row M8-Matt-045 device_notes: " + R7["045"]["device_notes"]]
    elif x["id"] == "WEBHEAD-01": WL = (B / "Matt_web_clean.txt").read_text(encoding="utf-8").split("\n"); hd = [i for i, l in enumerate(WL) if l.startswith("===== MATTHEW")]; nx = [next(l for l in WL[i + 1:] if l.strip()) for i in hd]; w = ["Matt_web_clean.txt, by script: %d chapter headings; the first line after a heading that is not empty is a pilcrow (¶) after %d of them" % (len(hd), sum(l == "\u00b6" for l in nx))] + ["Matt_web_clean.txt lines %d-%d: %s" % (i + 1, i + 3, " / ".join(WL[i:i + 3])) for i in hd[:2]]
    elif x["id"] == "CAPITALS-02": w = w_confirm("", "26:51 26:55 26:59") + ["p0_scripts/shown/caps.py line 22: " + (B / "p0_scripts/shown/caps.py").read_text(encoding="utf-8").split("\n")[21]]
    elif x["id"] == "RECORD-04": w = ["row M8-Matt-136 device_notes: " + cut(R7["136"]["device_notes"], 1200), "row M8-Matt-141 observed_substrate_signals: " + cut(json.dumps(R7["141"]["observed_substrate_signals"], ensure_ascii=False), 1200)] + verses_text(["21:23", "21:45"])
    add("A", ",".join(i[-3:] for i in x["decision_ids"][:6]) + (" and %d more" % (len(x["decision_ids"]) - 6) if len(x["decision_ids"]) > 6 else ""), x["id"], json.dumps({k: x[k] for k in ("from", "decision", "order")}, ensure_ascii=False), [cut(v, 1500) for v in w])
order = {"R": 0, "A": 1, "S": 2, "E": 3}; items.sort(key=lambda x: order[x["kind"]])  # stable: S keeps passage order, so a fact shown once comes before its later mentions
for i, x in enumerate(items, 1): x["id"] = "%s%03d" % (x["kind"], i)
O.mkdir(); text = lambda x: "### %s | passage %s | %s\nNOW:\n%s\nWITNESS:\n%s\n\n" % (x["id"], x["decision"], x["where"], x["now"], "\n".join("- " + w for w in x["witness"]) or "- (none found by script)")
sits, cur, size = [], [], 0
for x in items:
    t = text(x)
    if cur and size + len(t) > MX: sits.append(cur); cur, size = [], 0
    cur.append(t); size += len(t)
sits.append(cur)
parts = {}
for i, s in enumerate(sits, 1):
    m, cur2 = 1, ""
    for t_ in s:
        assert len(t_) <= PX, ("an item longer than a part", len(t_))
        if cur2 and len(cur2) + len(t_) > PX: (O / ("sitting_%d_part_%d.md" % (i, m))).open("x", encoding="utf-8", newline="\n").write(cur2); parts.setdefault(i, []).append(len(cur2)); m, cur2 = m + 1, ""
        cur2 += t_
    (O / ("sitting_%d_part_%d.md" % (i, m))).open("x", encoding="utf-8", newline="\n").write(cur2); parts.setdefault(i, []).append(len(cur2))
print("parts per sitting:", {k: len(v) for k, v in parts.items()}, "largest part", max(max(v) for v in parts.values()))
(O / "items.json").open("x", encoding="utf-8", newline="\n").write(json.dumps(items, ensure_ascii=False, indent=1) + "\n")
import collections; print(len(items), "items", dict(collections.Counter(x["kind"] for x in items)), "| sittings", [sum(map(len, s)) for s in sits], "| total", sum(len(t) for s in sits for t in s))
