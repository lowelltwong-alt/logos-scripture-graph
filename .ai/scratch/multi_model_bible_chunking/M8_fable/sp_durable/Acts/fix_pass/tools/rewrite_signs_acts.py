"""Rewrite the sign notes whose description is not on the signed words (kind SCENE in review/measures/sign_notes_not_on_the_signed_words.v1.jsonl), by the coordinating
session's ruling of 2026-12-21: each such description is replaced by the verse's signed words, taken straight from SBLGNT with their signs, in «» and tagged (sbl:Acts.C.V).
The scene's name is not kept (the ruling allows it to stay only where it is right, which a script cannot tell). Notes on the signed words (IN, ok) are not touched.
Only the plain cases are rewritten: the description stands once in its field right after its verse, and no other description names that verse in that field. The rest are
written to LEFT.jsonl, for the fix lane, with the verse's signed words beside them.
Checks before writing: every new quotation stands in SBLGNT at that verse and begins with a sign; every row is unchanged outside the replaced spans; nothing else moves.
usage: rewrite_signs_acts.py ROWS.jsonl LIST.jsonl SBL.txt OUT_ROWS.jsonl CHANGES.jsonl LEFT.jsonl"""
import collections, copy, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
src = Path(sys.argv[1]).read_text(encoding="utf-8"); rows = [json.loads(l) for l in src.split("\n") if l]; byid = {r["decision_id"]: r for r in rows}
L = [json.loads(l) for l in Path(sys.argv[2]).read_text(encoding="utf-8").split("\n") if l]
SBL = {tuple(int(x) for x in l.split("\t")[0].split(".")[1:]): l.split("\t", 1)[1] for l in Path(sys.argv[3]).read_text(encoding="utf-8").split("\n") if l.startswith("Acts.")}
def signed(v):
    """Each sign of the verse as SBLGNT prints it: a single sign with the one word after it, a pair with what stands between, the addition sign with the word after it."""
    t, o = SBL[v], []
    for m in re.finditer(r"⸂[^⸃]*⸃|⸄[^⸅]*⸅|[⸀⸁⸆]\s?[^\s⸀⸁⸂⸃⸄⸅⸆]+", t): o.append(re.sub(r"[,.;·:!?]+$", "", m[0]).rstrip())
    return o
per = collections.Counter((e["row"], e["field"], e["verse"]) for e in L)
def slot(r, ptr):
    """(container, key) of the string a pointer names; a list field "name[]" is resolved per item later."""
    ps = ptr.strip("/").split("/"); x = r
    for p in ps[:-1]: x = x[int(p)] if isinstance(x, list) else x[p]
    return x, ps[-1]
new = copy.deepcopy(rows); nb = {r["decision_id"]: r for r in new}; changes, left, E = [], [], []
for e in L:
    if e["kind"] != "SCENE": continue
    v = tuple(int(x) for x in e["verse"].split(":")); q = signed(v); pat = re.compile(r"(?<![\d:])%s(?![\d])(\s*\(|,\s*|\s+)%s(\))?" % (re.escape(e["verse"]), re.escape(e["words"])))
    cont, key = slot(nb[e["row"]], e["field"]); items = [(cont, key)] if not key.endswith("[]") else [(cont[key[:-2]], i) for i in range(len(cont[key[:-2]]))]
    found = [(c, k, m) for c, k in items for m in pat.finditer(c[k])]
    plain = len(found) == 1 and per[(e["row"], e["field"], e["verse"])] == 1 and q and (found[0][2][1].strip() != "(" or found[0][2][2])
    if not plain: left.append({**e, "why_left": "not found right after its verse" if not found else "several places" if len(found) > 1 else "verse named more than once in the field" if per[(e["row"], e["field"], e["verse"])] > 1 else "no sign found in SBLGNT" if not q else "an open bracket", "sblgnt_signed_words": q}); continue
    c, k, m = found[0]; old = c[k]
    rep = "%s %s (sbl:Acts.%d.%d)" % (e["verse"], " and ".join("«%s»" % w for w in q) if len(q) < 3 else ", ".join("«%s»" % w for w in q[:-1]) + " and «%s»" % q[-1], *v)
    c[k] = old[:m.start()] + rep + old[m.end():]
    for w in q:
        if w not in SBL[v] or w[0] not in "⸀⸁⸂⸄⸆": E.append("%s %s: %r is not a signed run of SBLGNT %s" % (e["row"], e["field"], w, e["verse"]))
    changes.append({"row": e["row"], "field": e["field"], "verse": e["verse"], "old_description": e["words"], "old": old, "new": c[k]})
# Nothing else moved: undo every change in a copy and compare with the original rows
chk = copy.deepcopy(new)
for ch in reversed(changes):
    cont, key = slot({x["decision_id"]: x for x in chk}[ch["row"]], ch["field"]); items = [(cont, key)] if not key.endswith("[]") else [(cont[key[:-2]], i) for i in range(len(cont[key[:-2]]))]
    hit = [(c, k) for c, k in items if c[k] == ch["new"]]
    if len(hit) != 1: E.append("cannot find the changed text of %s %s once" % (ch["row"], ch["field"])); continue
    hit[0][0][hit[0][1]] = ch["old"]
if chk != rows: E.append("the rows differ outside the replaced descriptions")
if E: sys.exit("REFUSED:\n- " + "\n- ".join(E[:20]))
for p, data in ((sys.argv[4], "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in new)), (sys.argv[5], "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in changes)), (sys.argv[6], "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in left))):
    with open(p, "xb") as fh: fh.write(data.encode("utf-8"))
print(json.dumps({"scene_notes": sum(e["kind"] == "SCENE" for e in L), "rewritten": len(changes), "left_for_the_fix_lane": len(left), "rows_changed": len({c["row"] for c in changes}), "why_left": collections.Counter(x["why_left"] for x in left)}, ensure_ascii=False))
