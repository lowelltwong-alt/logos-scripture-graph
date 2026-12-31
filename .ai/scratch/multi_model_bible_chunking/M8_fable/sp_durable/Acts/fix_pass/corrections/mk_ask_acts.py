"""The one later question to a record reader about its own thin or false reasons (rulings R210, R214 and R243 point 4; the form is Matthew's mk_ask.v2.py and mk_ptr.py).
For each reader it writes three files, create-only:
  ask_<K>.txt        the entries it is asked about, whole, as they now stand, with the verses of the passage and two on each side (RP, SBLGNT, WEB)
  ptr_<K>.txt        the short message that names that file by path and sha256, the passages, the neutral question word for word, and the reply form
  ask_<K>.facts.json what the later-answer record needs
It asks only about passages this reader called thin or false, says "corrected since" only when the entry differs from the one that reader read, and never says what was changed or by whom.
The passages left out (settled in the reader's own words) are named in the facts file.
usage (from sp_durable): mk_ask_acts.py DISPUTES_NOW.json READ_COPIES_DIR OUTDIR ASK_HOME K4:005,132 [K6:074 ...]
  ASK_HOME = the folder, below sp_durable, where the ask files will stand when the readers are asked, e.g. Acts/decision_trail/readers"""
import hashlib, json, re, sys, textwrap
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path[:0] = ["campaign/decision_index", "Acts/tools"]
import check_minimum_trail as C  # noqa: E402
import acts_lib  # noqa: E402
NOW, COP, OUT, HOME = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4].strip("/"); WIDE = 1500
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))  # noqa: E731
D = J(NOW); now = {e["decision_id"]: e for e in D["entries"]}; rows = {r["decision_id"]: r for r in map(json.loads, filter(str.strip, Path(D["rows_file"]).read_text(encoding="utf-8").split("\n")))}
assert sha(Path(D["rows_file"]).read_bytes()) == D["rows_sha256"]
read = {sha(p.read_bytes()): {e["decision_id"]: e for e in J(p)["entries"]} for p in sorted(COP.glob("disputes.as_read.v*.json"))}
RUN = {x["reader"]: x["run"] for x in J(COP / "trail_reader_test.v1.json")["readers"]}
W = acts_lib.load_witnesses(); V = sorted(set(W["web"]) | set(W["rp"]) | set(W["sbl"])); ix = {v: i for i, v in enumerate(V)}; seen = lambda s: " ".join(str(s).split())  # noqa: E731


def ends(span):
    a = re.findall(r"(\d+)\.(\d+)", span); assert len(a) == 2, span
    return tuple(map(int, a[0])), tuple(map(int, a[1]))


def ref(span):
    (a, b), (c, d) = ends(span); return "%d:%d-%d:%d" % (a, b, c, d) if a != c else "%d:%d-%d" % (a, b, d)


def verses(span):
    a, b = ends(span); o = []
    for v in V[max(0, ix[a] - 2): ix[b] + 3]:
        o.append("%d:%d%s" % (*v, "" if a <= v <= b else "   (outside the passage)"))
        o += ["  %s: %s" % (n, seen(W[k][v]) if v in W[k] else "(this edition does not print the verse)") for k, n in (("rp", "RP"), ("sbl", "SBLGNT"), ("web", "WEB"))]
    return o


