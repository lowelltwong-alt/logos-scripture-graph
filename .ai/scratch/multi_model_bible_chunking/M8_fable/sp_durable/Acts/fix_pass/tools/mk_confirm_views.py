"""Views for the confirm reader of Acts' fix round 1 (2026-12-22; the coordinating session's rulings of 05:13Z and later).
For every row that differs between OLD (review/r1/reviewed_rows.jsonl) and NEW (fix_pass/applied/rows_after_fix_lanes.v2.jsonl): one ITEM per changed field.
A string field shows its NEW text whole and each changed sentence OLD and NEW; a sentence that differs only by an added verse tag is counted, not listed
(citation_sweep checks those). A list field shows its OLD and NEW elements whole. A changed sentence in a field the sign rewrite touched is marked [SIGN]; the whole
sign-sentence list is written once as sign_sentences.jsonl. Each row shows its neighbours as CONTEXT: an unchanged neighbour's span and boundary_rationale, a changed
neighbour in another share its changed sentences. Six DESCRIPTION items: the e1/e2 disagreements, blind (no verdict of either run). NOTES for M8-Acts-113 (G2705,
with its word-layer line) and M8-Acts-031 (orchestrator fix). WITNESS LINES: RP, SBLGNT and WEB for every verse named in the changed sentences, each changed row's
first and last verse and the verse either side. Shares are cut in book order by material, at most --max characters. Create-only.
usage, from sp_durable: mk_confirm_views.py OUTDIR [--max 200000]"""
import argparse, difflib, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sys.dont_write_bytecode = True
SP = Path.cwd(); sys.path.insert(0, str(SP / "Acts" / "tools")); import acts_lib  # noqa: E402
OLD, NEW = "Acts/review/r1/reviewed_rows.jsonl", "Acts/fix_pass/applied/rows_after_fix_lanes.v2.jsonl"
PACK, SIGN, WORDS = "Acts/fix_pass/packs/pack_FX3.jsonl", "Acts/fix_pass/trial/sign_rewrite_changes.jsonl", "Acts/lexical/acts_words.v1.jsonl"
DISPUTES = [49, 53, 71, 128, 153, 180]
TAG = re.compile(r" \((?:rp|sbl|web):Acts\.\d+\.\d+\)"); SPLIT = re.compile(r"(?<=[.!?])\s+")
BOOKS = r"(?:Gen|Genesis|Exod|Exodus|Lev|Num|Deut|Deuteronomy|Josh|Judg|Sam|Kgs|Kings|Chr|Ps|Psa|Psalm|Psalms|Prov|Isa|Isaiah|Jer|Jeremiah|Ezek|Dan|Daniel|Hos|Joel|Amos|Mic|Hab|Zech|Mal|Matt|Matthew|Mark|Luke|John|Rom|Romans|Cor|Corinthians|Gal|Eph|Phil|Col|Thess|Tim|Titus|Heb|Hebrews|Jas|James|Pet|Peter|Jude|Rev)"
REF1 = re.compile(r"Acts\.(\d+)\.(\d+)"); REF2 = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,2})(?:[-–](\d{1,2})(?::(\d{1,2}))?)?(?![\d:])")
NOTES = {"M8-Acts-113": "NOTE (orchestrator fix, by the coordinating session's ruling of 04:53Z): G2705 was added to strong_or_hebrew_tags_used. The row names the kiss κατεφίλουν; no item of the fix lanes' packs allowed this field to change. Word-layer line: {w}",
         "M8-Acts-031": "NOTE (orchestrator fix, by the coordinating session's ruling of 05:13Z): in strongest_rejected_alternative, 'break at the next morning' became 'break at the next day' (7:26 reads τῇ ἐπιούσῃ ἡμέρᾳ, which names a day, not a morning)."}
rd = lambda p: [json.loads(l) for l in (SP / p).read_text(encoding="utf-8").splitlines() if l.strip()]  # noqa: E731
W = acts_lib.load_witnesses(); ALLV = sorted(set(W["rp"]) | set(W["web"]) | set(W["sbl"])); POS = {v: i for i, v in enumerate(ALLV)}


def refs(text):
    out = {(int(m[1]), int(m[2])) for m in REF1.finditer(text)}
    for m in REF2.finditer(text):
        if re.search(r"\b" + BOOKS + r"\.?\s$", text[max(0, m.start() - 16):m.start()]): continue
        a = (int(m[1]), int(m[2])); b = ((int(m[3]), int(m[4])) if m[4] else (a[0], int(m[3]))) if m[3] else a
        if a in POS and b in POS and POS[b] >= POS[a]:
            span = ALLV[POS[a]:POS[b] + 1]; out.update(span if len(span) <= 4 else [a, b])
        else: out.add(a)
    return {v for v in out if v in POS}


