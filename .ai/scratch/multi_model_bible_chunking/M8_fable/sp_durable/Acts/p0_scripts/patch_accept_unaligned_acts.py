"""Add the selftest-only option --accept-unaligned to ACTS' COPY of lexical_layer.py (an Acts-only departure from the
"BOOKS rows only" rule, allowed by the main session's message of 2026-12-14). Counted replacements on a pinned input;
the build, verse and lemma code is not touched, so the products keep their bytes.
usage: patch_accept_unaligned_acts.py CANDIDATE OUT_FILE   (create-only)"""
import hashlib, sys
from pathlib import Path

PIN = "538236585aa599e7da9e103580ec7f9f563bbe7bd35954b66e2bffb30164a537"
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
RULE = '''
# Acts' copy only (main session's ruling, 2026-12-14): the one verse a caller may declare unaligned with
# --accept-unaligned. No other verse, book or count is accepted, and without the flag the selftest still fails.
DECLARABLE_UNALIGNED = {"Acts": {"witness": "rp", "ref": "Acts.24.7", "words": 13,
                                 "reason": "printed only in ACT24.csv, with no parsed copy upstream"}}


def unaligned_flag(book, values):
    """--accept-unaligned REF=WORDS -> None or {"ref", "words"}; refuses anything that does not name the declarable verse."""
    if not values: return None
    d = DECLARABLE_UNALIGNED.get(book)
    if d is None: die("--accept-unaligned: no verse of %s may be declared" % book)
    if len(values) != 1: die("--accept-unaligned names one verse, once")
    m = re.fullmatch(r"([A-Za-z0-9]+\\.[0-9]+\\.[0-9]+)=([0-9]+)", values[0])
    if not m: die("--accept-unaligned needs REF=WORDS, for example %s=%d" % (d["ref"], d["words"]))
    if m.group(1) != d["ref"]: die("--accept-unaligned: only %s may be declared" % d["ref"])
    return {"ref": m.group(1), "words": int(m.group(2))}


def unaligned_gap(book, words, st, accept):
    """Compare the caller's declaration with what the built rows show; every departure is a problem."""
    d = DECLARABLE_UNALIGNED[book]
    total, un = {}, {}
    for r in words:
        if r["witness"] != d["witness"] or not norm(r["token"]): continue
        total[r["ref"]] = total.get(r["ref"], 0) + 1
        if r["aligned"]["value"] is not True: un[r["ref"]] = un.get(r["ref"], 0) + 1
    ref, p = accept["ref"], []
    if ref != d["ref"]: p.append("%s is not the declarable verse" % ref)
    others = {k: n for k, n in sorted(un.items()) if k != ref}
    if others: p.append("unaligned words outside the declared verse: %s" % json.dumps(others))
    got = un.get(ref, 0)
    if got == 0: p.append("%s has no unaligned word: the declaration is out of date" % ref)
    elif got != total[ref]: p.append("%s is only partly unaligned (%d of %d words)" % (ref, got, total[ref]))
    if got != accept["words"]: p.append("%s has %d unaligned words, %d declared" % (ref, got, accept["words"]))
    if accept["words"] != d["words"]: p.append("%d words declared, the ruling allows %d" % (accept["words"], d["words"]))
    if st["verses_differ"]: p.append("%d parsed verses differ from the staged text" % st["verses_differ"])
    if st["only_staged"] != [ref]: p.append("verses with no parsed text are %s" % json.dumps(st["only_staged"]))
    return {"ref": ref, "words": got, "witness": d["witness"], "reason": d["reason"], "declared_by_caller": accept, "problems": p}


def unaligned_arms(book, words, st, accept):
    """Each departure the ruling names, made on copies of the built rows; returns {arm: problem found}."""
    d = DECLARABLE_UNALIGNED[book]
    rp = [r for r in words if r["witness"] == d["witness"]]
    at = [i for i, r in enumerate(rp) if r["ref"] == d["ref"] and norm(r["token"])]
    other = next(i for i, r in enumerate(rp) if r["ref"] != d["ref"] and r["aligned"]["value"] is True)
    def flip(idx, v): return [dict(r, aligned=dict(r["aligned"], value=v)) if i in idx else r for i, r in enumerate(rp)]
    def bad(rows, s=st, acc=accept): return bool(unaligned_gap(book, rows, s, acc)["problems"])
    return {"another word unaligned": bad(flip({other}, False)), "the verse aligns after all": bad(flip(set(at), True)),
            "one of its words aligns": bad(flip({at[0]}, True)), "one word fewer in the text": bad([r for i, r in enumerate(rp) if i != at[0]]),
            "a count one too low declared": bad(rp, acc=dict(accept, words=d["words"] - 1)),
            "a count one too high declared": bad(rp, acc=dict(accept, words=d["words"] + 1)),
            "another verse declared": bad(rp, acc=dict(accept, ref=rp[other]["ref"])),
            "a parsed verse differs": bad(rp, s=dict(st, verses_differ=1)),
            "a second verse has no parsed text": bad(rp, s=dict(st, only_staged=st["only_staged"] + ["Acts.1.1"]))}


# ---- selftest
def selftest(ctx, workdir, accept_undecoded=None, accept_unaligned=None):
'''
R = [
    ("  lexical_layer.py --selftest --book Rev --workdir DIR [--accept-undecoded CODE ...]\n",
     "  lexical_layer.py --selftest --book Rev --workdir DIR [--accept-undecoded CODE ...] [--accept-unaligned REF=WORDS]\n"),
    ("     with --accept-undecoded; every such declaration and the gap itself are listed in the verdict's findings)\n",
     "     with --accept-undecoded; every such declaration and the gap itself are listed in the verdict's findings;\n"
     "     Acts' copy only: --accept-unaligned Acts.24.7=13 declares the one verse RP prints in a separate file that has\n"
     "     no parsed copy; the result is then PASS_WITH_DECLARED_GAP, never PASS, and the verdict line names the gap)\n"),
    ("\n# ---- selftest\ndef selftest(ctx, workdir, accept_undecoded=None):\n", RULE),
    ("    checks, findings = [], []\n    def check(name", "    checks, findings, gap = [], [], None\n    def check(name"),
    ('        st = al[w]\n        check("%s: every token with a Greek letter aligned (V1 under N1)" % w,',
     '        st = al[w]\n'
     '        if accept_unaligned and w == DECLARABLE_UNALIGNED[ctx.book]["witness"]:\n'
     '            gap = unaligned_gap(ctx.book, words, st, accept_unaligned)\n'
     '            check("%s: every token with a Greek letter aligned EXCEPT the declared gap, which is exactly as declared" % w, not gap["problems"], gap)\n'
     '            arms = unaligned_arms(ctx.book, words, st, accept_unaligned) if not gap["problems"] else {}\n'
     '            check("arms: every departure from the declared gap is refused", bool(arms) and all(arms.values()), arms)\n'
     '            findings.append({"finding": "declared gap: words with no parsed text, so no lemma, parsing or gloss", **gap})\n'
     '            continue\n'
     '        check("%s: every token with a Greek letter aligned (V1 under N1)" % w,'),
    ('    res = {"schema": "m8_lexical_layer_selftest.v1", "book": ctx.book, "tool_sha256": sha(Path(__file__).read_bytes()),\n'
     '           "result": "PASS" if all(c["result"] == "PASS" for c in checks) else "FAIL", "checks": checks, "findings": findings}\n',
     '    ok = all(c["result"] == "PASS" for c in checks)\n'
     '    result = "FAIL" if not ok else "PASS_WITH_DECLARED_GAP" if gap else "PASS"\n'
     '    verdict = result if not (ok and gap) else "PASS WITH DECLARED GAP: %s, %d words unaligned, %s" % (gap["ref"], gap["words"], gap["reason"])\n'
     '    res = {"schema": "m8_lexical_layer_selftest.v1", "book": ctx.book, "tool_sha256": sha(Path(__file__).read_bytes()),\n'
     '           "result": result, "verdict": verdict, "checks": checks, "findings": findings}\n'),
    ('    print(json.dumps({"result": res["result"], "checks"', '    print(json.dumps({"result": res["result"], "verdict": verdict, "checks"'),
    ('    return res["result"] == "PASS"\n', '    return ok\n'),
    ('help="selftest only: excuse one named undecodable set A code; listed in the verdict")\n    a = ap.parse_args(argv)\n',
     'help="selftest only: excuse one named undecodable set A code; listed in the verdict")\n'
     '    ap.add_argument("--accept-unaligned", action="append", default=[], metavar="REF=WORDS", help="selftest only, Acts only: declare the one verse with no parsed text and its word count")\n'
     '    a = ap.parse_args(argv)\n'
     '    if a.accept_unaligned and not a.selftest: die("--accept-unaligned is for --selftest only")\n'),
    ("        return 0 if selftest(ctx, a.workdir, a.accept_undecoded) else 1\n",
     "        return 0 if selftest(ctx, a.workdir, a.accept_undecoded, unaligned_flag(a.book, a.accept_unaligned)) else 1\n"),
]
b = Path(sys.argv[1]).read_bytes()
if sha(b) != PIN or b"\r" in b: raise SystemExit("REFUSED: input is %s" % sha(b))
s = b.decode("utf-8")
for old, new in R:
    if s.count(old) != 1: raise SystemExit("REFUSED: %r matches %d" % (old[:70], s.count(old)))
    s = s.replace(old, new)
out = s.encode("utf-8")
compile(out, "lexical_layer.py", "exec")
with open(sys.argv[2], "xb") as fh: fh.write(out)
print(sha(b)[:12], "->", sha(Path(sys.argv[2]).read_bytes()), len(out))
