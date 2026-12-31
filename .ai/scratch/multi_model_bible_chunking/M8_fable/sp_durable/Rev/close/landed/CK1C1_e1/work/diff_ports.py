import difflib, json, os, re, hashlib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C1"
CK = os.path.join(SP, "Rev", "close", "landed", "CK1_e1")
INST = os.path.join(CK, "install")
PAIRS = [
 ("Rev/close/close_lanes.v1.json", os.path.join(SP, "Rom/close/close_lanes.v1.json")),
 ("Rev/close/lane_params.v1.json", os.path.join(SP, "Rom/close/lane_params.v1.json")),
 ("Rev/close/close_spec.v1.json", os.path.join(SP, "Rev/close/close_spec.v1.json")),
 ("Rev/review/BRIEF_CLOSE.template.md", os.path.join(SP, "Rom/review/BRIEF_CLOSE.template.md")),
 ("Rev/review/build_close_launch_rev.py", os.path.join(SP, "Rom/review/build_close_launch.py")),
 ("Rev/review/append_close_row_rev.py", os.path.join(SP, "Rom/review/append_close_row.py")),
 ("Rev/review/task_MERGED_rev_addendum.md", os.path.join(SP, "Rom/review/task_MERGED_rom_addendum.md")),
 ("Rev/close/gen_support_sample_rev.py", os.path.join(SP, "Rom/close/gen_support_sample_rom.py")),
 ("Rev/close/gen_close_evidence_rev.py", os.path.join(SP, "Rom/close/gen_close_evidence_rom.py")),
 ("Rev/close/gen_merged_params_rev.py", os.path.join(SP, "Rom/close/gen_merged_params_rom.py")),
]
def rd(p):
    return open(p, encoding="utf-8").read().splitlines(keepends=True)
summary = []
for rel, src in PAIRS:
    a = rd(src); b = rd(os.path.join(INST, rel.replace("/", os.sep)))
    d = list(difflib.unified_diff(a, b, fromfile=src, tofile="install/" + rel, n=2))
    name = rel.replace("/", "__") + ".diff"
    open(os.path.join(OUT, "work", name), "w", encoding="utf-8", newline="\n").writelines(
        [l if l.endswith("\n") else l + "\n" for l in d])
    add = sum(1 for l in d if l.startswith("+") and not l.startswith("+++"))
    rem = sum(1 for l in d if l.startswith("-") and not l.startswith("---"))
    summary.append((rel, len(a), len(b), add, rem, len(d)))
# shared tool patch
a = rd(os.path.join(SP, "campaign/close_kit/make_merged_lanes.py"))
b = rd(os.path.join(CK, "shared_tool_patches/campaign/close_kit/make_merged_lanes.py"))
d = list(difflib.unified_diff(a, b, "installed", "patched", n=1))
print("== make_merged_lanes patch diff ==")
print("".join(d))
print("== summary rel, src_lines, rev_lines, +, -, difflines ==")
for s in summary:
    print(s)
# E-65 scan and model scan
BOOKS = r"\b(Romans|Rom|rom|Daniel|Dan|John|1Cor|1 Corinthians|Corinthians|Ezekiel|Ezek|Hebrews|Heb|Matthew|Matt|Lam|Lamentations|Job|Isaiah|Jeremiah|Mark|Luke|Acts)\b"
MODEL = r"(opus|Opus|fable|Fable|OW-25|grader_fallback|sonnet)"
print("== E-65 scan (other book names) ==")
for rel, _ in PAIRS:
    for i, l in enumerate(rd(os.path.join(INST, rel.replace("/", os.sep))), 1):
        if re.search(BOOKS, l):
            print(rel.split("/")[-1], i, l.strip()[:230])
print("== model scan in .py/.md (not json) ==")
for rel, _ in PAIRS:
    if rel.endswith(".json"):
        continue
    for i, l in enumerate(rd(os.path.join(INST, rel.replace("/", os.sep))), 1):
        if re.search(MODEL, l):
            print(rel.split("/")[-1], i, l.strip()[:200])
# authority quotes
rep = json.load(open(os.path.join(CK, "report.json"), encoding="utf-8"))
led = rd(os.path.join(SP, "..", "ERROR_PATTERN_LEDGER.v1.md"))
alltxt = {rel: open(os.path.join(INST, rel.replace("/", os.sep)), encoding="utf-8").read() for rel, _ in PAIRS}
print("== authority quotes ==")
aq = []
for q in rep["authority_quotes"]:
    line = led[q["source_line"] - 1].rstrip("\n")
    m = q["quote"] in line
    where = [rel for rel, t in alltxt.items() if q["quote"] in t or json.dumps(q["quote"])[1:-1] in t]
    aq.append({"file": q["file"], "quote": q["quote"], "source_path": q["source_path"], "source_line": q["source_line"], "matches": m, "found_verbatim_in_install_files": where})
    print(q["source_line"], m, where, "| LEDGER:", line[:200])
json.dump(aq, open(os.path.join(OUT, "work", "authority_quotes_checked.json"), "w", encoding="utf-8"), indent=1)
# OW-44 heading bounds
for i in range(4131, min(len(led), 4200)):
    if led[i].startswith("## "):
        print("heading", i + 1, led[i].strip()[:120])
