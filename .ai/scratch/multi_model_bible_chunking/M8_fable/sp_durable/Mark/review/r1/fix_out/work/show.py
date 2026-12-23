"""show.py [-t] ID ... : print rows compactly, with RP and an SBLGNT word diff for the verses of the span (+1 each side)."""
import json, sys, re, difflib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
SRC = SP + r"\Mark\review\r1\reviewed_rows.jsonl"
FIX = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\fix\rows_fixed.jsonl"
def load(p):
    d = {}
    for l in open(p, encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
RP = load(SP + r"\Mark\Mark_rp.txt"); SB = load(SP + r"\Mark\Mark_sbl.txt")
KEYS = list(RP)
def diff(a, b):
    A, B = a.split(), b.split(); out = []
    for t, i, j, k, l in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if t != "equal": out.append("[%s=>%s]" % (" ".join(A[i:j]), " ".join(B[k:l])))
    return " ".join(out)
if __name__ == "__main__":
    a = sys.argv[1:]; text = "-t" in a; src = FIX if "-f" in a else SRC
    ids = [x for x in a if not x.startswith("-")]
    rows = {}
    for l in open(src, encoding="utf-8").read().split("\n"):
        if l.strip():
            r = json.loads(l); rows[r["decision_id"]] = r
    skip = {"book", "model_id", "non_authorizing", "review_status", "writer_part", "writer_decision_id", "writer_attempt_id", "language", "wj_or_red_letter_considered", "decision_id"}
    for i in ids:
        r = rows[i]
        print("=" * 8, i, r["chunk_index_in_book"], r["span"], r["confidence"], r["unit_type"], "frontier", r["frontier_flag_considered"], r["parent_collection"][:3], r["writer_decision_id"])
        for k, v in r.items():
            if k in skip or k in ("chunk_index_in_book", "span", "confidence", "unit_type", "parent_collection", "frontier_flag_considered"): continue
            if isinstance(v, list): print("# %s: %s" % (k, " | ".join("%d) %s" % (n, x) for n, x in enumerate(v))))
            else: print("# %s: %s" % (k, v))
        if text:
            s, e = r["span"].split("-"); s = KEYS.index(s); e = KEYS.index(e)
            for n in range(max(0, s - 1), min(len(KEYS), e + 2)):
                k = KEYS[n]; mark = "" if s <= n <= e else "(outside) "
                print(mark + k[5:], RP[k], " ||SBL", "ABSENT" if k not in SB else (diff(RP[k], SB[k]) or "="))
