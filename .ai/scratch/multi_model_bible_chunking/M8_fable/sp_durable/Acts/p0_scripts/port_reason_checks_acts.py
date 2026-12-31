"""Port the three real-reason checks (K12 a rival named by verse, K13 no reused reason sentence, K14 the seam quoted; the
owner's order of 2026-12-14) from Matthew's installed validator into Acts', with harness cases, and turn C15's warning
round: it asked for a tradition to be attributed, and R40/R41 ask for no such teaching at all. The code is sliced from
Matthew's file, not retyped; one addition for Acts: RP alone prints 24:7, so a unit opening at 24:8 may quote it.
Nothing that was checked before is looser. usage: port_reason_checks_acts.py SP OUT_DIR   (drafts only)"""
import hashlib, sys
from pathlib import Path
SP, OUT = Path(sys.argv[1]), Path(sys.argv[2])
sha = lambda t: hashlib.sha256(t.encode("utf-8")).hexdigest()  # noqa: E731
rd = lambda p: (SP / p).read_bytes().decode("utf-8")  # noqa: E731
M, V, T = (rd(x) for x in ("Matt/writer_lanes/_validate_writer_part_matt.py", "Acts/writer_lanes/_validate_writer_part_acts.py",
                           "Acts/writer_lanes/_test_validate_writer_part_acts.py"))
print("inputs", sha(M)[:12], sha(V), sha(T))


def cut(s, a, b):
    if s.count(a) != 1: raise SystemExit("REFUSED: %r matches %d" % (a[:60], s.count(a)))
    i = s.index(a); return s[i:s.index(b, i)]


def sub(s, a, b, n=1):
    if s.count(a) != n: raise SystemExit("REFUSED: %r matches %d, expected %d" % (a[:70], s.count(a), n))
    return s.replace(a, b)


fn = cut(M, "def reused_reasons(rows, unattr):", "def main():")
blk = cut(M, "    for r in rows:\n        alt = str(", "    if [p for p, _ in spans] != sorted(p for p, _ in spans):")
blk = sub(blk, 'r"Matt\\.(\\d+)\\.(\\d+)-"', 'r"Acts\\.(\\d+)\\.(\\d+)-"')
blk = sub(blk, "R.norm_english(x)", "A.norm_english(x)")
blk = sub(blk, "GREEK_RUN.findall(why)", "A.GREEK_RUN.findall(why)")
blk = sub(blk, "        b, why = before[-1], ", "        start = (int(m[1]), int(m[2]))\n        prior = [before[-1]] + [v for v in rp if before[-1] < v < start]   # RP alone prints 24:7\n        b, why = before[-1], ")
blk = sub(blk, "(g.strip(STRIP) in rp.get(b, \"\") or g.strip(STRIP) in sbl.get(b, \"\"))", "any(g.strip(STRIP) in t.get(v, \"\") for v in prior for t in (rp, sbl))")
blk = sub(blk, "QUOTED.findall(why)", "EN_QUOTED.findall(why)")
line = lambda s, a: s[s.index("\n" + a) + 1:s.index("\n", s.index("\n" + a) + 1) + 1]  # noqa: E731
con = line(M, "REQ_PROSE = ") + line(M, "REASON_END = ") + sub(line(M, "QUOTED = "), "QUOTED = ", "EN_QUOTED = ")
con += ('TEACHING = re.compile(r"\\btradition|\\bdenominat|\\bpatristic|Church Father|\\b(?:Catholic|Protestant|Reformed|Lutheran|Anglican|"\n'
        '                      r"Methodist|Baptists|Pentecostal|[Cc]essationist|Restorationist|Oneness|Adventist|Jehovah)|\\b(?:Eastern|Greek) "\n'
        '                      r"Orthodox|\\b(?:churches|church|theologians|commentators|scholars) (?:has |have )?(?:hold|teach|read|see|under"\n'
        '                      r"stand|take|claim|argue|baptize|held|taught)", re.I)\n')
