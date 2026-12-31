import difflib, json, os, hashlib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C2"
CK = os.path.join(SP, r"Rev\close\landed\CK1_e1")
PAIRS = [
 (r"install\Rev\close\close_lanes.v1.json", r"Rom\close\close_lanes.v1.json"),
 (r"install\Rev\close\lane_params.v1.json", r"Rom\close\lane_params.v1.json"),
 (r"install\Rev\close\close_spec.v1.json", r"Rev\close\close_spec.v1.json"),
 (r"install\Rev\review\BRIEF_CLOSE.template.md", r"Rom\review\BRIEF_CLOSE.template.md"),
 (r"install\Rev\review\build_close_launch_rev.py", r"Rom\review\build_close_launch.py"),
 (r"install\Rev\review\append_close_row_rev.py", r"Rom\review\append_close_row.py"),
 (r"install\Rev\review\task_MERGED_rev_addendum.md", r"Rom\review\task_MERGED_rom_addendum.md"),
 (r"install\Rev\close\gen_support_sample_rev.py", r"Rom\close\gen_support_sample_rom.py"),
 (r"install\Rev\close\gen_close_evidence_rev.py", r"Rom\close\gen_close_evidence_rom.py"),
 (r"install\Rev\close\gen_merged_params_rev.py", r"Rom\close\gen_merged_params_rom.py"),
 (r"shared_tool_patches\campaign\close_kit\make_merged_lanes.py", r"campaign\close_kit\make_merged_lanes.py"),
]
d = os.path.join(OUT, "work", "diffs")
os.makedirs(d, exist_ok=True)
summary = []
for new, old in PAIRS:
    a = open(os.path.join(SP, old), "rb").read().decode("utf-8").splitlines(keepends=True)
    b = open(os.path.join(CK, new), "rb").read().decode("utf-8").splitlines(keepends=True)
    diff = list(difflib.unified_diff(a, b, fromfile=old, tofile=new, n=1))
    name = os.path.basename(new) + ".diff"
    open(os.path.join(d, name), "w", encoding="utf-8", newline="\n").write("".join(diff))
    plus = sum(1 for l in diff if l.startswith("+") and not l.startswith("+++"))
    minus = sum(1 for l in diff if l.startswith("-") and not l.startswith("---"))
    summary.append((name, len(a), len(b), plus, minus, len(diff)))
for s in summary:
    print("%-40s old=%4d new=%4d +%4d -%4d difflines=%5d" % s)
pr = json.load(open(os.path.join(CK, r"work\proof_results.json"), encoding="utf-8"))
print("proof keys", list(pr.keys()) if isinstance(pr, dict) else type(pr))
c = pr.get("copied") if isinstance(pr, dict) else None
if c is not None:
    print("copied", type(c).__name__, len(c))
    print("sample", json.dumps(c[:2] if isinstance(c, list) else list(c.items())[:2])[:600])
# other book names in Rev files
import re
pat = re.compile(r"\b(Rom|Romans|Dan|Daniel|John|1Cor|Corinthians|Heb|Hebrews|Matt|Matthew|Ezek|Lam|Job)\b")
for new, old in PAIRS[:10]:
    txt = open(os.path.join(CK, new), encoding="utf-8").read().splitlines()
    hits = [(i + 1, m.group(0)) for i, l in enumerate(txt) for m in pat.finditer(l)]
    print("BOOKNAMES", new, len(hits), hits[:40])
