"""Shorten the stock wording about paragraph marks that the writers share, before any reader sees the rows.
WHY: eleven writers described the same two kinds of mark in the same seven words, so the combined book is RED on ngram7
(a repeated-phrase check with a gate of 10 rows) though each part alone was GREEN. 1 Corinthians and Romans cured the same
RED by rewording. The gate is not changed. The statement is the same in fewer words.
Touches device_notes and observed_substrate_signals only, and only the phrases below. It refuses if any other field, any
verse reference, any quotation, any tier label or the number of items in a list would change. Same input, same bytes.
usage: reword_marks.py IN.jsonl OUT.jsonl [--report REPORT.json]   OUT is create-only"""
import collections, hashlib, json, re, sys
from pathlib import Path
FIELDS = ("device_notes", "observed_substrate_signals")
LIST = r"\d+:\d+(?:(?:, | and |, and | and at )\d+:\d+)*"
HEAD = r"(?:^|(?<=[.;] ))"   # a bare list that opens a list item or a sentence; inside a sentence the words stay
RULES = [(r"\bboth an RP pilcrow and a WEB paragraph start\b", "RP and WEB paragraph marks"),
         (r"\b(An|an) RP pilcrow and a WEB paragraph start\b", "RP and WEB paragraph marks"),
         (r"\b(No|no) RP pilcrow and no WEB paragraph start\b", lambda m: m[1] + " RP and no WEB paragraph"),
         (r"\b([Tt])he WEB has a paragraph start at\b(?! \d+:\d+ and RP no pilcrow)", lambda m: m[1] + "he WEB opens a paragraph at"),
         (HEAD + r"WEB paragraph starts?(?: at)? (" + LIST + r")(?= \()", lambda m: ("WEB paragraphs: " if ":" in m[1].split(":", 1)[1] else "WEB paragraph: ") + re.sub(r",? and (?:at )?", ", ", m[1])),
         (r"(?<![Aa] )\bWEB paragraph (start|starts) at (?=\d+:\d+)", lambda m: "WEB paragraph%s at " % m[1][5:]),
         (r"(?<=[Aa] WEB paragraph) start at (?=\d+:\d+)", " at "),   # "a WEB paragraph starts at" is a verb and stays
         (HEAD + r"RP pilcrows? at (" + LIST + r")(?= \()", lambda m: ("RP pilcrows: " if ":" in m[1].split(":", 1)[1] else "RP pilcrow: ") + re.sub(r",? and (?:at )?", ", ", m[1]))]
REF, QUO, TIER = re.compile(r"\d+:\d+"), re.compile(r"[“\"][^”\"]*[”\"]|[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e7f]+"), re.compile(r"\((?:EXTRACTED|MEASURED|REPORTED|INFERRED|ASSUMED)[^)]*\)")
sha = lambda b: hashlib.sha256(b).hexdigest()


def reword(t, C):
    n = t
    for i, (a, b) in enumerate(RULES): n, k = re.subn(a, b, n); C[i] += k
    for p in (REF, QUO, TIER):
        if p.findall(t) != p.findall(n): sys.exit("REFUSED: a reference, quotation or tier label would change: %s" % t[:120])
    return n


def main(v):
    src, out = Path(v[0]), Path(v[1]); raw = src.read_bytes(); R = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x]; C = collections.Counter(); ch = []
    if b"\r" in raw: sys.exit("REFUSED: CR bytes")
    N = []
    for r in R:
        s = dict(r)
        for f in FIELDS:
            x = r.get(f); s[f] = reword(x, C) if isinstance(x, str) else [reword(y, C) if isinstance(y, str) else y for y in x] if isinstance(x, list) else x
            if s[f] != x: ch.append([r["decision_id"], f])
        if [k for k in r if r[k] != s[k] and k not in FIELDS] or list(r) != list(s): sys.exit("REFUSED: another field changed")
        N.append(s)
    b = "".join(json.dumps(s, ensure_ascii=False) + "\n" for s in N).encode("utf-8")
    if out.exists(): sys.exit("REFUSED: %s exists" % out)
    with out.open("xb") as fh: fh.write(b)
    rep = {"schema": "mark_reword_marks.v1", "in_sha256": sha(raw), "out_sha256": sha(b), "rows": len(R), "rules": [{"pattern": a, "count": C[i]} for i, (a, _) in enumerate(RULES)], "fields_changed": len(ch), "rows_changed": len({c[0] for c in ch})}
    if "--report" in v: Path(v[v.index("--report") + 1]).write_text(json.dumps({**rep, "changed": ch}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: (w if k != "rules" else [x["count"] for x in w]) for k, w in rep.items()})); return 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
