"""Read (never run) Romans' run_validator_suite.py: discover its members with check_brief_vs_suite's own discovery
regexes, map each to its tool file where a run("x.py") registration names one, and write a NON-RUNNABLE synthetic
stand-in into the mirror's Acts/tools for check_brief_vs_suite's selftest. Output: work/suite_members.json."""
import json, re
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T2"
SRC = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools\run_validator_suite.py"
s = open(SRC, encoding="utf-8").read()
members = sorted(set(re.findall(r'"(\w+)":\s*run(?:_each)?\(', s))
                 | set(re.findall(r'"(\w+)":\s*(?:res|status|out)', s))
                 | set(re.findall(r'per_check\[["\'](\w+)["\']\]', s))
                 | set(re.findall(r'\bPER_CHECK_ORDER\s*=\s*\[([^\]]*)\]', s)
                       and re.findall(r'"(\w+)"', re.findall(r'\bPER_CHECK_ORDER\s*=\s*\[([^\]]*)\]', s)[0]) or []))
files = {}
for m in re.finditer(r'"(\w+)":\s*run(?:_each)?\(\s*["\']([\w.]+\.py)["\']', s):
    files[m.group(1)] = m.group(2)
for m in re.finditer(r'["\']([\w.]+\.py)["\']', s):
    files.setdefault("_file_" + m.group(1), m.group(1))
lines = ["# SYNTHETIC STAND-IN written by lane T2 (acts_p0_toolport_t2_a1) for check_brief_vs_suite's selftest only.",
         "# NOT the Acts suite and never executed: it carries only the member registration lines discovered in",
         "# Rom/tools/run_validator_suite.py, so the control can discover a member list. A later lane ports the suite.",
         "MEMBERS = {"]
lines += ['    "%s": run("%s"),' % (m, files.get(m, m + ".py")) for m in members]
lines += ["}", ""]
open(OUT + r"\mirror\M8\sp_durable\Acts\tools\run_validator_suite.py", "w", encoding="utf-8", newline="\n").write("\n".join(lines))
json.dump({"members": members, "member_files": {m: files.get(m) for m in members},
           "py_files_named": sorted(v for k, v in files.items() if k.startswith("_file_"))},
          open(OUT + r"\work\suite_members.json", "w", encoding="utf-8", newline="\n"), indent=1)
print(json.dumps({"members": {m: files.get(m) for m in members},
                  "py_files_named": sorted(v for k, v in files.items() if k.startswith("_file_"))}))
