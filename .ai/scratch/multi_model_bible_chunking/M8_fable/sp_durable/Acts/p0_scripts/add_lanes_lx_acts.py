"""Draft Acts' lanes LX1-LX3 (the blind checks of its lexical_layer.py copy, OW-45, the 24:7 option included): three
templates from Matthew's (pinned below) by counted edits, and the entries of build_launch.py and append_launch_row.py.
Writes drafts under OUT_DIR only. usage: add_lanes_lx_acts.py SP OUT_DIR"""
import hashlib, re, sys
from pathlib import Path

SP, OUT = Path(sys.argv[1]), Path(sys.argv[2])
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
ML, AL = SP / "Matt/phase0_lanes", SP / "Acts/phase0_lanes"


def rep(s, old, new, n=1):
    if s.count(old) != n: raise SystemExit("REFUSED: %r matches %d, expected %d" % (old[:80], s.count(old), n))
    return s.replace(old, new)


def cut(s, a, b, new):
    """Replace from marker a up to (not including) marker b; each must occur once after the other."""
    i = s.index(a); j = s.index(b, i)
    if s.count(a) != 1: raise SystemExit("REFUSED: %r not unique" % a[:60])
    return s[:i] + new + s[j:]


OPTION = '''The copy makes ONE more change, allowed by the M8 orchestrator for Acts' copy only (REPORTED; the ruling is quoted in
`SP\\Acts\\decision_trail\\acts_24_7_word_data.v1.md`): a selftest-only option, `--accept-unaligned Acts.24.7=13`. RP prints
24:7 only in a separate file, ACT24.csv, of which upstream has no parsed copy, so its 13 words have no word data.
The option must be exactly this narrow:
- it names one verse and its exact word count, and the selftest fails if any other word is unaligned, if the count is not
  13, or if the verse aligns after all;
- it has no default and accepts no wildcard, and without it the selftest still fails;
- the result is PASS_WITH_DECLARED_GAP, never PASS, and the verdict line prints the verse, the count and the reason;
- `build`, `verse` and `lemma` behave as Revelation's do, and the products do not depend on it.

'''
DISK = "- The disk is nearly full. Before each command that builds, measure free space on C: by a script of yours. Below\n  1.2 GB, do not build: record it and stop.\n"
src, tpl = {}, {}
for k in ("LX1", "LX2", "LX3"):
    raw = (ML / ("BRIEF_%s.template.md" % k)).read_bytes(); src[k] = sha(raw); t = raw.decode("utf-8")
    title, rest = t.split("\n", 1)
    t = title + "\n\nLANE-MODEL: claude-opus-5-5\n" + rest
    t = rep(t, "# MATTHEW PHASE 0", "# ACTS PHASE 0")
    t = t.replace("(OW-11, OW-36)", "(OW-11, {{GRANT}})")
    if k != "LX3":
        t = rep(t, "\nMatthew follows it at the M8 orchestrator's request (REPORTED).", "\nActs follows it at the M8 orchestrator's request (REPORTED).")
        t = rep(t, "OW-19 makes two blind review lanes the floor.", OPTION + "OW-19 makes two blind review lanes the floor.")
    t = t.replace("SP\\Matt\\", "SP\\Acts\\").replace("--book Matt", "--book Acts").replace("matt_", "acts_")
    t = t.replace("The Matt row", "The Acts row").replace("the Matt row", "the Acts row").replace("the\n   candidate's Matt row", "the\n   candidate's Acts row")
    t = t.replace("Matt row", "Acts row")
    t = re.sub(r"\bMatthew's\b", "Acts'", t); t = re.sub(r"\bMatthew\b", "Acts", t)
    if re.search(r"(?i)matt", t): raise SystemExit("REFUSED: residue in %s: %s" % (k, re.findall(r"(?i).{0,40}matt.{0,30}", t)[:4]))
    t = t.replace("PORT_RECORD.v1.json", "PORT_RECORD.v2.json")
    tpl[k] = t

