"""The gate between the stages of a second judge: was every file of this stage shown to it whole, and nothing of a later stage before its time?
Reads the stored record of the run, never what the run says. Pass only when
 1 every file of the stage stands in tool results at 99.9% or more,
 2 no file of a LATER stage was shown (more than 2% of the lines only it holds),
 3 the run's memory was not shortened since the stage's first file was shown (a judge must still have in view what it rules on),
 4 for every stage after A, the result of the stage before had been saved (its Write or script stands before the first line of this stage).
usage: check_packet_read.py RECORD.jsonl --packets DIR --packet W2 --stage A|B|C|D|E [--saved NAME_OF_THE_RESULT_BEFORE]   |   --selftest"""
import json, re, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
for d in (HERE.parent / "coverage", Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\review\coverage")):
    if (d / "read_coverage_rom.py").exists(): sys.path.insert(0, str(d)); break
import read_coverage_rom as C
def events(text):
    """[(line number, kind, text)]: kind is shown, wrote, or compact"""
    out = []
    for n, l in enumerate(text.split("\n")):
        try: r = json.loads(l)
        except ValueError: continue
        if r.get("isCompactSummary"): out.append((n, "compact", ""))
        c = (r.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_result":
                t = b.get("content"); t = t if isinstance(t, str) else " ".join(x.get("text", "") for x in t or [] if isinstance(x, dict)); out.append((n, "shown", C.sq(re.sub(r"(?m)^\s*\d+(\t|\u2192)", "", t))))
            elif b.get("type") == "tool_use": out.append((n, "wrote", json.dumps(b.get("input"), ensure_ascii=False)))
    return out
def check(text, folder, packet, stage, saved=None):
    man = [json.loads(l) for l in (Path(folder) / "MANIFEST.v1.jsonl").read_text(encoding="utf-8").splitlines()]; man = [m for m in man if m["packet"] == packet]; ev = events(text); seen = "\n".join(t for _, k, t in ev if k == "shown"); bad = []
    P = {m["file"]: [p for l in (Path(folder) / m["file"]).read_text(encoding="utf-8").split("\n") for p in C.pieces(l)] for m in man}; now = [m["file"] for m in man if m["stage"] == stage]; later = [m["file"] for m in man if m["stage"] > stage]; first = None
    whole = {f: C.sq((Path(folder) / f).read_text(encoding="utf-8")) for f in P}; known = "\n".join(t for f, t in whole.items() if f not in later); other = "\n".join(t for f, t in whole.items() if f not in now)      # a later file may quote an earlier one: only what it alone holds counts
    for f in now:
        got = sum(len(p) for p in P[f] if p in seen) / max(1, sum(map(len, P[f])))
        if got < .999: bad.append("%s: only %.1f%% was shown" % (f, 100 * got))
    own = [p for f in now for p in P[f] if len(p) == 60 and p not in other]
    for n, k, t in ev:
        if k == "shown" and sum(p in t for p in own) >= 5: first = n; break
    if not own: bad.append("this stage holds no text of its own, so its start cannot be found")
    for f in later:
        q = [p for p in P[f] if len(p) == 60 and p not in known]; g = sum(p in seen for p in q) / max(1, len(q)); bad += [] if len(q) >= 5 else ["%s holds too little text of its own to be told apart" % f]
        if g > .02: bad.append("%s belongs to a later stage and was already shown (%.0f%%)" % (f, 100 * g))
    if first is not None and any(k == "compact" and n > first for n, k, _ in ev): bad.append("the run's memory was shortened after this stage began")
    if stage != "A" and saved != "-":          # "-": the first sitting of the whole-book judge, which has nothing to save before it
        if not saved: bad.append("name the result of the stage before with --saved")
        elif not any(k == "wrote" and saved in t and (first is None or n < first) for n, k, t in ev): bad.append("%s was not written before this stage was shown" % saved)
    return {"packet": packet, "stage": stage, "files": len(now), "verdict": "PASS" if not bad else "REFUSED", "problems": bad}
def selftest(folder):
    man = [json.loads(l) for l in (Path(folder) / "MANIFEST.v1.jsonl").read_text(encoding="utf-8").splitlines()]; rd = lambda f: (Path(folder) / f).read_text(encoding="utf-8"); g = {}
    show = lambda t: json.dumps({"message": {"content": [{"type": "tool_result", "content": "\n".join("%6d\t%s" % x for x in enumerate(t.split("\n"), 1))}]}}); wr = lambda n: json.dumps({"message": {"content": [{"type": "tool_use", "name": "Write", "input": {"file_path": n, "content": "{}"}}]}}); cp = json.dumps({"isCompactSummary": True, "message": {"content": "x"}}); D, U = wr("division.json"), wr("ruling.json")
    held = {m["packet"] for m in man}          # a folder that holds only some packets is tested on those
    for w in [x for x in ("W2", "W4", "W5") if x in held]:
        F = lambda s: [m["file"] for m in man if m["packet"] == w and m["stage"] == s]; A, B, K = ([show(rd(f)) for f in F(s)] for s in "ABC"); c = lambda L, s, sv=None: check("\n".join(L), folder, w, s, sv); ok = lambda n, x, want, word="": g.__setitem__(w + " " + n, x["verdict"] == want and (not word or any(word in y for y in x["problems"])))
        ok("A whole", c(A, "A"), "PASS"); ok("A, one file missing", c(A[:-1], "A"), "REFUSED", "was shown"); ok("A, one file cut in half", c(A[:-1] + [show(rd(F("A")[-1])[:len(rd(F("A")[-1])) // 2])], "A"), "REFUSED", "was shown")
        for i, x in enumerate(B): ok("A, passage file %d already shown" % (i + 1), c(A + [x], "A"), "REFUSED", "later stage")
        ok("B whole after the division", c(A + [D] + B, "B", "division.json"), "PASS"); ok("B before the division", c(A + B + [D], "B", "division.json"), "REFUSED", "not written before"); ok("B, last file missing", c(A + [D] + B[:-1], "B", "division.json"), "REFUSED", "was shown"); ok("B, memory shortened", c(A + [D] + B + [cp], "B", "division.json"), "REFUSED", "shortened")
        for i, x in enumerate(K): ok("B, earlier ruling file %d already shown" % (i + 1), c(A + [D] + B + [x], "B", "division.json"), "REFUSED", "later stage")
        ok("C whole after the ruling", c(A + [D] + B + [U] + K, "C", "ruling.json"), "PASS"); ok("C without a saved ruling", c(A + [D] + B + K, "C", "ruling.json"), "REFUSED", "not written before"); ok("its own words do not count", c([json.dumps({"message": {"content": [{"type": "text", "text": rd(f)} for f in F("A")]}})], "A"), "REFUSED", "was shown")
    if "W2" in held:
        F = lambda s: [m["file"] for m in man if m["packet"] == "W2" and m["stage"] == s]; A, B, K, X, Y = ([show(rd(f)) for f in F(s)] for s in "ABCDE"); Q, Z = wr("differences.json"), wr("part3.json"); c = lambda L, s, sv: check("\n".join(L), folder, "W2", s, sv)["verdict"]; own = A + [D] + B + [U] + K
        g["part 3 findings shown with the part"] = c(A + [D] + B + X[:1], "B", "division.json") == "REFUSED"; g["part 3 findings shown before the part is finished"] = c(own + X + [Q], "D", "differences.json") == "REFUSED"; g["part 3 findings after the part"] = c(own + [Q] + X, "D", "differences.json") == "PASS"; g["part 3, a file missing"] = c(own + [Q] + X[:-1], "D", "differences.json") == "REFUSED"
        g["part 3, earlier rulings shown early"] = c(own + [Q] + X + Y, "D", "differences.json") == "REFUSED"; g["part 3, earlier rulings after"] = c(own + [Q] + X + [Z] + Y, "E", "part3.json") == "PASS"; g["part 3, earlier rulings before its ruling"] = c(own + [Q] + X + Y + [Z], "E", "part3.json") == "REFUSED"
    F = lambda s: [m["file"] for m in man if m["packet"] == "BB2" and m["stage"] == s]; B, K, E = ([show(rd(f)) for f in F(s)] for s in "BCD"); N = wr("word_table.json"); c = lambda L, s, sv=None: check("\n".join(L), folder, "BB2", s, sv)["verdict"]
    g["BB2 B whole"] = c(B, "B", "-") == "PASS"; g["BB2 B, one ruling missing"] = c(B[:5] + B[6:], "B", "-") == "REFUSED"; g["BB2 B, word table shown"] = c(B + K[:1], "B", "-") == "REFUSED"; g["BB2 B, earlier ruling shown"] = c(B + E[:1], "B", "-") == "REFUSED"; g["BB2 word table whole"] = c(B + [U] + K, "C", "ruling.json") == "PASS"; g["BB2 word table before its ruling"] = c(B + K + [U], "C", "ruling.json") == "REFUSED"
    g["BB2 word table cut"] = c(B + [U] + [show(rd(F("C")[-1])[:2000])], "C", "ruling.json") == "REFUSED"; g["BB2 word table, earlier ruling shown too"] = c(B + [U] + K + E[:1], "C", "ruling.json") == "REFUSED"; g["BB2 earlier ruling after the word table"] = c(B + [U] + K + [N] + E, "D", "word_table.json") == "PASS"; g["BB2 earlier ruling before the second ruling"] = c(B + [U] + K + E + [N], "D", "word_table.json") == "REFUSED"; g["BB2 earlier ruling, second ruling missing"] = c(B + [U] + K + E, "D", "word_table.json") == "REFUSED"
    print("selftest", "PASS" if all(g.values()) else "FAIL", len(g), "cases; wrong:", [k for k, v in g.items() if not v]); return 0 if all(g.values()) else 1
if __name__ == "__main__":
    a = sys.argv; o = lambda k: a[a.index(k) + 1] if k in a else None
    if "--selftest" in a: sys.exit(selftest(o("--packets") or HERE))
    r = check(Path(a[1]).read_text(encoding="utf-8", errors="replace"), o("--packets") or HERE, o("--packet"), o("--stage"), o("--saved")); print(json.dumps(r, ensure_ascii=False, indent=1)); sys.exit(0 if r["verdict"] == "PASS" else 1)
