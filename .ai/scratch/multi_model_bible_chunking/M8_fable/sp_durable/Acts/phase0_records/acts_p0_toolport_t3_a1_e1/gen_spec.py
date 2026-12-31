"""Lane T3: build OUT/spec_t3.py from line-anchored edits over the adapter's own pass-1 output (OUT/stage0, written by
the probe stage with an empty SUBS). Each edit becomes one exact-count substitution (count 1), simulated in order here
exactly as the adapter applies them. Writes spec_t3.py, spec_meta.json; compiles each result in memory only."""
import hashlib, json, os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, OUT)
from gen_spec_cm import CM  # noqa: E402
from gen_spec_ns import NORM, SUITE  # noqa: E402
from gen_spec_t import TEST  # noqa: E402

EDITS = {"check_marks.py": CM, "normalize_greek_in_json.py": NORM, "run_validator_suite.py": SUITE,
         "_test_marks_tools_acts.py": TEST}
LIN = "true lineage (where the line came from), not an Acts fact"
HEB = ("Hebrew-witness device vocabulary kept with its rule over an EMPTY Acts site set (fabrication class): no Acts "
       "witness carries a Hebrew code point or device word (MEASURED: 0 in Acts_rp.txt, Acts_sbl.txt, Acts_web_clean.txt); "
       "a positive claim is RED and a denial passes")
KEEP = {
    "check_marks.py": [
        ("(T3 port of Romans' check_marks.py", LIN),
        ("1Cor port from the predecessor's check_marks;", LIN),
        ("from Romans' port (Rom/tools/check_marks.py)", LIN),
        ("itself ported from John's, which came by way of the 1Cor port", LIN),
        ("The Hebrew-witness device arms keep their rule ids", HEB),
        ("identity_throughout: false", "names the offset map's own field to state that Acts is NOT identity (zones at offset zero)"),
        ("(re-pointed from Romans' zone case)", LIN),
        ("puncta_claim_in_ezek", "rule id kept from the predecessor toolkit (lineage); the arm is a fabrication class over an empty Acts site set"),
        ("ezek_controlling_rulings", "ruling id (lineage) for a book-neutral clause/negation rule that applies unchanged to Acts rows"),
        ("dan_controlling_agent_rulings", "ruling id (lineage) for a book-neutral scan rule that applies unchanged to Acts rows"),
        ("paseq", HEB),
        ("K/Q", HEB),
        ("qere", HEB),
        ("ketiv", HEB),
        ("samekh", HEB),
        ("parashah", HEB),
        ("MT ", "the Hebrew Bible tools' key-space name kept for API parity: acts_lib's MT_* names are the RP face at offset zero, so an MT key is the RP key"),
    ],
    "normalize_greek_in_json.py": [
        ("(T3 port of Romans' port, itself from John's port, which came by way of the 1Cor", LIN),
    ],
    "run_validator_suite.py": [
        ("JER SUITE UPGRADES, inherited by Ezek and then Dan", LIN + " (suite amendments carried forward unweakened)"),
        ("Dan amendment", LIN + " (D1, D2 and the placeholders member, kept unweakened)"),
        ("CWO-DAN-01", "predicate id (lineage) of the placeholders member, kept unweakened"),
        ("john_controlling_rulings_r1_a1", "ruling id (lineage) of TF-2 (S1-04), book-neutral"),
        ("T3 port to Acts (acts_p0_toolport_t3_a1#e1), from Romans' port", LIN),
        ("(john_p0_toolport_t3_a1#e1) and the 1Cor port before it", LIN),
    ],
    "_test_marks_tools_acts.py": [
        ("'ported' (from Romans' test", LIN),
        ("the 1Cor test SRC1, the predecessor test DANTEST", LIN),
        ('DANTEST = "Dan/tools/', LIN + " (a vector's source test path)"),
        ('SRC1 = "1Cor/tools/', LIN + " (a vector's source test path)"),
        ('SRC0 = "John/tools/', LIN + " (a vector's source test path)"),
        ('SRC_ROM = "Rom/tools/', LIN + " (this test's source path)"),
        ("Acts T3: a vector carried from Romans' test, which carried it from John's test", LIN),
        ('return "ported: %s (Romans lineage: ported: %s line %d (John lineage: %s))"', LIN + " (the lineage label every carried vector gets)"),
        ('RC = "ported: %s (Romans lineage: created)"', LIN + " (the lineage label of a vector Romans' lane created)"),
        ("cm_puncta_oshb", "vector id in the Daniel test it is ported from (lineage)"),
        ("puncta_claim_in_ezek", "rule id kept from the predecessor toolkit (lineage); ported vectors assert the arm stays a fabrication class over an empty Acts site set"),
        ("Romans lacked (sbl_renumbered", LIN + " (which zone kinds are new relative to the Romans port)"),
        ("acts_lib.VERSE_COUNT", "asserts acts_lib.VERSE_COUNT (verse_inventory counts) against the WEB face: the count-is-not-last-verse trap is what these lines test"),
        ("T3 vectors created in John", LIN),
        ("T3 (John's lane, kept for Romans and Acts)", LIN),
        ("Acts T3: the John section on its double-bracketed passage", LIN),
        ("T3 normalizer vectors created in John", LIN),
        ("Romans T3 (created there, ported here)", LIN),
        ("John's T3 --write case (ported)", LIN),
        ("identity_throughout", "asserts the offset map's own field is false (Acts is NOT identity)"),
        ("LINEAGE_LINE = re.compile(", "the classifier of lineage lines: it must name the predecessor books to recognise them"),
        ('r"FLAGS-|ruling|', "the classifier of lineage lines: it must name the predecessor books to recognise them"),
        ("PRED_TOTALS = {", "the predecessor verse totals, listed so that no tool string may carry one (a guard, lineage)"),
        ("no dan_lib import", "a guard that no tool imports the Daniel library"),
        ("ketiv", HEB + " (negative and positive test vectors)"),
        ("qere", HEB + " (negative and positive test vectors)"),
        ("Qere", HEB + " (disabled-vector reasons: Acts has no Qere tier)"),
        ("K/Q", HEB + " (negative and positive test vectors)"),
        ("paseq", HEB + " (negative and positive test vectors)"),
        ("MT ", "a ported fabrication vector ('MT C.V carries ... U+05C4 marks') that must stay RED in Acts"),
    ],
}


