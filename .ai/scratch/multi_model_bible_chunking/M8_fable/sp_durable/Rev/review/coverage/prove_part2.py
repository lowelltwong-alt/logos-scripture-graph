"""prove_part2.py: for every change that is not label-only: the marks and sides it speaks of, measured. MARK: RP starts (pmarks_Rev.json rp_paragraph_starts) at the row's first verse, inside it, and at the verse after it; every verse a new sentence names together with a mark, a break or a paragraph start must be one of the 65 starts (or, in a denial, must not be). SIDE: near names a verse inside the row, far one outside it."""
import collections, json, re, sys
from pathlib import Path
from split_table import A, B
S = Path(__file__).resolve().parents[1]; M = json.loads(next(Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev").rglob("pmarks_Rev.json")).read_text(encoding="utf-8")); ST = {tuple(map(int, x[4:].split("."))) for x in M["rp_paragraph_starts"]}
R = collections.OrderedDict((r["decision_id"], r) for r in map(json.loads, (S / "lane_WBC/work/t_patched2.jsonl").read_text(encoding="utf-8").splitlines())); V = [tuple(map(int, l.split("\t")[0][4:].split("."))) for l in next(Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev").rglob("Rev_rp.txt")).read_text(encoding="utf-8").splitlines() if l.startswith("Rev.")]
sp = lambda r: tuple(tuple(map(int, x[4:].split("."))) for x in r["span"].split("-")); c = lambda t: "%d:%d" % t; sent = lambda s: re.split(r"(?<=[.])\s", s)
def marks(d): a, b = sp(R[d]); nx = V[V.index(b) + 1] if V.index(b) + 1 < len(V) else None; return [("first verse", a)] * (a in ST) + [("inside", x) for x in V if a < x <= b and x in ST] + [("verse after", nx)] * (nx in ST)
MK = re.compile(r"\bmark|pilcrow|paragraph|\bbreaks?\b|layout|\bRP\b"); out = []; bad = []
for x in B:
    d = x["row_id"]; a, b = sp(R[d]); p = []; new = [s for s in x["new"] for s in sent(s) if s not in " ".join(x["old"])] or x["new"]
    for s in new:
        if MK.search(s) and (set(x["codes"]) & {"P", "S", "R"}):
            q = re.sub(r"(?:rp|sbl|web):Rev\.\d+\.\d+", "", s)
            for m in re.finditer(r"(?:mark|pilcrow|paragraph|break)(?:s)?(?: (?:starts?|stands?|begins?|waits?))?(?: at| for)? (\d+:\d+)|(\d+:\d+)(?: carries| has) an? RP pilcrow", q):
                t = tuple(map(int, (m[1] or m[2]).split(":"))); deny = bool(re.search(r"\bno (?:RP )?pilcrow[^.;,]{0,30}$", q[:m.start(1) if m[1] else m.start()])); ok = (t in ST) != deny; p.append(("mark at %s%s: %s" % (c(t), " denied" if deny else "", "right" if ok else "WRONG"))); ok or bad.append((x["verses"], s))
        for m in re.finditer(r"\b(near|far)(?: side)?\b", s, re.I):
            w = re.search(r"\b(\d{1,2})[:.](\d{1,2})\b(?!/)", s[m.end():]); w = w if w and w.start() < 170 else None
            if re.match(r" side of \d+:\d+/\d+:\d+", s[m.end() - (5 if m[0].lower().endswith("side") else 0):]): w = re.search(r"/\d+:\d+[^0-9]*?(\d{1,2})[:.](\d{1,2})", s[m.end():])
            if not w: p.append("%s: no verse named after it" % m[0]); continue
            t = (int(w[1]), int(w[2])); ok = (a <= t <= b) == (m[1].lower() == "near"); p.append("%s = %s: %s" % (m[1].lower(), c(t), "right" if ok else "WRONG")); ok or bad.append((x["verses"], s))
    x["marks"] = ["%s (%s)" % (c(t), w) for w, t in marks(d)]; x["measured"] = p; out.append(x)
if __name__ == "__main__":
    print(len(out), "changes; checks", collections.Counter(q.rsplit(": ", 1)[1] for x in out for q in x["measured"])); [print("  WRONG?", y[0], y[1][:260]) for y in bad]
    print("--- pilcrow sentences with the marks of their row")
    for x in out:
        if set(x["codes"]) & {"P", "S", "R"}: print(x["verses"], x["marks"], [q for q in x["measured"] if q.startswith("mark")])
