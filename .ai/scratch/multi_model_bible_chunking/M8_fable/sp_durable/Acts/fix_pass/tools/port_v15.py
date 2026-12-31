"""The two halves the compaction voided (V1 parts 3 and 4, V2 parts 3 and 4) as the shares of two new prose readers, V3 and V4, two files each; and the brief template and launch builder that fit two files.
The passages' printed text is byte for byte that of prose_v1: only the first line (reader, file number) differs.
usage (from sp_durable): port_v15.py OUTDIR"""
import hashlib, json, sys
from pathlib import Path
O = Path(sys.argv[1]); PK = O / "prose_v2"; PK.mkdir(parents=True); P1 = Path("Acts/review/record_check/prose_v1"); sha = lambda b: hashlib.sha256(b).hexdigest()
for new, old in (("V3", "V1"), ("V4", "V2")):
    t = json.loads((P1 / ("todo_%s.json" % old)).read_text(encoding="utf-8")); nt = dict(t, reader=new, files={}, parts=[], characters=0, from_packet="prose_v1/todo_%s.json parts 3 and 4" % old)
    for n, q in enumerate(t["parts"][2:4], 1):
        b = (P1 / q["file"]).read_bytes(); assert sha(b) == t["files"][q["file"]]; s = b.decode("utf-8")
        head = "# Acts, the corrected record: %s, file %d of 4 (%d passages)\n" % (old, n + 2, len(q["ids"])); assert s.startswith(head) and old not in s[len(head):], q["file"]
        s = "# Acts, the corrected record: %s, file %d of 2 (%d passages)\n" % (new, n, len(q["ids"])) + s[len(head):]; f = "%s_P%d.md" % (new, n); (PK / f).write_text(s, encoding="utf-8", newline="\n")
        nt["files"][f] = sha((PK / f).read_bytes()); nt["parts"].append(dict(q, part=n, file=f, answer="A%d.json" % n)); nt["characters"] += len(s)
    (PK / ("todo_%s.json" % new)).write_text(json.dumps(nt, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(new, sum(len(q["ids"]) for q in nt["parts"]), "passages", sum(sum(q["changed"].values()) for q in nt["parts"]), "changed texts", nt["characters"], "characters")
(PK / "prose_set.json").write_bytes((P1 / "prose_set.json").read_bytes())
def port(src, dst, subs):
    s = Path("Acts/fix_pass/tools", src).read_text(encoding="utf-8")
    for a, b in subs: assert s.count(a) == 1, (src, s.count(a), a[:70]); s = s.replace(a, b)
    (O / dst).write_text(s, encoding="utf-8", newline="\n")
port("BRIEF_PROSE_ACTS.v1.template.md", "BRIEF_PROSE_ACTS.v2.template.md", [
    ("<!-- v1, for the readers of the corrected prose (V1, V2); its fixed parts follow", "<!-- v2, for the readers of the corrected prose with two files each (V3, V4); ported from v1 by port_v15.py; its fixed parts follow"),
    ("**Nobody has yet read the finished sentences.** You do.", "**The finished sentences in your files have no accepted reading yet.** You give it."),
    ("The record readers (K1 to K33 and P1, Sonnet models)", "The record readers (K1 to K34 and P1, Sonnet models)"),
    ("About six replies are enough:", "About four replies are enough:"),
    ("your todo file, and your first two packet files, each opened whole", "your todo file, and your two packet files, each opened whole"),
    ("3. the answer files for those two and, after them in the same reply, the command in FINISH with `--so-far` added;\n4. the other two packet files, whole, together;\n5. their answer files and, after them in the same reply, the command as FINISH gives it. Correct whatever it names;\n6. your final message.",
     "3. both answer files and, after them in the same reply, the command as FINISH gives it. Correct whatever it names;\n4. your final message."),
    ("Number the findings on from file to file.", "Number the findings on from the first file to the second.")])
port("build_prose_launch_acts.py", "build_prose_launch_acts_v2.py", [
    ('TEMPLATE = "BRIEF_PROSE_ACTS.v1.template.md"', 'TEMPLATE = "BRIEF_PROSE_ACTS.v2.template.md"'),
    ('%d passages hold corrected wording, and two readers share them. You are %s, with %d passages and %d changed texts in %d files. Do not open the other reader\'s files.\\n\\n" % (N_ALL, K, n_p,', 'The passages with corrected wording are shared among several readers. You are %s, with %d passages and %d changed texts in %d files. Do not open another reader\'s files.\\n\\n" % (K, n_p,'),
    ('"{{CALLS}}": "25"', '"{{CALLS}}": "15"')])
