"""The short message that points a reader at its filed ask_<K>.txt (Luke's form: luke later_answer_K2.v1.json): path, digest, decisions with verses, the neutral question word for word, the reply form.
Everything is cut from the filed file; nothing typed. Refuses a file with a line above 1,900 characters (the Read tool cuts long lines).  usage: mk_ptr.py READERS_DIR FACTS_DIR OUTDIR K52 [K56 ...] (create-only)"""
import hashlib, json, re, sys
from pathlib import Path
R, FD, OUT = map(Path, sys.argv[1:4]); Q = "With the entry as it now stands, how do you grade the reason: real, thin or false? Give your reason."
for r in sys.argv[4:]:
    p = R / r / ("ask_%s.txt" % r); b = p.read_bytes(); t = b.decode("utf-8"); f = json.loads((FD / ("ask_%s.facts.json" % r)).read_text(encoding="utf-8")); assert b"\r" not in b and t.count(Q) == 1 and f["question"] == Q, r
    big = max(len(x) for x in t.split("\n")); assert big < 1900, (r, big); ids = [x["decision_id"] for x in f["asked_about"]]
    vs = {u: re.search(re.escape(u) + r" \((\d+:\d+-\d+:\d+)\)", t).group(1) for u in ids}; form = t[t.index("Reply in exactly this form"):].strip()
    m = ("Matthew record check: one question about %s you gave earlier. It is the only one you will be asked.\n\nThe entr%s been corrected since your report. %s in one file, exactly as the lean viewer prints an entry:\n\n%s\n(sha256 %s, %d lines)\n\n"
         "Read that file whole, to its last line. Open and run nothing else; that is what its first line means. Then answer in one reply, for %s:\n%s\n\nThe question: %s\n\n%s\n") % (
        "a grade" if len(ids) == 1 else "%d grades" % len(ids), "y of this passage has" if len(ids) == 1 else "ies of these passages have", "As it now stands, it is" if len(ids) == 1 else "As they now stand, they are", str(p.resolve()), hashlib.sha256(b).hexdigest(), t.count("\n") + (not t.endswith("\n")),
        "this passage" if len(ids) == 1 else "each passage", "\n".join("- %s (Matthew %s)" % (u, vs[u]) for u in ids), Q, form)
    (OUT / ("ptr_%s.txt" % r)).open("x", encoding="utf-8", newline="\n").write(m); print(r, len(m), "file", len(b), "bytes", t.count("\n"), "lines, longest", big, ids)