t = tpl["LX1"]
t = cut(t, "1. **The diff.**", "2. **What a witness pin names.**", '''1. **The diff.** Compare the candidate with the installed source byte for byte.
   - Exactly two changes may stand: (a) one row added for Acts in the `BOOKS` table, no existing row changed; (b) the
     selftest-only option described above, with its usage notes.
   - Every other byte, constant and function is identical. Record each hunk as line ranges with its sha256 and say
     which change it belongs to. A hunk that belongs to neither is a DEFECT.
''')
t = cut(t, "7. **The port record.**", "8. **Numbers", '''7. **The option, by its code.** With line numbers: where the flag is parsed and refused; where the built rows are compared
   with the declaration; where the result and the verdict line are formed; and the arms. Show that each point of the
   option's narrow form above holds, or give the input that breaks it. Think adversarially: name any built rows for
   which the option would hide a real misalignment. Show that `build`, `verse` and `lemma` never reach the new code.
   Every figure and claim in `PORT_RECORD.v2.json` must also be true of the bytes. Flag any claim stronger than its
   evidence (OW-18).
''')
t = rep(t, "`licences`, `records`, `numbers`", "`licences`, `option`, `records`, `numbers`")
tpl["LX1"] = t

t = tpl["LX2"]
t = cut(t, "1. **Build and determinism.**", "5. **The tokens.**", '''1. **Strict selftest, and determinism.** Run `--selftest --book Acts --workdir WORK\\strict`, with no other flag. It makes
   its own two builds, `WORK\\strict\\build1` and `WORK\\strict\\build2`. Record the exit code and every check's result.
   - The two witness-pin checks must PASS. For every check that fails, state exactly what fails.
   - Each product must be byte-identical across the two builds, and its sha256 must equal its `MANIFEST.v1.json` entry.
     Record the row counts and sha256 of the words and lemmas products.
2. **Undecoded parse codes.** For each set A code that no staged file decodes: its tokens, verse references and count, and
   the `parse_decoded` value, tier and why on every one of those rows. Any guessed decode is a DEFECT. Revelation's pinned
   ruling `ruling_x1b.json` (decision D1) bans one.
3. **The declared selftest.** Run it once more in `WORK\\declared`, naming exactly the codes you found in item 2 with
   `--accept-undecoded`, and `--accept-unaligned Acts.24.7=13`. Record the exit code, every check, the `result` and the
   `verdict` line. Its products must be byte-identical to item 1's.
4. **The option, by running it.** These make no build, so run them all: `Acts.24.*=13`, `Acts.24.7`, `Acts.1.1=13`, the flag
   given twice, and the flag without `--selftest`. Each must refuse. Then, in a script of yours, import a byte-identical
   copy of the candidate from `OUT` and call the option's own comparison on the built rows of item 1, altered in memory:
   another word unaligned; the verse aligned after all; one of its words aligned; a count of 12 and of 14. Each must be
   refused, and the unaltered rows accepted. Add any alteration you think could slip through.
''')
t = rep(t, "and chapters 17, 18 and 23 (SBLGNT prints no 17:21, 18:11 or 23:14).",
        "and chapters 8, 15, 19, 24 and 28. RP alone\n   prints 24:7 and WEB leaves 8:37, 15:34 and 24:7 without words; SBLGNT also lacks 19:41 and 28:29.")
t = cut(t, "8. **From a copy, and the book-specific inputs.**", "## Judgement you owe", '''8. **24:7 as a reader sees it.** Run `verse --book Acts 24.7 --products WORK\\declared\\build1`. Every one of its 13 RP words must
   be printed as UNRESOLVED, with no lemma, number, parsing or gloss. Record what the runs report about the per-book
   alignment input the tool derives (its `align_pin` path): whether it exists, and whether the tool refuses or reports.
   Never create that file.

''')
t = rep(t, "## Judgement you owe (item 4)", "## Judgement you owe (item 2)")
t = rep(t, "`verdict`, `builds`, `strict_selftest`, `undecoded`, `declared_selftest`, `copy_run`, `judgement`",
        "`verdict`, `builds`, `strict_selftest`, `undecoded`, `declared_selftest`, `option`, `verse_24_7`, `judgement`")
t = rep(t, "## Hard stops\n\n", "## Hard stops\n\n" + DISK + "- Only the two selftest runs may build. Make no third build.\n")
tpl["LX2"] = t