def build():
    subs, meta, facts = {}, {"logic": [], "edits": {}}, {}
    for tool, edits in EDITS.items():
        src = open(os.path.join(OUT, "stage0", tool), encoding="utf-8").read()
        lines = src.splitlines(keepends=True)
        cur, out, last = src, [], 0
        for a, b, new, logic in sorted(edits, key=lambda e: e[0]):
            if a <= last:
                raise SystemExit("overlap %s %d" % (tool, a))
            last = b
            old = "".join(lines[a - 1:b])
            newt = new if new.endswith("\n") else new + "\n"
            n = cur.count(old)
            if n != 1:
                raise SystemExit("NOT UNIQUE %s lines %d-%d: %d" % (tool, a, b, n))
            cur = cur.replace(old, newt)
            out.append((old, newt, 1))
            meta["edits"].setdefault(tool, []).append([a, b])
            if logic:
                meta["logic"].append(dict(tool=tool, lines="%d-%d" % (a, b), old_prefix=old.strip()[:80], **logic))
        compile(cur, tool, "exec")
        subs[tool] = out
        facts[tool] = {"edits": len(out), "sha256_expected": hashlib.sha256(cur.encode("utf-8")).hexdigest()[:16]}
    return subs, meta, facts


subs, meta, facts = build()
TOOLS = ["check_marks.py", "normalize_greek_in_json.py", "run_validator_suite.py", "_test_marks_tools_acts.py"]
parts = ['"""Lane T3 extra spec for _adapt_tools_acts.py (attempt acts_p0_toolport_t3_a1, execution acts_p0_toolport_t3_a1#e1,\n'
         'claude-opus-5-5, grader_fallback OW-25): check_marks.py, normalize_greek_in_json.py, run_validator_suite.py and\n'
         '_test_marks_tools_acts.py (from _test_marks_tools_rom.py, RENAME). Generated by gen_spec.py from line-anchored edits\n'
         'over the adapter\'s own pass-1 output; every SUBS entry is exact (count 1). No witness text is typed here: every\n'
         'Greek fixture is sliced from the Acts witness files by the test at run time.\n"""\n\n',
         "TOOLS = %r\n\n" % TOOLS,
         'RENAME = {"_test_marks_tools_acts.py": "_test_marks_tools_rom.py"}\n\n',
         "SUBS = {\n"]
for tool in TOOLS:
    parts.append("    %r: [\n" % tool)
    for old, new, n in subs[tool]:
        parts.append("        (%r,\n         %r,\n         %d),\n" % (old, new, n))
    parts.append("    ],\n")
parts.append("}\n\nKEEP = {\n")
for tool in TOOLS:
    parts.append("    %r: [\n" % tool)
    for k, why in KEEP[tool]:
        parts.append("        (%r,\n         %r),\n" % (k, why))
    parts.append("    ],\n")
parts.append("}\n")
spec = "".join(parts)
compile(spec, "spec_t3.py", "exec")
with open(os.path.join(OUT, "spec_t3.py"), "w", encoding="utf-8", newline="\n") as f:
    f.write(spec)
meta["facts"] = facts
meta["keep"] = {t: [{"substring": k, "why": w} for k, w in v] for t, v in KEEP.items()}
with open(os.path.join(OUT, "spec_meta.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(meta, f, ensure_ascii=False, indent=1)
# one fact the test asserts: which witness verses carry U+037E
sys.path.insert(0, os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts", "tools"))
import acts_lib as A  # noqa: E402
u = sorted("%s %d:%d" % (n, *k) for n, vs in (("rp", A._read_tsv("Acts_rp.txt")), ("sbl", A._read_tsv("Acts_sbl.txt")))
           for k, t in vs.items() if ";" in t)
print(json.dumps({"spec_sha256": hashlib.sha256(spec.encode("utf-8")).hexdigest(), "facts": facts,
                  "logic_changes": len(meta["logic"]), "u037e_verses": u}))
