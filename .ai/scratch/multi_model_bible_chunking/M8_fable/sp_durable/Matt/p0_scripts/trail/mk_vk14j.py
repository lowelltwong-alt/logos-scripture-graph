"""v_k14 tenth step, P14: each blind reader's position after it read the row adds, word for word, the sentences of its review of the NEIGHBOURING reviewed row (the one that ends just before this passage, or begins just after it)
that name this passage's own edge as 'a/b'. Each seam was reviewed from both sides; the entry quoted only the side of its own rows. Readers K9 (031) and K57 (118) found the other side's answer left out; nb_review.py measured 217 such reader-entries. Whole rival or note when it names the seam; checks that name the seam or the passage verse at it.
usage: mk_vk14j.py V_K14I OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('" Note: " + x["note"] if x.get("note") else "", BADC(x)) for x in X)})', '" Note: " + x["note"] if x.get("note") else "", BADC(x)) for x in X) + NBR(w, S, a0, b0, d)})')
L = t.split("\n"); i = next(n for n, l in enumerate(L) if l.startswith("HALF = "))
L[i + 1:i + 1] = [
 'SPLS = lambda t_: [x_ for x_ in re.split(r"(?<=[.;!?])\\s+", t_ or "") if x_]; SV = lambda s_: ["%s:%s" % m_ for m_ in re.findall(r"Matt\\.(\\d+)\\.(\\d+)", s_)]  # P14',
 'def NBR(w, S, a0, b0, d):  # P14: the reader\'s words on this passage\'s edges, from its review of the neighbouring row',
 '    o_ = []',
 '    for seam, side, near in ((("%s/%s" % (prev(a0), a0)) if a0 != "1:1" else None, "before", lambda sp: SV(sp)[-1] == prev(a0)), (("%s/%s" % (b0, nxt[d])) if nxt[d] else None, "after", lambda sp: SV(sp)[0] == nxt[d])):',
 '        if not seam: continue',
 '        for x_ in [y_ for y_ in before if y_ not in S and near(before[y_]["span"])]:',
 '            r_ = V[w].get(x_)',
 '            if not r_: continue',
 '            own_t = json.dumps([V[w][s_] for s_ in S], ensure_ascii=False); ov = a0 if side == "before" else b0; VX = re.compile(r"(?<![\\d:])%s(?!\\d)" % re.escape(ov)); hit = [t_ for t_ in [r_.get("strongest_rival"), r_.get("note")] if t_ and seam in t_ and t_ not in own_t] + [c_["claim"] for c_ in r_.get("checked", []) if (seam in c_["claim"] or VX.search(c_["claim"])) and c_["claim"] not in own_t]',
 '            if hit: o_.append(" On this passage\'s edge %s, in its review of the row %s it (%s in the rows it reviewed): %s" % (seam, side, x_, " ".join(dict.fromkeys(hit))))',
 '    return "".join(o_)']
t = "\n".join(L); rep('mk_vk14h.py, mk_vk14i.py): P1-P13, P2 widened', 'mk_vk14h.py, mk_vk14i.py, mk_vk14j.py): P1-P14, P2 widened')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
