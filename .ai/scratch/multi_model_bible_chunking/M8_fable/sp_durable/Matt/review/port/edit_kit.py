"""Port Luke's reader kit to Matthew, step 2: the book's own facts and four stated changes of design. Reads the files port_names.py wrote
and changes them in place; every edit names its old text and how often it must occur. Changes of design:
 (1) one word extract for the whole book, kept as xz (4.5 MB, not 180): the disk is nearly full (the M8 orchestrator's order of 2026-12-21);
 (2) sittings 1 and 2 of BOTH readers get the join packet (the orchestrator's order: two passages from beyond each sitting's end), so
     there is no separate join lane;
 (3) word_lookup.py gains `parsed`, the list of words the two editions parse differently (same order);
 (4) the brief carries no list of faults already known (same order: both readers judge the rows as they stand).
usage: edit_kit.py"""
import json, re
from pathlib import Path
H = Path(__file__).resolve().parent; rep = {}


def edit(name, pairs):
    p = H / name; t = p.read_text(encoding="utf-8")
    for old, new, n in pairs:
        c = t.count(old)
        if c != n: raise SystemExit("REFUSED: %s: %d not %d of: %s" % (name, c, n, old[:90]))
        t = t.replace(old, new)
    p.write_bytes(t.encode("utf-8")); rep[name] = len(pairs)


edit("mk_join_packets.py", [
    ("the two rows on each side of 8:56/9:1 and of 18:30/18:31.", "the two rows on each side of 12:21/12:22 and of 22:14/22:15.", 1),
    ("JOINS = {91: ((8, 56), (9, 1)), 92: ((18, 30), (18, 31))}", "JOINS = {91: ((12, 21), (12, 22)), 92: ((22, 14), (22, 15))}", 1)])

edit("word_lookup.py", [
    ('"""Look a word of Matt up in the reader extracts. Prints only; writes nothing. Never read an extract whole: each is about 8 MB.',
     '"""Look a word of Matthew up in the reader extract. Prints only; writes nothing. Never open the extract itself: it is 67 MB unpacked.', 1),
    ("       word_lookup.py WORDS_DIR rules                the rules of use that bind every claim drawn from this data\n",
     "       word_lookup.py WORDS_DIR rules                the rules of use that bind every claim drawn from this data\n"
     "       word_lookup.py WORDS_DIR parsed               every word the two editions parse differently, with both parsings\n", 1),
    ("import hashlib, json, sys", "import hashlib, json, lzma, sys", 1),
    ('    L = b.decode("utf-8").split("\\n"); return json.loads(L[0]), L[1:]', '    L = lzma.decompress(b).decode("utf-8").split("\\n"); return json.loads(L[0]), L[1:]', 1),
    ('v[1] not in ("verse", "word", "rules") or len(v) != (2 if v[1] == "rules" else 3)', 'v[1] not in ("verse", "word", "rules", "parsed") or len(v) != (2 if v[1] in ("rules", "parsed") else 3)', 1),
    ('    if v[1] == "verse":\n',
     '    if v[1] == "parsed":\n'
     '        h, L = rows(d, E[0]); got = [r for r in (json.loads(x) for x in L[:h["counts"]["words"]]) if r.get("editions_parse_differently")]\n'
     '        for r in got: print("%s %s word %d %s | %s" % (r["ref"].replace("Matt.", "").replace(".", ":"), r["witness"].upper(), r["index"], r["token"], json.dumps(r["editions_parse_differently"], ensure_ascii=False)))\n'
     '        print("%d entries. Cite both parsings and choose neither." % len(got)); return 0\n'
     '    if v[1] == "verse":\n', 1)])

edit("fake_reader.py", [
    ("if n == 100: x.update", "if n == 101: x.update", 1), ('"verse": "15:8"', '"verse": "20:1"', 1)])

edit("append_review_row.py", [("OW-48 grant; OW-49 lean process", "OW-36 grant; OW-49 lean process", 1)])
edit("land_reader.py", [
    ("(S1, S2, S3, J; F1.. later)", "(S1 to S3, F1 to F3)", 1), ("[--joins 91-92]", "[--joins 91-91]", 1),
    ('    tool = "assemble_review.py" if a.lane[0] == "S" else "assemble_review.py"\n', '    tool = "assemble_review.py"\n', 1)])