def flat(x, at=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from flat(v, at + ("." if at else "") + k)
    elif isinstance(x, list):
        for n, v in enumerate(x): yield from flat(v, "%s[%d]" % (at, n))
    else: yield at, "(empty)" if x is None or x == "" else str(x)


def wrap(line):
    """A long line is cut only at a blank, and goes on in the next line after four blanks: the Read tool cuts lines above 2,000 characters."""
    return [line] if len(line) <= WIDE else textwrap.wrap(line, WIDE, subsequent_indent="    ", break_long_words=False, break_on_hyphens=False)


for arg in sys.argv[5:]:
    k, us = arg.split(":"); us = ["M8-Acts-" + u for u in us.split(",")]; rp = Path("Acts/decision_trail/readers/%s/record_check_%s.json" % (k, k)); R = J(rp)
    low = {g["decision_id"]: g for g in R["grades"] if g["grade"] != "real"}; assert set(us) <= set(low) and len(set(us)) == len(us), (k, us, sorted(low))
    was = read[R["disputes_sha256"].split()[0]]; assert R["rows_sha256"].split()[0] == D["rows_sha256"]
    chg = [u for u in us if u not in was or C.entry_digest(was[u]) != C.entry_digest(now[u])]; assert chg == us, ("not changed since", k, sorted(set(us) - set(chg)))
    one = len(us) == 1; new = [u for u in us if u not in was]; assert not new or one, "a new entry is asked about alone"; L = ["Acts record check: one question about %s you gave earlier. Do not open or run anything else; answer in one reply." % ("a grade" if one else "%d grades" % len(us)), "",
        "In your record check you graded the reasons of %s:" % ("this passage" if one else "these passages")] + ["- %s (Acts %s): %s" % (u, ref(rows[u]["span"]), low[u]["grade"]) for u in us]
    L += ["", "The %s been corrected since. Below %s as %s now %s, with every field, and the verses of the passage with two on each side." % (("entry has", "it stands whole", "it", "stands") if one else ("entries have", "they stand whole", "they", "stand"))]
    L[-1] = L[-1].replace("Below it stands whole as it now stands", "Below it is printed whole, as it now stands").replace("Below they stand whole as they now stand", "Below they are printed whole, as they now stand")
    if new: L[-1] = L[-1].replace("The entry has been corrected since.", "This passage had no entry when you read it, and it has one now.")
    L += ["RP = Robinson-Pierpont; SBLGNT = the SBL Greek New Testament; WEB = World English Bible. A line that starts with four blanks goes on from the line before it.", ""]
    for u in us:
        e = now[u]; L += ["===== %s (Acts %s) =====" % (u, ref(rows[u]["span"])), "", "THE VERSES"] + verses(rows[u]["span"]) + ["", "THE ENTRY AS IT NOW STANDS"]
        for a, t in flat(e):
            for n, x in enumerate(t.split("\n")): L += wrap(("%s: %s" % (a, x)) if not n else "    " + x)
        L += [""]
        assert seen(e["ruling"]["reason"]) in seen(" ".join(L)) and all(seen(t) in seen(" ".join(L)) for _, t in flat(e)), u
    form = ("Reply in exactly this form%s, and give no mark on the entry or the story:\n" % ("" if one else ", once for each decision")) + "\n".join("DECISION: %s\nGRADE: real, thin or false\nREASON: your reason, in one paragraph\n" % u for u in us)
    L += [C.ASKED_AGAIN + ("" if one else " Answer for each decision on its own."), "", form.rstrip("\n")]
    b = ("\n".join(L) + "\n").encode("utf-8"); T = b.decode("utf-8").split("\n"); big = max(map(len, T)); assert b"\r" not in b and big < 1900 and b.decode().count(C.ASKED_AGAIN) == 1, (k, big)
    f = OUT / ("ask_%s.txt" % k); f.open("xb").write(b); rel = "%s/%s/ask_%s.txt" % (HOME, k, k); full = str(Path(rel).absolute()).replace("/", "\\")
    m = ("Acts record check: one question about %s you gave earlier. It is the only one you will be asked.\n\nThe %s been corrected since your report. %s in one file, whole:\n\n%s\n(sha256 %s, %d lines)\n\n"
         "Read that file whole, to its last line. Open and run nothing else; that is what its first line means. Then answer in one reply, for %s:\n%s\n\nThe question: %s\n\n%s\n") % (
        "a grade" if one else "%d grades" % len(us), "entry of this passage has" if one else "entries of these passages have", "As it now stands, it is" if one else "As they now stand, they are", full, sha(b), len(T) - 1,
        "this passage" if one else "each passage", "\n".join("- %s (Acts %s)" % (u, ref(rows[u]["span"])) for u in us), C.ASKED_AGAIN, form.rstrip("\n"))
    if new: m = m.replace("The entry of this passage has been corrected since your report. As it now stands, it is in one file, whole:", "This passage had no entry when you wrote your report, and it has one now. It is in one file, whole:"); assert "had no entry" in m
    (OUT / ("ptr_%s.txt" % k)).open("xb").write(m.encode("utf-8"))
    fx = {"reader": k, "run": RUN[k], "first_report": rp.as_posix(), "first_report_sha256": sha(rp.read_bytes()), "first_model": R["reviewer_model"], "question": C.ASKED_AGAIN,
          "asked_about": [{"decision_id": u, "span": rows[u]["span"], "entry_sha256": C.entry_digest(now[u])} for u in us], "first": [{"decision_id": u, "grade": low[u]["grade"], "why": low[u]["why"]} for u in us],
          "not_asked": sorted(set(low) - set(us)), "ask_file": {"path": rel, "sha256": sha(b), "bytes": len(b), "lines": len(T) - 1}, "message_sha256": sha(m.encode("utf-8")), "disputes_sha256": sha(NOW.read_bytes())}
    (OUT / ("ask_%s.facts.json" % k)).open("xb").write((json.dumps(fx, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(k, [u[-3:] for u in us], "ask", len(b), "bytes", len(T) - 1, "lines, longest", big, "| message", len(m), "| not asked", [u[-3:] for u in fx["not_asked"]])