t = tpl["LX3"]
t = cut(t, "1. **The undecoded set, derived by you.**", "2. **Absent from every staged decode.**", '''1. **The undecoded set, derived by you.** Build once, with `build --book Acts WORK\\b1`. From the built products, by a script
   of yours, derive the complete set of set A parse codes whose rows carry no decode. For each code, record its token
   count and its verse references. The 13 words of 24:7 carry no parse code at all (RP prints them in a separate file
   with no parsed copy): say so, count them, and keep them out of the set.
''')
t = cut(t, "5. **The declared run.**", "6. **The D1 class.**", '''5. **How a code is declared.** From the candidate's own argument parser and selftest, with line numbers: how
   `--accept-undecoded` excuses a named code, and in which field the verdict lists it. Do not run the selftest: another
   lane does, and the disk is nearly full.
''')
t = rep(t, "every code in your set meets items 2-4, and the declared run passes.", "every code in your set meets items 2-4.")
t = rep(t, "   - the declared run's exit code;\n", "")
t = rep(t, "`verdict`, `strict_selftest`, `derived_set`", "`verdict`, `derived_set`")
t = rep(t, "`declared_selftest`, `d1_class`", "`declaration`, `d1_class`")
t = rep(t, "## Hard stops\n\n", "## Hard stops\n\n" + DISK + "- Make exactly one build.\n")
tpl["LX3"] = t
for k, t in tpl.items():
    if "\r" in t or t.count("#e1`.") != 1 or t.count("#e1") != 1: raise SystemExit("REFUSED: %s execution token" % k)