edit("build_reader_launch.py", [
    ("Ported from Mark's builder.", "Ported from Luke's builder (v2), whose source is Mark's.", 1),
    ("The message form, the efficiency block and write_once come from writer_lanes/build_writer_launch.py; the authority paragraph from the\nshared launch check, with role reader.\n",
     "The message form with Matthew's OW-36 authority paragraph, the efficiency block and write_once come from writer_lanes/build_writer_launch.py;\nthe sentence naming the lane's model comes from the shared launch check, with role reader.\n", 1),
    ("Version 2 (mk_v2.py): F1 and F2 also take a join packet, and lane J (Sonnet) reads the two joins alone.\n",
     "Sittings 1 and 2 of both readers also take a join packet: two rows on each side of the sitting's end. There is no separate join lane.\n", 1),
    ("--lane J|F1|F2|F3 [--execution", "--lane S1|S2|S3|F1|F2|F3 [--execution", 1),
    ('SITTING = {"1": (1, 4), "2": (5, 8), "3": (9, 11)}; JOIN = {"J": [91, 92], "F1": [91], "F2": [92], "F3": []}',
     'SITTING = {"1": (1, 4), "2": (5, 8), "3": (9, 12)}; JOIN = {k + n: j for k in "SF" for n, j in (("1", [91]), ("2", [92]), ("3", []))}', 1),
    (r'OUTS = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\matt_rv")', r'OUTS = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv")', 1),
    ('if lo <= k["n"] <= hi and lane != "J"]', 'if lo <= k["n"] <= hi]', 1),
    ('{g: lmc.ledger_range(w.M8, g) for g in ("OW-48", "OW-49")}', '{g: lmc.ledger_range(w.M8, g) for g in ("OW-36", "OW-49")}', 1),
    ('(*rng["OW-48"], *rng["OW-49"])', '(*rng["OW-36"], *rng["OW-49"])', 1),
    ('"the editions\' paragraph marks and where they differ")', '"where RP prints a pilcrow (`rp_paragraph_starts`, `rp_paragraph_midverse`), where the WEB starts a paragraph (`web_paragraph_starts`, `web_paragraph_midverse`), and where SBLGNT prints a sign (`sbl_variant_sites`): the source for every claim a row makes about a mark")', 1),
    ('SITTING.get(a.lane[1:], (1, 11))', 'SITTING[a.lane[1:]]', 1),
    (' need = set(range(lo, hi + 1)) if a.lane != "J" else {4, 5, 8, 9}; need |= {5} if a.lane == "F1" else {9} if a.lane == "F2" else set(); ext = [e for n, e in enumerate(wj["extracts"], 1) if n in need]', ' ext = wj["extracts"]', 1),
    ('    if [num(e["range"]) for e in wj["extracts"]] != [num(k["range"]) for k in man["packets"]]: raise SystemExit("REFUSED: the word extracts do not cover the packets\' ranges")\n',
     '    if len(ext) != 1 or num(ext[0]["range"]) != [num(man["packets"][0]["range"])[0], num(man["packets"][-1]["range"])[1]]: raise SystemExit("REFUSED: the word extract does not cover the packets\' range")\n', 1),
    ('"The word extracts, outside SP. The lookup checks each digest when it opens the file:"', '"The word extract, outside SP. The lookup checks its digest when it opens the file:"', 1),
    ('    if a.lane == "J":\n        sit = "**This is a short separate reading: packets 91 and 92, Matt %s and %s, 8 rows.** Other readings\\ntake the rest." % tuple(k["range"] for k in jj); each, run, wr = "91 and then 92", "Run " + jcmd, "`%s\\\\join_review.json`" % out\n    else:\n        sit = ', '    if True:\n        sit = ', 1),
    ('"**This sitting is packets %02d to %02d: Matt %s-%s, %d rows%s.**', '"**This sitting is packets %02d to %02d: Matthew %s-%s, %d rows%s.**', 1),
    ('and one short extra packet, %d: Matt %s, 4 rows"', 'and one short extra packet, %d: Matthew %s, 4 rows"', 1),
    ('"{{ABSENT}}": " and ".join(ab), "{{CALLS}}": "40" if a.lane == "J" else "130"', '"{{ABSENT}}": ", ".join(ab[:-1]) + " and " + ab[-1], "{{CALLS}}": "150"', 1),
    ('"{{WORDS_MB}}": str(round(sum(e["bytes"] for e in wj["extracts"]) / 1e6))', '"{{WORDS_MB}}": str(round(sum(e["unpacked_bytes"] for e in ext) / 1e6))', 1),
    ('w.MESSAGE.format(authority=lmc.authority_paragraph("Matt", w.M8, role="reader", model=model), brief=str(brief), sha=b, work=WORK, efficiency=eff, out=str(out))',
     'w.MESSAGE.format(ledger=str(w.LEDGER), lane=lmc.lane_sentence("Matt", "reader", model), brief=str(brief), sha=b, work=WORK, efficiency=eff, out=str(out))', 1)])
print(json.dumps(rep))