V2 = sub(V, "  C15 reviewer reading. WARNING C15-REVIEW naming the §8 rule 6 verses the span holds; WARNING C15-ATTRIBUTION for a\n"
            "      tradition clause with neither \"unattributed\", [REPORTED] nor [UNAVAILABLE].\n",
         "  C15 reviewer reading. WARNING C15-REVIEW naming the §8 rule 6 verses the span holds; WARNING C15-TEACHING for any\n"
         "      clause that names a church, tradition or school or says what one holds, whatever its tier (R40, R41).\n"
         "  K12-K14 real reasons (the owner's order of 2026-12-14; ported from Matthew's validator, same numbers): the rival is\n"
         "      named by a verse (K12); no reason sentence of five words or more stands in two rows (K13; a warning, K13-FRAME,\n"
         "      when only the verse numbers differ); boundary_rationale quotes two or more words of the verse before the unit,\n"
         "      English or Greek (K14; the book's first unit excepted).\n")
V2 = sub(V2, line(V2, "TRADITION = "), "")
V2 = sub(V2, line(V2, "UNATTR = "), con)
V2 = sub(V2, "\ndef main():", "\n" + fn + "def main():")
V2 = sub(V2, '''            if f not in STRUCTURAL and any(TRADITION.search(cl) and not UNATTR.search(cl)
                                           for cl in CLAUSE.split(texts.get(f, ""))):
                warnings.append("%s %s: a tradition clause with neither 'unattributed', [REPORTED] nor [UNAVAILABLE] "
                                "(C15-ATTRIBUTION)" % (did, f))
''', '''            hit = [cl for cl in CLAUSE.split(texts.get(f, "")) if TEACHING.search(cl)] if f not in STRUCTURAL else []
            if hit:
                warnings.append("%s %s: a clause names a church, tradition or school or what one holds; state none unless a "
                                "source saved in the project is quoted and named (C15-TEACHING, R40): %r" % (did, f, hit[0][:80]))
''')
V2 = sub(V2, "    if [p for p, _ in spans] != sorted(p for p, _ in spans):", blk + "    if [p for p, _ in spans] != sorted(p for p, _ in spans):")
T2 = sub(T, "        return json.loads(p.stdout)\n", '''        res = json.loads(p.stdout)
        if not name.startswith("K1"):   # the fixtures' plain reasons are stock on purpose; only K12-K14's cases test those
            res["problems"] = [x for x in res["problems"] if not re.search(r"\\(K1[234]\\)", x)]
            res["verdict"] = "RED" if res["problems"] else "GREEN"
        return res
''')
T2 = sub(T2, '''"C15_attribution_warn", "GREEN", wtag="C15-ATTRIBUTION")''', '''"C15_tradition_warn", "GREEN", wtag="C15-TEACHING")''')
T2 = sub(T2, '''"C15_unattributed_ok", "GREEN", nwtag="C15-ATTRIBUTION")''', '''"C15_unattributed_still_warns", "GREEN", wtag="C15-TEACHING")
for n_, t_ in (("named_church_reported", "Catholic readers take the gift another way [REPORTED]."),
               ("what_churches_hold", "Many churches hold another view of this verse [ASSUMED].")):
    expect("C15", "W01", ed(base("W01"), lambda r: add(r[0], "device_notes", t_)), "C15_teaching_" + n_, "GREEN", wtag="C15-TEACHING")
expect("C15", "W01", ed(base("W01"), lambda r: add(r[0], "device_notes", "The words «" + sl(RP[(2, 38)], 2) + "» of 2:38 can be read "
       "as cause or as purpose, and the churches of 9:31 are the subject there [INFERRED].")), "C15_words_read_two_ways_ok", "GREEN",
       nwtag="C15-TEACHING")''')
