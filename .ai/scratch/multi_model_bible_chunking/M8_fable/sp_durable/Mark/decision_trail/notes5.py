"""The closing notes brought up to date: four record readers, the later answer, the licence of the parsing codes, the find test and the whole-book reader. Counts come from the reports.
usage, from sp_durable: notes5.py NOTES.v3.md BLIND.txt|- FIND.txt|- OUT.md"""
import collections, json, re, sys
from pathlib import Path
s = Path(sys.argv[1]).read_text(encoding="utf-8"); J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); T = lambda p, d: d if p == "-" else Path(p).read_text(encoding="utf-8").strip()  # noqa: E731
R = {k: J("Mark/review/r1/record_%s_out/record_check_%s.json" % (k, k)) for k in ("K1", "K2", "K3", "K4")}; g = lambda *K: collections.Counter(x["grade"] for k in K for x in R[k]["grades"]); f = lambda *K: sum(len(R[k]["findings"]) for k in K)  # noqa: E731
assert all(d["verdict"] == "fail" for d in R.values()) and dict(g("K1", "K2")) == {"real": 100} and dict(g("K3", "K4")) == {"real": 68, "thin": 1}, (g("K1", "K2"), g("K3", "K4"))
nf = len({x["finding"] for x in J("Mark/decision_trail/reader_answers/changes_after_K3_K4.json")["not_followed"]}); b = f("K3", "K4")
def r(a, z):
    global s; assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, z)
i = s.index("| 8 Record of the hard decisions |"); j = s.index("\n", i)
s = s[:i] + ("| 8 Record of the hard decisions | Written by claude-opus-5-5; read in two rounds by four fresh Sonnet readers; then a newcomer given only the index | 97 hard decisions. **All four readers gave the write-up the verdict fail**, and none of them called a boundary wrong. Round one graded %d reasons, all real, and found %d faults in the write-up; all are corrected. Round two read the %d entries that had changed: %d reasons real and one thin, and %d findings, of which %d were followed and %d were not, each with its reason (`decision_trail/trail_reader_test.v1.json`). %s |"
    % (sum(g("K1", "K2").values()), f("K1", "K2"), len(R["K3"]["grades"]) + len(R["K4"]["grades"]), g("K3", "K4")["real"], b, b - nf, nf, T(sys.argv[3], "@@FIND@@"))) + s[j:]
r("- **The two readers of the record had no English text.** Our own script told them,", "- **The first two readers of the record had no English text.** Our own script told them,")
r("- Those two readers used different rules", "- The one reason called thin is at 14:12-16. After the entry was corrected with two sentences of that reader's own, the same reader called it real when asked once more. That settles the check, but it is no independent grade, and the reader says so too (`review/r1/record_K4_out/later_answer_K4.json`).\n- Three findings of the last reader call something false that is true. The fault was in the packet: a script gave one field the label of another. The marks stay as given.\n- Those first two readers used different rules")
r("- Many files hold the local Windows account name in folder paths.", "- Four more questions about wording and four about how the readers divided stand in `fable_end_review/open_questions.v1.md`, points G to N.\n- Many files hold the local Windows account name in folder paths.\n\n## Source and licence of the grammatical parsing\n\nThe grammatical parsing quoted for words of the SBL edition comes from MorphGNT: SBLGNT Edition, version 6.12 (J. K. Tauber, ed., 2017; https://github.com/morphgnt/sblgnt), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). The codes are quoted unchanged.")
r("greek_disagreements.v3.json", "greek_disagreements.v4.json") if Path("Mark/decision_trail/greek_disagreements.v4.json").exists() else None
if sys.argv[2] != "-": r("@@BLIND@@", T(sys.argv[2], ""))
Path(sys.argv[4]).write_text(s, encoding="utf-8", newline="\n"); print([x for x in re.findall(r"@@\w+@@", s)], len(s)); print(s[i:s.index("\n", i)])
