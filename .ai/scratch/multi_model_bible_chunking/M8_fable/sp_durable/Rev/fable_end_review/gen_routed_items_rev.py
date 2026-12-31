#!/usr/bin/env python3
"""Every question that Revelation's rulings, unseen-notes checks and orchestrator send to the campaign-end review, one line each.

Sources, in order: `for_fable_end_review` of the part rulings (first and second), `for_end_review` of the five unseen-notes checks and of
the whole-book rulings, orchestrator_items.json (faults the orchestrator measured), the plan's own list, the reviewed rows' own words,
and, joined after the close (ruling R250), the two addenda that stood beside this list until then, line for line as they were. Each `what` and `why` is TRANSCRIBED. The
verses are looked up: an item names a finding, the finding names a row, the row had a span in the file the reviewer read. Two lists are
not here, and are counted: `end_review` holds parsing disagreements (Rev/decision_trail/greek_disagreements.v1.json has them) and
`for_the_next_strategy` goes to the strategy's next version. No item is called settled here: `later_rulings` only names rulings given
afterwards on the same verses. `fields_changed_since` names the fields of its passages that the whole-book rulings changed after it was
written; `words_since_reworded` gives words (five or more in a row) that the question repeats and that no longer stand in the passage. usage: gen_routed_items_rev.py [--sp DIR] [--out DIR] --write | --check"""
import collections, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); opt = lambda k, d: Path(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
SP = opt("--sp", Path(__file__).resolve().parents[2]); OUT = opt("--out", SP / "Rev/fable_end_review"); HERE = Path(__file__).resolve().parent; sha = lambda b: hashlib.sha256(b).hexdigest(); g = lambda p: json.loads(p.read_text(encoding="utf-8")); v = lambda s: s.replace("Rev.", "").replace(".", ":")
LD, CV = SP / "Rev/review/landed", SP / "Rev/review/coverage"; F = {}
for p in sorted(LD.glob("lens_*.json")) + sorted(LD.glob("ruling_*.json")) + sorted(CV.glob("ruling_PBR*.json")):
    d = g(p)
    for x in (d.get("findings") or []) + (d.get("own_findings") or []) + (d.get("boss_findings") or []):
        if isinstance(x, dict) and (x.get("id") or x.get("finding_id")): F.setdefault(x.get("id") or x["finding_id"], (x.get("row_id"), p.name))
SPAN = collections.defaultdict(dict)
for k in range(1, 11):
    for tag, q in (("landed", "Rev/writer_landed/W%d/W%d_rows.jsonl" % (k, k)), ("accepted", "Rev/review/accepted/W%d_rows.jsonl" % k)):
        for l in (SP / q).read_text(encoding="utf-8").splitlines(): r = json.loads(l); SPAN[tag][r.get("decision_id") or r["writer_decision_id"]] = v(r["span"])
AFTER = {"ruling_PB_W3.json": "ruling_PB2_W3.json", "ruling_PB_W5.json": "ruling_PB2_W5.json", "ruling_PB_W4.json": "ruling_PBRW4.json", "ruling_PB_W2.json": "ruling_PBRW2.json", "ruling_PBRW4.json": "ruling_PBRW4B.json"}
SRC = [(p, "for_fable_end_review") for p in sorted(LD.glob("ruling_*.json"), key=lambda p: (int(re.search(r"W(\d+)", p.name)[1]), p.name)) + sorted(CV.glob("ruling_PBR*.json"))] + [(p, "for_end_review") for p in sorted(CV.glob("notes_WBN*.json"), key=lambda p: int(re.search(r"(\d+)", p.name)[1])) + sorted(CV.glob("ruling_WB[QCT]*.json")) + sorted(CV.glob("confirm_WB*.json"))]
SETTLED = {("confirm_WBF.json", 1), ("confirm_WBF.json", 5), ("confirm_WBF.json", 6)}      # answered by the changes V3, V4 and V5, which the same reader then checked (confirm_WBF_followup.json)
out, aside, nov = [], collections.Counter(), []
def verses(name, x):
    if x.get("verses"): return x["verses"], "the item's own words"
    t = x.get("row_id"); fid = x.get("finding_id")
    if not t and fid: t = (F.get(fid) or (None,))[0]
    where = F[fid][1] if fid in F else name; first = where.startswith("lens_") or where in ("ruling_PB_W3.json", "ruling_PB_W5.json"); part = re.match(r"(W\d+)-\d+", t or "")   # parts 3 and 5 were renumbered after the first round
    if part: s = SPAN["landed" if first else "accepted"].get(t); return (s, "the row its finding names") if s else ("", "")
    m = re.findall(r"\b\d{1,2}:\d{1,2}(?:-\d{1,2}(?::\d{1,2})?)?", x.get("what", "")); return (", ".join(dict.fromkeys(m)), "verses named in the item") if m else ("", "")
for p, key in SRC:
    b = p.read_bytes(); d = json.loads(b); aside["parsing disagreements (end_review)"] += len(d.get("end_review") or []); aside["for_the_next_strategy"] += len(d.get("for_the_next_strategy") or []); rel = p.relative_to(SP).as_posix(); tag = re.sub(r"^(ruling|notes|confirm)_|\.json$", "", p.name).replace("_", "-")
    for i, x in enumerate(d.get(key) or [], 1):
        if (p.name, i) in SETTLED: aside["settled in the same check"] += 1; continue
        s, how = verses(p.name, x); y = {"id": "REV-FE-%s-%02d" % (tag, i), "book": "Rev", "from": d.get("execution_id") or d["attempt_id"], "ruling": rel, "verses": s, "verses_from": how, "source": {"path": rel, "sha256": sha(b), "list": key, "position": i}, "what": x["what"], "why": x["why"], "status": "open", "tier": "TRANSCRIBED"}
        for a, z in (("finding_id", "finding"), ("lane", "lens"), ("from", "raised_by"), ("question", "question"), ("what_would_settle_it", "what_would_settle_it")):
            if x.get(a): y[z] = x[a]
        if p.name in AFTER: y["ruling_given_again_in"] = AFTER[p.name]
        s or nov.append(y["id"]); out.append(y)
ob = (HERE / "orchestrator_items.json").read_bytes()
for i, x in enumerate(json.loads(ob), 1): out.append({"id": "REV-FE-ORCH-%02d" % i, "book": "Rev", "from": "orchestrator", "ruling": x.get("ruling", "none: measured by the orchestrator"), "verses": ", ".join(x["verses"]), "verses_from": "the item's own words", "source": {"path": "Rev/fable_end_review/orchestrator_items.json", "sha256": sha(ob), "list": "whole file", "position": i}, "what": x["what"], "why": x["why"], "count": x["count"], "found_by": x["found_by"], "status": "open", "tier": x.get("tier", "MEASURED count; the question is the orchestrator's"), **({"later_answer": x["later_answer"]} if "later_answer" in x else {})})   # ruling (d) of 2026-12-22: an item may name its own ruling and tier
# the Fable boss ruling on the merged close sends its own questions (boss ruling rev_merged_close_boss_mb2_a1, DF-5): each item of its
# end_review_items that names no existing item, word for word. That list replaces the first boss ruling's (boss_mb_e1), whose items it carries.
BR = SP / "Rev/merged_close/boss_mb2_e1/ruling.json"; bb = BR.read_bytes(); nb = 0
for k, x in enumerate(json.loads(bb)["end_review_items"], 1):
    if x.get("existing_item_id"): continue
    nb += 1; y = {"id": "REV-FE-BOSS-%02d" % nb, "book": "Rev", "from": "the Fable boss ruling on the merged close", "ruling": "none: sent to the end review by the boss ruling", "verses": x.get("verses", ""), "verses_from": "the item's own words", "source": {"path": "Rev/merged_close/boss_mb2_e1/ruling.json", "sha256": sha(bb), "list": "end_review_items", "position": k}, "what": x["what"], "why": x["why"], "status": "open", "tier": "TRANSCRIBED", "holds": x.get("holds")}
    if x.get("carried_from_a1"): y["carried_from"] = "Rev/merged_close/boss_mb_e1/ruling.json, item %s%s" % (x["carried_from_a1"], ", text unchanged" if x.get("text_unchanged") else "")
    if x.get("amends_a1_item"): y["amends"] = "Rev/merged_close/boss_mb_e1/ruling.json, item %s" % x["amends_a1_item"]
    out.append(y)
# the plan's own list of questions, and the sentences in which a reviewed row itself sends a question to the end review; both word for word
pb = (SP / "Rev/strategy_plan_Rev.json").read_bytes(); RULED = {1: "ruling_WBQ1.json Q3 (12:17/13:1)", 6: "ruling_WBQ1.json Q1 (15:1/15:2) and Q4 (11:19); 8:1 and 22:6 stay open"}
for i, x in enumerate(json.loads(pb)["for_fable_end_review"], 1):
    y = {"id": "REV-FE-PLAN-%02d" % i, "book": "Rev", "from": "the division plan", "ruling": "none: the plan's own list", "verses": ", ".join(dict.fromkeys(re.findall(r"(?<![\w.])\d{1,2}:\d{1,2}(?:-\d{1,2}(?::\d{1,2})?)?", x["question"]))), "verses_from": "verses named in the item", "source": {"path": "Rev/strategy_plan_Rev.json", "sha256": sha(pb), "list": "for_fable_end_review", "position": i}, "what": x["question"], "why": "Working answer of the plan: " + x["working_answer"] + " Evidence it names: " + x["evidence"], "status": "open", "tier": "TRANSCRIBED"}
    if i in RULED: y["ruled_in_part_since"] = RULED[i]
    out.append(y)
JB = opt("--joined", SP / "Rev/close/reviewed_book_joined.v1.jsonl").read_bytes(); ASK = re.compile(r"end review|\b(?:for|to|with|by) Fable\b|question for review|open for review"); n = 0
for l in JB.decode("utf-8").splitlines():
    r = json.loads(l); S = []
    for f, val in r.items():
        for s in ([val] if isinstance(val, str) else [z for z in val if isinstance(z, str)] if isinstance(val, list) else []): S += [(f, q) for q in re.split(r"(?<=\)\.)\s", s) if ASK.search(q)]
    if S: n += 1; out.append({"id": "REV-FE-ROW-%02d" % n, "book": "Rev", "from": "the reviewed row " + r["decision_id"], "ruling": "none: the passage's own words", "verses": v(r["span"]), "verses_from": "the item's own words", "source": {"path": "Rev/close/reviewed_book_joined.v1.jsonl", "sha256": sha(JB), "list": r["decision_id"], "position": [f for f, _ in S]}, "what": " ".join(dict.fromkeys(q for _, q in S)), "why": "The passage sends this question on in its own fields: " + ", ".join(dict.fromkeys(f for f, _ in S)) + ".", "status": "open", "tier": "TRANSCRIBED"})
L = g(HERE / "later_rulings.v2.json")["rulings"]; span = SPAN["accepted"]
for y in out:
    if y["verses_from"] == "the row its finding names" or y["verses_from"] == "the item's own words":
        ids = [k for k, s in span.items() if s in y["verses"].split(", ")]; r = [{"about": z["about"], "by": z["by"], "decision": z["decision"]} for k in ids for z in L.get(k, [])]
        if r and not y["id"].startswith("REV-FE-WB"): y["later_rulings"] = r
_c = lambda s: tuple(map(int, s.split(":")))          # the passages a question is about, by its verses, in the final numbering; a finding's own number (L2O-W2-008) is not a passage number
def _rng(s):
    o = []
    for m in re.findall(r"\d{1,2}:\d{1,2}-\d{1,2}:\d{1,2}|\d{1,2}:\d{1,2}(?:-\d{1,2})?(?!\d*:)", s): a, _, b = m.partition("-"); a = _c(a); o.append((a, _c(b) if ":" in b else (a[0], int(b)) if b else a))
    return o
FIN = [(json.loads(l)["decision_id"], *[_c(z) for z in (v(json.loads(l)["span"]).split("-") * 2)[:2]]) for l in JB.decode("utf-8").splitlines()]
for y in out: y["decision_ids"] = [i for i, a, b in FIN if any(a <= q and p <= b for p, q in _rng(y["verses"]))]
# what later rulings did to the words a question speaks of: measured, and no answer to the question by itself
_g = lambda s, n=5: (lambda L: [" ".join(L[i:i + n]) for i in range(len(L) - n + 1)])(re.findall(r"[a-z0-9:']+", s.lower().replace("\u2019", "'")))
def _fl(o): return [z for q in o.values() for z in _fl(q)] if isinstance(o, dict) else [z for q in o for z in _fl(q)] if isinstance(o, list) else [str(o)]
CH = collections.defaultdict(list); NEW = {r["decision_id"]: r for r in map(json.loads, JB.decode("utf-8").splitlines())}
for c in g(opt("--changes", SP / "Rev/close/reviewed_book_changes.v1.json"))["changes"]: CH[c["row_id"]].append(c)
ACC = {r["decision_id"]: r for k in range(1, 11) for r in map(json.loads, (SP / ("Rev/review/accepted/W%d_rows.jsonl" % k)).read_text(encoding="utf-8").splitlines())}
for y in out:
    if y["id"].startswith(("REV-FE-ROW", "REV-FE-PLAN", "REV-FE-ORCH", "REV-FE-BOSS")): continue
    gone, field = [], []
    for k in y["decision_ids"]:
        now = {z for t in _fl(NEW[k]) for z in _g(t)}
        for c in CH[k]:
            if y["id"].startswith("REV-FE-WB") and all(w.startswith("C") and w[1:] for w in c["why"]): continue          # one of the 26 corrections: from the same round as this question
            field.append("%s %s" % (k, c["field"])); was = {z for t in _fl(ACC[k][c["field"]]) for z in _g(t)}; q = _g(y["what"]); m = [i for i, z in enumerate(q) if z in was and z not in now]; runs = []
            for i in m: runs[-1].append(q[i].split()[-1]) if i - 1 in m else runs.append(q[i].split())
            R = [z for z in c["why"] if not re.fullmatch(r"V\d+", z)]; V = [z for z in c["why"] if re.fullmatch(r"V\d+", z)]
            if m: gone.append({"decision_id": k, "field": c["field"], "words": [" ".join(z) for z in runs], "changed_by": " and ".join(([("the whole-book rulings, " + ", ".join(R))] if R else []) + ([("the orchestrator's byte fixes after the validator suite, " + ", ".join(V) + " (Rev/review/coverage/validator_fixes.v3.json)")] if V else [])) + " in reviewed_book_changes.v1.json"})
    if field: y["fields_changed_since"] = field
    if gone: y["words_since_reworded"] = gone
# the two addenda, joined after the close: their lines are copied byte for byte, so none of the fields measured above is added to them
TAIL = b""
for name, want in (("routed_items.addendum_1.jsonl", "f5e4e5053b7dedda4a7fee71336138e1ee85402d09b5359bbf01510c88df7e49"), ("routed_items.addendum_2.jsonl", "fbfc41f8540125a91e62ee6d663b31fdd0a4536d037ef8f4b6359eb287f1e8e1")):
    b = (HERE / name).read_bytes()
    if sha(b) != want or not b.endswith(b"\n"): raise SystemExit("REFUSED: %s is not the addendum that was joined" % name)
    TAIL += b
late = [json.loads(l) for l in TAIL.decode("utf-8").splitlines()]; print(len(late), "items joined from the two addenda")
ids = [y["id"] for y in out + late]; assert len(set(ids)) == len(ids); B = "".join(json.dumps(y, ensure_ascii=False) + "\n" for y in out).encode("utf-8") + TAIL; T = OUT / "routed_items.v1.jsonl"
if "--check" in sys.argv: ok = T.read_bytes() == B; print("MATCH" if ok else "MISMATCH"); raise SystemExit(0 if ok else 1)
if "--write" in sys.argv:
    if T.exists() and T.read_bytes() != B: raise SystemExit("REFUSED: the list exists with other bytes")
    T.exists() or T.write_bytes(B); print(len(ids), "items", sha(B)[:12], dict(collections.Counter(re.sub(r"-\d+$", "", i) for i in ids)), "| set aside", dict(aside), "| no verses:", nov, "| with later rulings", sum("later_rulings" in y for y in out), "| fields changed since", sum("fields_changed_since" in y for y in out), "| words reworded since", [y["id"] for y in out if "words_since_reworded" in y])