RO = "READ ONLY - NEVER RUN"
BL = '''# Lanes LX1-LX3 (Acts/p0_scripts/add_lanes_lx_acts.py): the blind checks of Acts' lexical_layer.py copy (OW-45), the
# selftest-only 24:7 option included, on the model of Matt/phase0_lanes. "workdir": a scratch build folder beside OUT,
# {{WORK}} in the template; products there derive from lexical_substrate and are never committed.
_RO = "READ ONLY - NEVER RUN"
LX_COMMON = [
    ("Acts/lexical_port/PORT_RECORD.v2.json", "READ", "the generator's record of the candidate: what it claims"),
    ("Acts/decision_trail/acts_24_7_word_data.v1.md", "READ", "why 24:7 has no word data, and the ruling on the option"),
    ("Acts/Acts_rp.txt", _RO + "; hash its raw bytes", "Acts' primary staged witness"),
    ("Acts/Acts_sbl.txt", _RO + "; hash its raw bytes", "Acts' secondary staged witness"),
    ("Acts/owner_inputs/lexical_candidates.v1.json", _RO + "; hash its raw bytes", "the licences file the tool opens "
     "for Acts"),
    ("../lexical_substrate/STAGING_RECEIPT.v1.json", "READ, through a script of yours", "the staging receipt of the "
     "lexical substrate"),
]
LX1_PINS = [
    ("Acts/lexical_port/lexical_layer.py", _RO + "; read in ranges and diff by script", "the CANDIDATE copy"),
    ("Rev/lexical/lexical_layer.py", _RO + "; read in ranges and diff by script", "Revelation's installed tool, the "
     "source of the copy"),
    ("Rev/lexical/INSTALL_RECEIPT.v1.json", "READ", "Revelation's install receipt, which pins the source"),
    ("Rev/Rev_rp.txt", _RO + "; hash its raw bytes", "Revelation's primary staged witness"),
    ("Rev/Rev_sbl.txt", _RO + "; hash its raw bytes", "Revelation's secondary staged witness"),
    ("Rom/Rom_rp.txt", _RO + "; hash its raw bytes", "Romans' primary staged witness"),
    ("Rom/Rom_sbl.txt", _RO + "; hash its raw bytes", "Romans' secondary staged witness"),
    ("Rev/owner_inputs/lexical_candidates.v1.json", _RO + "; hash its raw bytes", "Revelation's licences file"),
    ("Acts/acts_stage_report.json", "READ", "Acts' staging report, which records its witnesses' digests"),
    ("../lexical_substrate/A_rp_parsed_nt/ACT.csv", _RO + "; hash its raw bytes", "the set A file the Acts row names"),
    ("../lexical_substrate/B_sblgnt_morphgnt_nt/65-Ac-morphgnt.txt", _RO + "; hash its raw bytes", "the set B file "
     "the Acts row names"),
]
LX2_PINS = [
    ("Acts/lexical_port/lexical_layer.py", "RUN only by the commands the brief names, from its pinned path or a "
     "byte-identical copy in OUT; never modify it", "the CANDIDATE copy"),
    ("Rev/phase0_landed/X1B/ruling_x1b.json", "READ, through a script of yours", "Revelation's pinned ruling; its "
     "decision D1 names the undecoded codes accepted by declaration and bans a guessed decode"),
]
LANES["LX1"] = {
    "attempt": "acts_lexical_install_lx1_a1",
    "work": "checking a per-book copy of a deterministic lexical tool, by its bytes and code",
    "pins": lambda c: LX1_PINS + LX_COMMON + c,
}
LANES["LX2"] = {
    "attempt": "acts_lexical_install_lx2_a1", "workdir": True,
    "work": "checking a per-book copy of a deterministic lexical tool, by running it",
    "pins": lambda c: LX2_PINS + LX_COMMON + c,
}
LANES["LX3"] = {
    "attempt": "acts_lexical_codes_lx3_a1", "workdir": True,
    "work": "confirming, by running a deterministic lexical tool, that its undecoded parse codes are honestly undecoded",
    "pins": lambda c: LX2_PINS + LX_COMMON + c,
}


'''
b = (AL / "build_launch.py").read_bytes().decode("utf-8")
b = rep(b, "def sha(b):\n", BL + "def sha(b):\n")
b = rep(b, '.replace("{{OUT}}", str(out))\n', '.replace("{{OUT}}", str(out))\n            .replace("{{WORK}}", str(work))\n')
b = rep(b, '    out = SCR / ("lane_" + L + tag)\n', '    out = SCR / ("lane_" + L + tag)\n    work = SCR / ("work_" + L + tag)\n')
b = rep(b, "    out.mkdir(parents=True, exist_ok=True)\n", '    out.mkdir(parents=True, exist_ok=True)\n    if spec.get("workdir"):\n        work.mkdir(parents=True, exist_ok=True)\n')
APP = '''LANES["LX1"] = ("acts_lexical_install_lx1_a1", "lexical_install_lx1",
                "blind check of Acts' lexical_layer.py copy by its bytes and code: one BOOKS row and the selftest-only "
                "24:7 option, and nothing else. Writes in OUT only")
LANES["LX2"] = ("acts_lexical_install_lx2_a1", "lexical_install_lx2",
                "blind check of Acts' lexical_layer.py copy by running it: strict and declared selftests, the 24:7 "
                "option attacked, tokens and provenance sampled. Writes in OUT and its build folder only")
LANES["LX3"] = ("acts_lexical_codes_lx3_a1", "lexical_codes_lx3",
                "blind check that the layer's undecoded parse codes are honestly undecoded. Writes in OUT and its build "
                "folder only")
PRODUCER.update({"LX1": "this lane (the byte check of the lexical copy)", "LX2": "this lane (the run check of the lexical copy)",
                 "LX3": "this lane (the check of undecoded codes)"})
CATCHER.update({k: "the orchestrator's install gate, which needs all three; Fable at the campaign-end review (OW-28)"
                for k in ("LX1", "LX2", "LX3")})
'''
p = (AL / "append_launch_row.py").read_bytes().decode("utf-8")
p = rep(p, "if set(PRODUCER) != set(LANES) or set(CATCHER) != set(LANES):\n", APP + "if set(PRODUCER) != set(LANES) or set(CATCHER) != set(LANES):\n")
OUT.mkdir(parents=True)
for n, s in [("BRIEF_%s.template.md" % k, v) for k, v in tpl.items()] + [("build_launch.py", b), ("append_launch_row.py", p)]:
    d = s.encode("utf-8")
    if b"\r" in d: raise SystemExit("CR in " + n)
    if n.endswith(".py"): compile(d, n, "exec")
    (OUT / n).write_bytes(d); print(n, sha(d))
print("matthew templates", {k: v[:12] for k, v in src.items()})
