import hashlib, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pre_guard import require_clear
sp = Path(sys.argv[1]); pl = sp / "Rev/freeze/pending_ledger"; led = (sp.parent / "ERROR_PATTERN_LEDGER.v1.md").read_text(encoding="utf-8")
new = {}
d = (pl / "E-NEXT_D_theory_stated_as_fact.v2.md").read_text(encoding="utf-8").rstrip("\n")
new["E-NEXT_D_theory_stated_as_fact.v3.md"] = d + """

**Fourth item, an incomplete list (added 2026-12-10; MEASURED).** The erratum's list of places was built by searching for
the word "Markan", so it missed hardness_batch_02.json line 136, which says "Matthew re-orders Mark 1-6 material" and
names Mark only. Matthew's session pointed to it. The line is covered by
campaign/hardness_batch_02.erratum_ow18_markan.v1.addendum1.md; neither live planning file holds the phrase. Control: a
wording scan searches for the claim's forms (the named books together with the verbs of dependence: re-orders, follows,
uses, inherits, borrows, depends on), not for one label word.
"""
new["E-NEXT_E_mandated_text_and_crlf.md"] = """## E-NEXT (2026-12-10) - ORCHESTRATOR TEXT AND FILES NOT CHECKED AGAINST THEIR SURROUNDINGS: A MANDATED PARAGRAPH THAT CONTRADICTS ITS OWN BRIEFS, AND A LANDED FILE WRITTEN WITH CRLF

**First item (MEASURED by two blind checkers, R3A1 and R3A2; Rev/phase0_landed/R3A1 and R3A2).** The orchestrator's brief
for lane R3 ordered one hard-stop paragraph byte for byte into six review templates: "Never run any harness, test or tool
from its installed folder: copy it into OUT and run the copy." The same briefs already order the pinned RUN tools by
their SP path, and the boss brief orders apply_part_ruling.py run in place, which fails with FileNotFoundError when run
from a copy. Both checkers returned INSTALL_AFTER_FIXES. Observed impact: one fix-up before install; no review lane ran
under the contradictory text. Counterfactual: a lane obeying the paragraph would have skipped its mandatory tools or
stopped on every part.

**Root cause.** The paragraph was written from the incident it answers (E-NEXT_B's test run in place) and never read
against the instructions already in the templates it was going into.

**Second item (MEASURED; reported by Mark's session through the E-73 tree audit).** Rev/phase0_landed/X1R2F/apply_result.json
held 37 CRLF line ends. An orchestrator scratch script wrote it with write_text and no newline argument, which writes
CRLF on Windows; Rev/tools/check_atomic_isolation.py line 151 has the same defect. No record named its digest, so the
file was normalised to LF under the seven-book guard with an expected-before digest. Counterfactual: a digest recorded on
the CRLF bytes would not match the committed LF blob.

**Control.**
1. Text ordered into several files byte for byte is first rendered into each of them and read beside that file's own
   orders about the same act (here: where tools run). The builder's harness gets one arm that fails on the conflict.
2. Every scratch or lane writer passes newline="\\n"; the step that lands or installs files runs the EOL audit on the
   folder it wrote, not only the tree audit before `git add`.
"""
a = (pl / "OW-47_owner_answers_addendum.md").read_text(encoding="utf-8")
body = a.split("does not hold them.", 1)[0].split("Status: DRAFT for the next ledger window; numbered at append time from a fresh scan. ", 1)[1] + "does not hold them." + a.split("does not hold them.", 1)[1]
new["OW-47_owner_answers_addendum.v2.md"] = "## OWNER DIRECTIVE OW-47 ADDENDUM (2026-12-10) - THE OWNER'S TWO QUOTED ANSWERS THAT REVELATION'S R3 CHANGE CARRIES: PARSE DISAGREEMENTS, AND NO FABLE CAP\n\n" + body
# numbering: E-94 is fixed (other records cite it); the rest take free numbers above it
heads = [int(n) for n in re.findall(r"^## E-(\d+) ", led, re.M)]; ment = {int(n) for n in re.findall(r"\bE-(\d+)\b", led)}
assert max(heads) == 93 and not [n for n in ment if n > 93], (max(heads), [n for n in ment if n > 93])
for ow in ("OW-45", "OW-46", "OW-47"): assert not re.search(r"^## OWNER DIRECTIVE %s " % ow, led, re.M), ow
order = ["E-NEXT_A_outside_out.md", "E-NEXT_B_ungated_writes.md", "E-NEXT_C_composed_from_memory.md", "E-NEXT_D_theory_stated_as_fact.v3.md", "E-NEXT_E_mandated_text_and_crlf.md"]
num = {"E-NEXT_" + n[7]: "E-%d" % (95 + i) for i, n in enumerate(order)}
out = {}
for n in order:
    t = new.get(n) or (pl / n).read_text(encoding="utf-8")
    assert t.startswith("## E-NEXT "), n
    t = t.replace("## E-NEXT ", "## %s " % num["E-NEXT_" + n[7]], 1)
    for k, v in num.items(): t = t.replace(k, v)
    assert "E-NEXT" not in t, n
    out["%s_entry.md" % num["E-NEXT_" + n[7]]] = t
files = dict(new, **out)
require_clear(*["Rev/freeze/pending_ledger/" + f for f in files])
for f, t in files.items():
    with open(pl / f, "x", encoding="utf-8", newline="\n") as h: h.write(t.rstrip("\n") + "\n")
    print(f, hashlib.sha256((pl / f).read_bytes()).hexdigest()[:12], (pl / f).read_text(encoding="utf-8").splitlines()[0][:90])