T2 = sub(T2, "# C15 reception neutrality (warnings only: reviewer reading)", "# C15 no church's, tradition's or school's teaching (R40, R41; warnings only: reviewer reading)")
CASES = '''# K12, K13, K14 (the owner's order on real reasons, 2026-12-14; ported from Matthew): the rows here get real reasons first
def real(rows, greek=False):
    """Give every row a rival verse, a reason of its own, and words of the verse before it (WEB's, or RP's)."""
    for r in rows:
        m = re.match(r"Acts\\.(\\d+)\\.(\\d+)-", r["span"])
        s = (int(m[1]), int(m[2]))
        n = chr(97 + s[0] % 26) + chr(97 + s[1] % 26) + chr(97 + s[1] // 26)
        r["strongest_rejected_alternative"] = "A close at %d:%d, with the %s matter, was weighed and lost [INFERRED]." % (s + (n,))
        r["boundary_rationale"] = re.sub(r"^Onset at", "The %s matter opens the onset at" % n, r["boundary_rationale"])
        r["boundary_rationale"] = re.sub(r"where the verse closes the speech row", "where the %s matter closes the speech row" % n, r["boundary_rationale"])
        if s != ORDER[0]:
            b = ORDER[IDX[s] - 1]
            q = "rp:Acts.%d.%d «%s»" % (*b, sl(RP[b], 3)) if greek else '"%s"' % " ".join(re.findall(r"[A-Za-z]+", WEB[b])[:2])
            r["boundary_rationale"] += " The unit before holds %s, and then the %s matter opens [INFERRED]." % (q, n)
    return rows


SAME = "The crowd leaves and a new speaker enters the house [INFERRED]."
K = "W05"
expect("K12-14", K, real(base(K)), "K1x_real_reasons_keep_every_other_check", "GREEN")
expect("K12-14", K, real(base(K), greek=True), "K14_greek_seam_quotation_accepted", None, ntag="(K14)")
for f_, t_ in (("no_verse", "An earlier close was weighed and lost, since the scene runs on [INFERRED]."), ("none_recorded", "none recorded [INFERRED]")):
    expect("K12-14", K, ed(real(base(K)), lambda r: upd(r[0], strongest_rejected_alternative=t_)), "K12_rival_" + f_, "RED", "(K12)")
expect("K12-14", K, ed(real(base(K)), lambda r: [add(x, "boundary_rationale", SAME) for x in r[:2]] and None), "K13_same_sentence_two_rows", "RED", "(K13)")
expect("K12-14", K, ed(real(base(K)), lambda r: (add(r[0], "boundary_rationale", SAME), add(r[1], "strongest_rejected_alternative",
       SAME.upper().replace("INFERRED", "EXTRACTED"))) and None), "K13_other_case_tier_and_field", "RED", "(K13)")
expect("K12-14", K, ed(real(base(K)), lambda r: add(r[0], "boundary_rationale", SAME)), "K13_sentence_in_one_row_ok", "GREEN")
expect("K12-14", K, ed(real(base(K)), lambda r: [add(x, "boundary_rationale", "The crowd of %s:%s leaves and a new speaker enters [INFERRED]." % tuple(
       re.match(r"Acts\\.(\\d+)\\.(\\d+)-", x["span"]).groups())) for x in r[:2]] and None), "K13_only_verse_numbers_changed_warns", "GREEN", wtag="K13-FRAME")
expect("K12-14", K, ed(real(base(K)), lambda r: upd(r[1], boundary_rationale=re.sub(r'holds "[^"]*"', "holds its own close", r[1]["boundary_rationale"]))),
       "K14_seam_not_quoted", "RED", "(K14)")
expect("K12-14", "W01", real(base("W01")), "K14_first_unit_of_the_book_excepted", "GREEN")
P247 = next(x["id"] for x in plan["parts"] if cv(x["start"]) <= (24, 8) <= cv(x["end"]))
expect("K12-14", P247, ed(real(base(P247, split=[(24, 8)])), lambda r: upd(holding(r, (24, 8)), boundary_rationale=re.sub(r'holds "[^"]*"',
       "holds, in RP's separate file, rp:Acts.24.7 «" + sl(RP[(24, 7)], 3) + "»", holding(r, (24, 8))["boundary_rationale"]))),
       "K14_rp_only_verse_24_7_quoted", K247, ntag="(K14)")

'''
last = '(OUT / "harness_results.json").write_bytes('
i = T2.index(last); j = T2.rfind("\n", 0, i) + 1
T2 = T2[:j] + CASES + T2[j:]
T2 = sub(T2, "def expect(arm, part, rows, name, verdict, tag=None, wtag=None, nwtag=None):", "def expect(arm, part, rows, name, verdict, tag=None, wtag=None, nwtag=None, ntag=None):")
T2 = sub(T2, '    ok = (res["verdict"] == verdict and (tag', '    ok = (verdict in (None, res["verdict"]) and (ntag is None or not any(ntag in p for p in res["problems"])) and (tag')
T2 = T2.replace("K247, ntag", "None, ntag")
OUT.mkdir(parents=True, exist_ok=True)
for n, s in (("_validate_writer_part_acts.py", V2), ("_test_validate_writer_part_acts.py", T2)):
    if "\r" in s: raise SystemExit("CR")
    compile(s, n, "exec"); (OUT / n).write_bytes(s.encode("utf-8")); print(n, sha(s))
