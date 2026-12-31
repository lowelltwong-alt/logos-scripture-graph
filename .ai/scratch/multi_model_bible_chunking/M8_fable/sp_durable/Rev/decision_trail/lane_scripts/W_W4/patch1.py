p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W4\work\gen_w4_rows.py"
s = open(p, encoding="utf-8").read()
R = [
    ('    return "\\u201c%s\\u201d (rp:Rev.%d.%d)" % (rq(c, v, i, n), c, v)', '    return "%s (rp:Rev.%d.%d)" % (rq(c, v, i, n), c, v)', 1),
    ('    return "\\u201c%s\\u201d (sbl:Rev.%d.%d)" % (sq(c, v, i, n), c, v)', '    return "%s (sbl:Rev.%d.%d)" % (sq(c, v, i, n), c, v)', 1),
    ('    return "\\u201c%s\\u201d" % rq(c, v, i, n)', '    return rq(c, v, i, n)', 1),
    ('    return "\\u201c%s\\u201d" % sq(c, v, i, n)', '    return sq(c, v, i, n)', 1),
    ("this row's opening verse", "at the head of this row", 5),
    ("the opening verse here", "at the head of this row", 1),
    ("the opening verse of this row", "at the head of this row", 1),
    ("the opening verse of a chapter", "where a chapter starts", 1),
    ("a chapter's opening verse", "where a chapter starts", 2),
    ("the opening verse of chapter 8", "where a chapter starts", 1),
    ("A sign drives no seam here, and its content", "No seam here rests on a sign, and the sign content", 1),
    ("Which reading each sign marks is UNAVAILABLE", "Which reading stands behind each sign is UNAVAILABLE", 1),
    ("cannot be recovered from any staged file", "cannot be recovered from the witness texts at hand", 1),
    ("is not derivable from any staged file", "is not derivable from the witness texts at hand", 1),
    ("closing the throne scene of P12", "closing the throne scene before it", 1),
    ("and two rivals inside P15 contest the close", "and two rivals inside this parent contest the close", 1),
    ("because 8:6 opens P16", "because 8:6 heads the next parent", 1),
    ("and with the C-graded close this holds the row at medium_low", "and with the C-graded close this keeps my confidence moderate to low", 1),
    ("Confidence is medium_low because", "My confidence is moderate to low because", 1),
    ("so the row is held at low", "so my confidence in this row is weak", 1),
    ("counts as a row onset once the row before has closed", "counts as a row onset when what precedes it has closed", 1),
    ("and it stays with the strategy and with Fable", "and it stays a parent question for Fable", 1),
    ('def row(n, span, parent', '''LEADS = ["There is no RP pilcrow at ", "No RP pilcrow stands at ", "I find no RP pilcrow at ", "The RP layout has no pilcrow at "]


def _vary(n, txt):
    parts = txt.split("There is no RP pilcrow at ")
    out = parts[0]
    for k, p in enumerate(parts[1:]):
        out += LEADS[(n + k) % 4] + p
    return out


def row(n, span, parent''', 1),
    ('    return {"decision_id": "W4-%03d" % n', '''    rat, sra, notes = [_vary(n, x) for x in rat], [_vary(n + 1, x) for x in sra], [_vary(n + 2, x) for x in notes]
    return {"decision_id": "W4-%03d" % n''', 1),
]
for a, b, n in R:
    c = s.count(a)
    assert c == n, (a, c)
    s = s.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched", len(R))
