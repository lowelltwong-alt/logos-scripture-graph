"""Builds the packet, the brief and the launch message of the edit check E1: one fresh Sonnet run that reads each text the second round changed, and says whether it reads right.
It gives no grade and is no trail reader. usage: mk_edit_check.py OLD.json NEW.json OUTDIR   (packet_E1.md; then BRIEF_EDIT_E1.md and launch_message_EDIT_E1.txt, ported from V4's)"""
import difflib, hashlib, json, re, sys
o, n = ({e["decision_id"]: e for e in json.load(open(p, encoding="utf-8"))["entries"]} for p in sys.argv[1:3]); D = sys.argv[3]
def leafs(x, p=()):
    if not isinstance(x, (dict, list)): return {p: x}
    return {k: v for i, y in (x.items() if isinstance(x, dict) else enumerate(x)) for k, v in leafs(y, p + (i,)).items()}
NAME = {"story": "the story", "still_open": "what is still open", "reason": "the reason", "words": "the words of a question sent to the end review"}
out, k = [], 0
for u in o:
    if o[u] == n[u]: continue
    a, b, L = leafs(o[u]), leafs(n[u]), []
    for p in b:
        if a.get(p) == b[p] or p[0] == "listed_because" or p[-1] == "reason_written_by": continue
        k += 1; x, y = re.findall(r"\s+|[^\s]+", a[p]), re.findall(r"\s+|[^\s]+", b[p]); t, gone = "", []
        for op, i, j, q, l in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            s = "".join(y[q:l]); t += s if op == "equal" else ("<<%s>>" % s if s.strip() else s + "<<>>")
            if op in ("delete", "replace") and "".join(x[i:j]).strip(): gone.append("".join(x[i:j]).strip())
        L.append("[%d] %s\n%s\nTaken out: %s\n" % (k, NAME[p[-1]].capitalize(), t, " | ".join(gone) or "nothing"))
    if L: out.append("## %s, %s\n\n%s" % (u, n[u]["passage"] if isinstance(n[u].get("passage"), str) else ", ".join(map(str, n[u]["spans"])), "\n".join(L)))
P = "# E1: the texts of the Acts record that the second round of corrections changed\n\n%d texts in %d passages. `<<` and `>>` stand around the words put in; they are not part of the record. `<<>>` marks a place where words were only taken out.\n\n%s" % (k, len(out), "\n".join(out))
open(D + "/packet_E1.md", "w", encoding="utf-8", newline="\n").write(P); print("packet", len(P), "characters,", k, "texts,", len(out), "passages")
