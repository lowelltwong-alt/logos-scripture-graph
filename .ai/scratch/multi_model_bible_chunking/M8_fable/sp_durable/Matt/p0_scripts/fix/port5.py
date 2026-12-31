"""Fifth step: the confirm reader judges the text before it sees the rows. usage: port5.py KIT_DIR"""
import sys
from pathlib import Path
K = Path(sys.argv[1])
def ed(name, L):
    p = K / name; t = p.read_text(encoding="utf-8")
    for a, b in L:
        if t.count(a) != 1: raise SystemExit("REFUSED: %s: %d of %r" % (name, t.count(a), a[:80]))
        t = t.replace(a, b)
    p.write_bytes(t.encode("utf-8"))
ed("mk_confirm_packet.py", [
 ('ap.add_argument("--part-kb", type=int, default=0);', 'ap.add_argument("--part-kb", type=int, default=0); ap.add_argument("--rows-note", help="a file whose text stands at the head of every rows file");'),
 ("def text(ids, head):\n    show, core = set(), set()\n", "def wide(v, lo, n): return lo + hashlib.sha256((\"%d:%d\" % v).encode()).digest()[0] % n  # how much text stands around rows differs from place to place, so that a passage's ends say nothing\n\n\ndef text(ids, head):\n    show, core = set(), set()\n"),
 ("show |= set(range(max(0, s - 2), min(len(web), e + 4)))", "show |= set(range(max(0, s - wide(web[s], 2, 4)), min(len(web), e + 1 + wide(web[e], 3, 4))))"),
 ('Verses marked (context) lie outside the rows you check.", ""]', 'A line of dashes parts two passages. Where a passage begins or ends says nothing about a division.", ""]'),
 ('t.append("## %d:%d%s" % (*web[i], "" if i in core else " (context)"))', 't.append("## %d:%d" % web[i])'),
 ('    return "\\n".join(t) + "\\n"\n', '    S = sorted(show); P = []\n    for i in S:\n        if P and i == P[-1][-1] + 1: P[-1].append(i)\n        else: P.append([i])\n    v = lambda i: "%d:%d" % web[i]  # noqa: E731\n    zone = sorted({x for k in ids for x in range(ix[sp2(A[k])[0]], ix[sp2(A[k])[1]] + 2) if x < len(web)} & {i for q in P for i in q[1:]}); st = {ix[sp2(r)[0]] for r in after}\n    PASS[len(PASS) + 1] = {"passages": [{"from": v(q[0]), "to": v(q[-1]), "verses": [v(i) for i in q]} for q in P], "edge_zone": [v(i) for i in zone], "row_starts": [v(i) for i in zone if i in st],\n                           "touch": {v(i): [k for k in ids if ix[sp2(A[k])[0]] - 1 <= i - 1 <= ix[sp2(A[k])[1]]] for i in zone}}\n    return "\\n".join(t) + "\\n"\n'),
 ("table = [] if not ren else", 'PASS = {}; note = Path(a.rows_note).read_text(encoding="utf-8").rstrip("\\n").split("\\n") + [""] if a.rows_note else []\ntable = [] if not ren else'),
 ('% (head, a.book), "", "## Part 1.', '% (head, a.book), ""] + note + ["## Part 1.'),
 ('"items": [it["n"] for it in I]})', '"items": [it["n"] for it in I], **PASS[i]})'),
 ('if a.part_kb: man["parts"] = parts', 'if a.part_kb: man["parts"] = parts; man["text_first"] = True')])
ed("assemble_confirm.py", [
 ('a = ap.parse_args(); j = lambda p:', 'ap.add_argument("--own-first", help="own_first.json from open_part.py finish; needed where the packet says text_first"); a = ap.parse_args(); j = lambda p:'),
 ('fsha = hashlib.sha256(Path(a.rows).read_bytes()).hexdigest()\n', 'if T.get("text_first"):\n    q = j(a.own_first) if a.own_first else {}; h = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731\n    if q.get("status") != "PASS" or [p["answers_sha256"] for p in q["parts"]] != [h(p) for p in a.answers] or [p["part"] for p in q["parts"]] != [p["part"] for p in T["parts"]]: E.append("run open_part.py finish first: the reader\'s own division of every part must be sealed before its rows were opened, and the answers must be the ones that finish read")\nfsha = hashlib.sha256(Path(a.rows).read_bytes()).hexdigest()\n')])
print("ok")
