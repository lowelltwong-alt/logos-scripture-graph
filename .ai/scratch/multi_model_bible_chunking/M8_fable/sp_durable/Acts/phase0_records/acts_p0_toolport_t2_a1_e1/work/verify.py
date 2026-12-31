"""Lane T2 verification run N: copy the stage into the mirror's Acts/tools, write the synthetic ngram7 inventory,
run every staged tool's self-test flags, then the synthetic rows. Every write stays in OUT (TEMP/TMP/TMPDIR -> OUT).
Usage: verify.py N"""
import ast, hashlib, json, os, re, shutil, subprocess, sys

OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T2"
MIR = OUT + r"\mirror\M8\sp_durable"
TOOLS_DIR = MIR + r"\Acts\tools"
ROM_INV = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\rom_device_inventory.json"
N = int(sys.argv[1])
RUN = OUT + r"\work\run%d" % N
TMP = RUN + r"\tmp"
os.makedirs(TMP, exist_ok=True)
ENV = dict(os.environ, PYTHONUTF8="1", TEMP=TMP, TMP=TMP, TMPDIR=TMP)
from edits import TOOLS  # noqa: E402

res = {"run": N, "copied": {}, "selftests": {}, "synthetic": {}}
for t in TOOLS:
    shutil.copyfile(OUT + "\\stage\\" + t, TOOLS_DIR + "\\" + t)
    res["copied"][t] = hashlib.sha256(open(TOOLS_DIR + "\\" + t, "rb").read()).hexdigest()[:16]

# synthetic inventory: the Romans inventory's top-level key set, synthetic values
rom = json.load(open(ROM_INV, encoding="utf-8"))
inv = {k: ("SYNTHETIC (lane T2 test stand-in)" if isinstance(v, str) else type(v)()) for k, v in rom.items()}
inv["book"] = "Acts"
inv["formulae"] = {"synthetic_speech_formula": {"note": "synthetic"}, "andres_adelphoi": {"note": "synthetic"},
                   "bare": {"note": "no underscore: not stripped"}}