def wrap(t, n=900):
    """v2: no line longer than n characters (the Read tool may cut a line over 2000 characters, which would fail the 99% measure); breaks at a space, which it drops."""
    out = []
    for line in t.split("\n"):
        while len(line) > n:
            k = line.rfind(" ", 0, n); k = k if k > 0 else n; out.append(line[:k]); line = line[k + 1:] if line[k:k + 1] == " " else line[k:]
        out.append(line)
    return "\n".join(out)


def edge(span):
    a, b = [tuple(int(x) for x in s.split(".")[1:]) for s in span.split("-")]
    return {v for v in (a, b, ALLV[max(0, POS[a] - 1)], ALLV[min(len(ALLV) - 1, POS[b] + 1)])}


def sent_diff(o, n):
    os_, ns_ = SPLIT.split(o), SPLIT.split(n); sm = difflib.SequenceMatcher(None, [TAG.sub("", s) for s in os_], [TAG.sub("", s) for s in ns_], autojunk=False)
    pairs, tag_only = [], 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal": tag_only += sum(os_[i] != ns_[j] for i, j in zip(range(i1, i2), range(j1, j2)))
        else: pairs.append((os_[i1:i2], ns_[j1:j2]))
    return pairs, tag_only


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--max", type=int, default=200000); a = ap.parse_args()
    old, new = rd(OLD), rd(NEW); ids = [r["decision_id"] for r in new]; assert ids == [r["decision_id"] for r in old]
    sign = {(s["row"], s["field"].split("/")[1]) for s in rd(SIGN)}
    wl = [w for w in rd(WORDS) if w.get("ref") == "Acts.20.37" and w.get("witness") == "rp" and "G2705" in (w.get("strongs") or {}).get("value", [])]
    notes = dict(NOTES); notes["M8-Acts-113"] = notes["M8-Acts-113"].format(w="; ".join("%s %s %s" % (w["id"], w["token"], w["strongs"]["value"]) for w in wl) or "NONE FOUND")
    pack = (SP / PACK).read_text(encoding="utf-8").splitlines(); changed = [i for i in range(len(new)) if old[i] != new[i]]
    rows, sl, warn, n_item = {}, [], [], 0
    for i in changed:
        o, n, rid = old[i], new[i], ids[i]; parts, items, verses, ctx = [], [], edge(n["span"]), []
        for f in [k for k in n if o.get(k) != n.get(k)]:
            n_item += 1; iid = "I%03d" % n_item; items.append({"item": iid, "row": rid, "field": f, "kind": "CHANGE"})
            if isinstance(n[f], str) and isinstance(o.get(f), str):
                pairs, t = sent_diff(o[f], n[f]); txt = ["ITEM %s | %s | %s" % (iid, rid, f), "NEW (whole): " + n[f], "CHANGED SENTENCES (old, then new):"]
                for po, pn in pairs:
                    mark = " [SIGN]" if (rid, f) in sign else ""; txt += [" - OLD%s: %s" % (mark, " ".join(po) or "(none)"), "   NEW%s: %s" % (mark, " ".join(pn) or "(none)")]
                    verses |= refs(" ".join(po + pn)); ctx.append((f, pairs))
                    if mark: sl.append({"row": rid, "field": f, "old": " ".join(po), "new": " ".join(pn)})
                if t: txt.append("(%d more sentence(s) differ only by an added verse tag)" % t)
            elif isinstance(n[f], list):
                txt = ["ITEM %s | %s | %s (list)" % (iid, rid, f), "OLD:"] + ["  [%d] %s" % (k, x) for k, x in enumerate(o.get(f) or [])] + ["NEW:"] + ["  [%d] %s" % (k, x) for k, x in enumerate(n[f])]
                for x in set(map(str, n[f])) ^ set(map(str, o.get(f) or [])): verses |= refs(x)
                if (rid, f) in sign: sl += [{"row": rid, "field": f, "old": x, "new": ""} for x in o.get(f) or [] if x not in n[f]] + [{"row": rid, "field": f, "old": "", "new": x} for x in n[f] if x not in (o.get(f) or [])]
            else: txt = ["ITEM %s | %s | %s" % (iid, rid, f), "OLD: %s" % json.dumps(o.get(f), ensure_ascii=False), "NEW: %s" % json.dumps(n[f], ensure_ascii=False)]
            parts.append("\n".join(txt))
        rows[i] = {"id": rid, "span": n["span"], "parts": parts, "items": items, "verses": verses, "ctx": ctx}
    for d in DISPUTES:
        p = json.loads(pack[d - 1]); i = ids.index(p["row"]); n_item += 1; iid = "I%03d" % n_item
        c, v = (int(x) for x in p["verse"].split(":")); now = str(new[i]); here = TAG.sub("", p["sentence"]) in TAG.sub("", now)
        if not here: warn.append("pack line %d: sentence no longer in %s" % (d, p["row"]))
        tgt = i if i in rows else min(rows, key=lambda k: abs(k - i))
        rows[tgt]["parts"].append("DESCRIPTION ITEM %s | %s | %s\nThe sentence: %s\nIt describes verse %s as: %s\nJudge whether that description is true of verse %s, from the witness lines. Answer TRUE or UNTRUE with your reason." % (iid, p["row"], p["field"], p["sentence"], p["verse"], p["description"], p["verse"]))
        rows[tgt]["items"].append({"item": iid, "row": p["row"], "field": p["field"], "kind": "DESCRIPTION", "pack_line": d}); rows[tgt]["verses"].add((c, v))
    order = sorted(rows)

    def compose(mem):
        ms, out, vs = set(mem), [], set()
        for i in mem:
            r = rows[i]; out.append("=" * 8 + " ROW %s | span %s | row %d of %d" % (r["id"], r["span"], i + 1, len(new)))
            if r["id"] in notes: out.append(notes[r["id"]])
            out += r["parts"]; vs |= r["verses"]
            for j, side in ((i - 1, "BEFORE"), (i + 1, "AFTER")):
                if not 0 <= j < len(new): continue
                if j in ms: out.append("NEIGHBOUR %s %s: span %s (its changes are in this view)" % (side, ids[j], new[j]["span"]))
                elif j in rows: out.append("NEIGHBOUR %s %s (CONTEXT, judged in another view): span %s; its changed sentences: %s" % (side, ids[j], new[j]["span"], " || ".join("%s: %s" % (f, " ".join(pn)) for f, ps in rows[j]["ctx"] for _, pn in ps) or "(none outside lists)"))
                else: out.append("NEIGHBOUR %s %s (CONTEXT, unchanged): span %s; boundary_rationale: %s" % (side, ids[j], new[j]["span"], new[j].get("boundary_rationale", "")))
        out.append("=" * 8 + " WITNESS LINES (RP, SBLGNT, WEB)")
        for v in sorted(vs): out.append("Acts.%d.%d\n  RP: %s\n  SBLGNT: %s\n  WEB: %s" % (v + (W["rp"].get(v, "(no verse in RP)"), W["sbl"].get(v, "(no verse in SBLGNT)"), W["web"].get(v, "(no verse in WEB)"))))
        return wrap("\n\n".join(out)) + "\n"

    def greedy(cap):
        sh, cur = [], []
        for i in order:
            if cur and len(compose(cur + [i])) > cap: sh.append(cur); cur = []
            cur.append(i)
        return sh + [cur]
    best = None
    for cap in range(a.max, 100000, -5000):
        g = greedy(cap); key = (len(g), -min(len(compose(s)) for s in g))
        if best is None or key < best[0]: best = (key, g, cap)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=False); plan = {"old": OLD, "new": NEW, "cap": best[2], "warnings": warn, "shares": []}
    for k, s in enumerate(best[1], 1):
        t = compose(s).encode("utf-8"); (out / ("view_CR%d.md" % k)).write_bytes(t); its = [x for i in s for x in rows[i]["items"]]
        (out / ("items_CR%d.json" % k)).write_bytes((json.dumps(its, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
        nch = len(t.decode("utf-8")); plan["shares"].append({"share": "CR%d" % k, "rows": "%s..%s" % (ids[s[0]], ids[s[-1]]), "n_rows": len(s), "n_items": len(its), "chars": nch, "est_tokens_9": nch * 9, "est_tokens_14": nch * 14, "view_sha256": hashlib.sha256(t).hexdigest()})
    (out / "sign_sentences.jsonl").write_bytes("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in sl).encode("utf-8"))
    tc = sum(x["chars"] for x in plan["shares"]); plan.update(total_chars=tc, est_tokens_low=tc * 9, est_tokens_high=tc * 14, rows_changed=len(changed), items=n_item, sign_sentences=len(sl))
    (out / "plan.json").write_bytes((json.dumps(plan, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(json.dumps({k: plan[k] for k in ("cap", "rows_changed", "items", "sign_sentences", "total_chars", "est_tokens_low", "est_tokens_high", "warnings")}, ensure_ascii=False))
    for x in plan["shares"]: print(x["share"], x["rows"], x["n_rows"], x["n_items"], x["chars"])


main()
