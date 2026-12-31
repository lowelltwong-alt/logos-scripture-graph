"""From build_record_launch_acts_v7.py and its template: v8 for reader K34 (the new entries' writers named) and build_prose_launch_acts.py for the prose readers. usage: port_v13.py TOOLSDIR OUTDIR DISPUTES"""
import hashlib, json, re, sys
from pathlib import Path
T, O = Path(sys.argv[1]), Path(sys.argv[2]); D = {e["decision_id"]: e for e in json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))["entries"]}
rd = lambda n: (T / n).read_text(encoding="utf-8"); dg = lambda n: hashlib.sha256((T / n).read_bytes()).hexdigest()
def sub(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
new = [k for k, e in D.items() if e["story_by"] != "claude-opus-5-5"]; print("written by the newer version:", {k: D[k]["story_by"] for k in new}); print("114:", D["M8-Acts-114"]["story_by"], D["M8-Acts-114"]["story_date"], "| 109:", D["M8-Acts-109"]["story_by"], D["M8-Acts-109"]["story_date"])
assert {D[k]["story_by"] for k in new} == {"claude-opus-5-6"} and "M8-Acts-109" in new
t = rd("BRIEF_RECORD_ACTS.v7.template.md"); names = "the entries and stories of " + ", ".join(new[:-1]) + " and " + new[-1]
t = sub(t, "the entry and story of M8-Acts-048 were written later, by its newer version, claude-opus-5-6, from the same records.", names + " were written later, by its newer version, claude-opus-5-6, from the same records.")
t = "<!-- v8 (the new entries' writer named; reader K34), made by port_v13.py from BRIEF_RECORD_ACTS.v7.template.md sha256 %s -->\n" % dg("BRIEF_RECORD_ACTS.v7.template.md") + t
(O / "BRIEF_RECORD_ACTS.v8.template.md").write_text(t, encoding="utf-8", newline="\n")
b0 = rd("build_record_launch_acts_v7.py"); b = sub(b0, 'TEMPLATE = "BRIEF_RECORD_ACTS.v7.template.md"', 'TEMPLATE = "BRIEF_RECORD_ACTS.v8.template.md"'); b = sub(b, "usage: build_record_launch_acts_v7.py --reader K17..K33 --packet review/record_check/packet_v5", "usage: build_record_launch_acts_v8.py --reader K34 --packet review/record_check/packet_v9")
b = "# v8 (brief template v8, reader K34), made by port_v13.py from build_record_launch_acts_v7.py sha256 %s\n" % dg("build_record_launch_acts_v7.py") + b; (O / "build_record_launch_acts_v8.py").write_text(b, encoding="utf-8", newline="\n")
p = b0[b0.index("import hashlib, json, re, sys"):]
p = sub(p, 'assert re.fullmatch(r"K\\d+", K), K', 'assert re.fullmatch(r"V\\d+", K), K'); p = sub(p, 'lane = "RECORD_" + K', 'lane = "PROSE_" + K'); p = sub(p, 'attempt = "acts_record_%s_a1" % K', 'attempt = "acts_prose_%s_a1" % K')
p = sub(p, 'WORK = "checking the saved record of why each candidate passage of the book was divided as it was"', 'WORK = "reading the corrected wording of the saved record of why each candidate passage of the book was divided as it was"')
p = sub(p, 'TEMPLATE = "BRIEF_RECORD_ACTS.v7.template.md"; ASM = "Acts/fix_pass/tools/assemble_record_check_acts_v3.py"', 'TEMPLATE = "BRIEF_PROSE_ACTS.v1.template.md"; ASM = "Acts/fix_pass/tools/assemble_prose_check_acts.py"')
i, j = p.index("# The word extracts of the review round"), p.index("def build(dry):")
p = p[:i] + '''n_p = sum(len(q["ids"]) for q in T["parts"]); n_c = sum(sum(q["changed"].values()) for q in T["parts"])
SHARE = "**Your share.** %d passages hold corrected wording, and two readers share them. You are %s, with %d passages and %d changed texts in %d files. Do not open the other reader's files.\\n\\n" % (N_ALL, K, n_p, n_c, len(T["parts"]))
order = [q["file"] for q in T["parts"]]; assert sorted(order) == sorted(T["files"]), "REFUSED: the todo's files and its parts disagree"
PINS = [(TODO, "READ whole, FIRST", "your files, their passages and the number of changed texts in each")] + [("%s/%s" % (PK, f), "READ whole, with the Read tool", "file %d of %d; its answer file is A%d.json" % (n, len(order), n)) for n, f in enumerate(order, 1)] + \\
       [(ASM, "RUN after you save answer files, with --so-far, and once at the end without it, as THE CHECK and FINISH say; do not edit", "it checks your answer files and writes your report")] + common(grant, rng)


''' + p[j:]
p = sub(p, 'for f, h in T["files"].items():\n', 'N_ALL = sum(len(q["ids"]) for f in sorted((SP / PK).glob("todo_V*.json")) for q in json.loads(f.read_text(encoding="utf-8"))["parts"])\nfor f, h in T["files"].items():\n')
i, j = p.index('    fill = {"{{SHARE}}"'), p.index("    for k, v in fill.items():")
p = p[:i] + '''    fill = {"{{SHARE}}": SHARE, "{{A_LIST}}": ", ".join("`A%d.json` for `%s`" % (n, f) for n, f in enumerate(order, 1)), "{{TODO}}": str(SP / TODO), "{{PACKET}}": str(SP / PK), "{{CALLS}}": "25", "{{N_ROWS}}": "154", "{{READER}}": K, "{{MODEL}}": MODEL, "{{ATTEMPT}}": attempt,
            "{{EXECUTION}}": attempt + "#e%d" % EX, "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\\n" % out, "{{OUT}}": str(out), "{{SP}}": str(SP), "{{PINS}}": "\\n".join(rows + uses)}
''' + p[j:]
h = '"""Build one prose reader\'s brief and launch message for Acts (R13, R253; the corrected wording is read by someone who did not write the script). Made by port_v13.py from build_record_launch_acts_v7.py sha256 %s: same gate, pins and pin guard.\nusage: build_prose_launch_acts.py --reader V1|V2 --packet review/record_check/prose_v1 [--execution N] [--dry-run [--show DIR]]"""\n' % dg("build_record_launch_acts_v7.py")
(O / "build_prose_launch_acts.py").write_text(h + p, encoding="utf-8", newline="\n"); compile(h + p, "x", "exec"); compile(b, "y", "exec")