with open(MIR + r"\Acts\acts_device_inventory.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(inv, f, indent=1, ensure_ascii=False)
    f.write("\n")
res["synthetic_inventory"] = {"path": MIR + r"\Acts\acts_device_inventory.json", "keys": sorted(inv),
                              "formulae_keys": sorted(inv["formulae"])}


def run(args, cwd=TMP):
    p = subprocess.run([sys.executable, "-B"] + args, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=ENV, cwd=cwd)
    return p.returncode, p.stdout, p.stderr


# ---- self-tests: every --*selftest* flag literal the file defines (never the audit tool)
for t in TOOLS:
    if t == "_audit_book_token_transform.py":
        continue
    src = open(TOOLS_DIR + "\\" + t, encoding="utf-8").read()
    flags = sorted(set(re.findall(r"""["'](--[\w-]*self[\w-]*)["']""", src)))
    for fl in flags:
        rc, so, se = run([TOOLS_DIR + "\\" + t, fl])
        fails = [l.strip()[:150] for l in so.splitlines() if re.search(r"\bFAIL\b", l)]
        res["selftests"].setdefault(t, {})[fl] = {"rc": rc, "fail_lines": fails[:8],
                                                  "tail": (so.strip().splitlines() or [""])[-1][:200],
                                                  "stderr": se.strip()[-300:]}
    if not flags:
        res["selftests"][t] = "no selftest flag defined"

# ---- synthetic rows
sys.path.insert(0, TOOLS_DIR)
import acts_lib  # noqa: E402
W = acts_lib.load_witnesses()


def words(face, c, v, a, b):
    return " ".join(W[face][(c, v)].split(" ")[a:b])


def rowsfile(name, rows):
    p = RUN + "\\" + name
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return p


# refs_mirror: analyze_row directly (the function the CLI and its selftest use)
import check_refs_mirror as crm  # noqa: E402
RM = [  # (id, span, refs, prose, expected citations_read, expected items)
    ("RM-pass", "Acts.1.1-Acts.1.5", ["web:Acts.1.1"], "the onset at web:Acts.1.1", 1, 0),
    ("RM-fail-unmirrored", "Acts.1.1-Acts.1.5", [], "the turn at web:Acts.1.4", 1, 1),
    ("RM-8.37-bare", "Acts.8.36-Acts.8.40", [], "compare Acts.8.37", 0, 0),
    ("RM-8.37-rp", "Acts.8.36-Acts.8.40", [], "compare rp:Acts.8.37", 0, 0),
    ("RM-8.37-sbl", "Acts.8.36-Acts.8.40", [], "compare sbl:Acts.8.37", 0, 0),
    ("RM-15.34-web", "Acts.15.33-Acts.15.35", [], "compare web:Acts.15.34", 0, 0),
    ("RM-web-24.7", "Acts.24.5-Acts.24.9", [], "compare web:Acts.24.7", 0, 0),
    ("RM-rp-24.7", "Acts.24.5-Acts.24.9", [], "compare rp:Acts.24.7", 0, 0),
    ("RM-bare-24.7", "Acts.24.5-Acts.24.9", [], "compare Acts.24.7", 0, 0),
    ("RM-refs-rp-24.7", "Acts.24.5-Acts.24.9", ["rp:Acts.24.7"], "the argued verse web:Acts.24.8", 1, 1),
    ("RM-sbl-28.29", "Acts.28.25-Acts.28.31", [], "compare sbl:Acts.28.29", 0, 0),
    ("RM-bare-28.29", "Acts.28.25-Acts.28.31", ["web:Acts.28.29"], "compare Acts.28.29", 1, 0),
    ("RM-rp-28.29", "Acts.28.25-Acts.28.31", [], "compare rp:Acts.28.29", 1, 1),
    ("RM-sbl-19.41", "Acts.19.35-Acts.19.41", [], "compare sbl:Acts.19.41", 0, 0),
    ("RM-sbl-19.40", "Acts.19.35-Acts.19.41", [], "compare sbl:Acts.19.40", 1, 1),
    ("RM-xActs", "Acts.1.1-Acts.1.5", [], "compare xActs.1.1 and .Acts.1.2", 0, 0),
    ("RM-prose-book", "Acts.1.1-Acts.1.5", [], "the Acts of the Apostles opens here", 0, 0),
    ("RM-prose-colon", "Acts.1.1-Acts.1.5", ["web:Acts.1.1"], "as Acts 1:1 says", 1, 0),
]
out = []
for rid, span, refs, prose, ec, ei in RM:
    a = crm.analyze_row({"decision_id": rid, "span": span, "boundary_evidence_refs": refs, "rationale": prose}, "synthetic")
    out.append({"row": rid, "prose": prose, "refs": refs, "citations_read": a["citations_read"], "items": len(a["items"]),
                "expected": [ec, ei], "met": [a["citations_read"], len(a["items"])] == [ec, ei]})
rc, so, se = run([TOOLS_DIR + "\\check_refs_mirror.py", rowsfile("rm_rows.jsonl", [
    {"decision_id": r[0], "span": r[1], "boundary_evidence_refs": r[2], "rationale": r[3]} for r in RM])])
res["synthetic"]["check_refs_mirror.py"] = {"rows": out, "cli_rc": rc, "cli_tail": so.strip()[-200:], "cli_err": se.strip()[-300:]}

# role_tokens: check_rows directly
import check_role_tokens as crt  # noqa: E402
crt.CH = None
RT = [  # (entry, expected flagged?, note)
    ("rp:Acts.9.10 [WARRANT-onset:near] the onset seam verse", False, "pass row"),
    ("rp:Acts.9.10 [WARRANT-onset:far] mislabelled", True, "fail: face mismatch"),
    ("web:Acts.8.37 [WARRANT-absence] x", True, "web 8:37"),
    ("rp:Acts.8.37 [WARRANT-absence] x", True, "rp 8:37"),
    ("sbl:Acts.8.37 [WARRANT-absence] x", True, "sbl 8:37"),
    ("web:Acts.24.7 [WARRANT-absence] x", True, "web 24:7"),
    ("rp:Acts.24.7 [WARRANT-absence] x", False, "rp 24:7: counted as a zone entry"),
    ("Acts.24.7 [WARRANT-absence] x", False, "unprefixed: no tokened entry (ENTRY needs a face prefix); not read"),
    ("sbl:Acts.28.29 [WARRANT-absence] x", True, "sbl 28:29"),
    ("rp:Acts.28.29 [WARRANT-absence] x", False, "rp 28:29"),
    ("sbl:Acts.19.41 [WARRANT-absence] x", True, "sbl 19:41"),
    ("sbl:Acts.19.40 [WARRANT-absence] x", False, "sbl 19:40"),
    ("web:xActs.1.1 [WARRANT-absence] x", False, "xActs: no tokened entry; not read"),
]
out = []
for e, want, note in RT:
    fl, cn = crt.check_rows([{"decision_id": "RT", "span": "Acts.9.10-Acts.9.20", "boundary_evidence_refs": [e]}], "pre")
    out.append({"entry": e, "flagged": bool(fl), "zone": cn["zone_entries_not_derived"], "tokened": cn["tokened_entries"],
                "expected_flag": want, "note": note, "met": bool(fl) == want})
res["synthetic"]["check_role_tokens.py"] = out

# web_quotes: CLI per row
q91 = words("web", 9, 19, 6, 9)
q836 = words("web", 8, 36, 0, 5)
q2831 = words("web", 28, 31, 0, 4)
q246 = words("web", 24, 6, 0, 5)
WQ = [  # (id, text, expected flagged)
    ("WQ-pass", "WEB reads \u201c%s\u201d (web:Acts.28.31) here" % q2831, False),
    ("WQ-fail", "WEB reads \u201ca gloss nobody printed\u201d (web:Acts.28.31) here", True),
    ("WQ-web-8.37", "WEB reads \u201c%s\u201d (web:Acts.8.37) here" % q836, True),
    ("WQ-web-8.38-neighbor", "WEB reads \u201c%s\u201d (web:Acts.8.38) here" % q836, False),
    ("WQ-web-24.7", "WEB reads \u201c%s\u201d (web:Acts.24.7) here" % q246, True),
    ("WQ-rp-24.7", "WEB reads \u201c%s\u201d (rp:Acts.24.7) here" % q246, True),
    ("WQ-bare-24.7", "WEB reads \u201c%s\u201d (Acts.24.7) here" % q246, True),
    ("WQ-xActs", "WEB reads \u201c%s\u201d (web:xActs.9.19) here" % q91, True),
    ("WQ-web-9.19", "WEB reads \u201c%s\u201d (web:Acts.9.19) here" % q91, False),
]
out = []
for rid, text, want in WQ:
    rc, so, se = run([TOOLS_DIR + "\\check_web_quotes.py", rowsfile("wq_%s.jsonl" % rid, [{"decision_id": rid, "device_notes": text}])])
    out.append({"row": rid, "text": text, "rc": rc, "expected_flag": want, "met": (rc != 0) == want,
                "tail": so.strip()[-160:].replace("\n", " "), "err": se.strip()[-200:]})
res["synthetic"]["check_web_quotes.py"] = out

# cap_sweep, tiling, placeholders, universals, register, punct, ngram7: CLI pass/fail files (rc 0 = pass)
base = {"writer_decision_id": "X", "decision_id": "X", "confidence": "low", "frontier_flag_considered": True,
        "unit_type": "u", "boundary_rationale": "", "device_notes": "", "strongest_rejected_alternative": ""}
CLI = [
    ("cap_sweep.py", "pass", [dict(base, span="Acts.8.1-Acts.8.40", boundary_rationale="whole-chapter cap: 39 verses")], [], False),
    ("cap_sweep.py", "fail-last-number-not-count", [dict(base, span="Acts.8.1-Acts.8.40", boundary_rationale="whole-chapter cap: 40 verses")], [], True),
    ("check_tiling.py", "pass", [dict(base, decision_id="A", span="Acts.8.36-Acts.8.40"), dict(base, decision_id="B", span="Acts.9.1-Acts.9.2")], ["--range", "Acts.8.36-Acts.9.2"], False),
    ("check_tiling.py", "fail-8.37-single", [dict(base, decision_id="A", span="Acts.8.36"), dict(base, decision_id="M", span="Acts.8.37"), dict(base, decision_id="B", span="Acts.8.38-Acts.9.2")], ["--range", "Acts.8.36-Acts.9.2"], True),
    ("check_placeholders.py", "pass", [dict(base, device_notes=words("rp", 24, 7, 0, 4))], [], False),
    ("check_placeholders.py", "fail", [dict(base, device_notes="the onset at %s")], [], True),
    ("check_universals.py", "pass", [dict(base, boundary_rationale="the speech opens at this verse")], [], False),
    ("check_universals.py", "fail", [dict(base, boundary_rationale="this is the only such opening in the book")], [], True),
    ("check_register.py", "pass", [dict(base, device_notes="the speech opens at this verse")], [], False),
    ("check_register.py", "fail", [dict(base, device_notes="the campaign convention is followed")], [], True),
    ("ngram7.py", "pass", [dict(base, decision_id="N%d" % i, boundary_rationale="row %d says its own distinct thing here" % i) for i in range(2)], [], False),
    ("ngram7.py", "fail", [dict(base, decision_id="N%d" % i, boundary_rationale="the unit opens where the narrator turns to a new scene entirely") for i in range(12)], [], True),
    ("_punct_boundary_sweep.py", "pass", [dict(base, boundary_rationale="the speech opens at this verse")], [], False),
    ("_punct_boundary_sweep.py", "fail", [dict(base, boundary_rationale="the unit begins at the pilcrow; the period closes the unit")], [], True),
]
out = []
for tool, label, rows, extra, want in CLI:
    rc, so, se = run([TOOLS_DIR + "\\" + tool, rowsfile("%s_%s.jsonl" % (tool[:-3], label), rows)] + extra)
    out.append({"tool": tool, "case": label, "rc": rc, "expected_fail": want, "met": (rc != 0) == want,
                "tail": so.strip()[-160:].replace("\n", " "), "err": se.strip()[-200:]})
res["synthetic"]["cli"] = out

# atomic isolation and sweep: behaviour checks
rc, so, se = run([TOOLS_DIR + "\\check_atomic_isolation.py", rowsfile("atomic_rows.jsonl", [
    dict(base, writer_decision_id="AT1", span="Acts.8.38-Acts.8.40", confidence="high")])])
res["synthetic"]["check_atomic_isolation.py"] = {"rc": rc, "tail": so.strip()[-200:].replace("\n", " "), "err": se.strip()[-200:]}
g = words("rp", 24, 7, 2, 3)
rc, so, se = run([TOOLS_DIR + "\\sweep.py", "--greek", g])
try:
    sj = json.loads(so)
    res["synthetic"]["sweep.py"] = {"query": "RP 24:7 word 3 (sliced)", "rc": rc, "counts": sj.get("counts"),
                                    "web_alias_24_7": sj.get("web_refs", {}).get("Acts.24.7", "absent")}
except Exception:
    res["synthetic"]["sweep.py"] = {"rc": rc, "tail": so[-200:], "err": se[-200:]}

with open(OUT + r"\work\verify.run%d.json" % N, "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1, ensure_ascii=False)
    f.write("\n")
summ = {"selftests": {t: ({fl: [v["rc"], len(v["fail_lines"])] for fl, v in d.items()} if isinstance(d, dict) else d)
                      for t, d in res["selftests"].items()},
        "unmet": [x["row"] for x in res["synthetic"]["check_refs_mirror.py"]["rows"] if not x["met"]]
        + [x["entry"] for x in res["synthetic"]["check_role_tokens.py"] if not x["met"]]
        + [x["row"] for x in res["synthetic"]["check_web_quotes.py"] if not x["met"]]
        + ["%s:%s" % (x["tool"], x["case"]) for x in res["synthetic"]["cli"] if not x["met"]],
        "atomic_rc": res["synthetic"]["check_atomic_isolation.py"]["rc"], "sweep": res["synthetic"]["sweep.py"]}
print(json.dumps(summ, ensure_ascii=False))
