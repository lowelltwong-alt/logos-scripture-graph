"""Land one of Acts' word-layer checks in one program (E-112, OW-51): the launch row and message give the lane's facts; the
verdict and defects are read from its review file; the brief's pins are checked again; the orchestrator's own comparison is
made here; the lane's files, brief and message are filed under Acts/phase0_landed/<LANE>/ with a manifest; only then is the
landing row appended. The lane's own words are labelled as its report.
usage: land_lx_acts.py LANE REPORT_FILE CALLS TOKENS MS [--dry]"""
import difflib, hashlib, json, subprocess, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
S = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0")
A, TRIAL = SP / "Acts", S / "lex" / "st2" / "build1"
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
L, report, calls, toks, ms = sys.argv[1:6]
dry = "--dry" in sys.argv
RVF = {"LX1": "lexical_copy_review_lx1.json", "LX2": "lexical_copy_review_lx2.json", "LX3": "lexical_codes_review_lx3.json"}[L]
REC = A / "acts_phase0_attempt_receipts.jsonl"
rows = [json.loads(x) for x in REC.read_text(encoding="utf-8").splitlines() if x.strip()]
lr = [r for r in rows if r.get("record_kind") == "launch" and "_%s_" % L.lower() in str(r.get("attempt_id"))]
if len(lr) != 1: raise SystemExit("REFUSED: %d launch rows for %s" % (len(lr), L))
lr = lr[0]; msg = Path(lr["launch_message"]); out = S / ("lane_" + L); brief = A / "phase0_lanes" / ("BRIEF_%s.md" % L)
run = lambda *a: subprocess.run([sys.executable, "-B", *map(str, a)], cwd=str(SP), capture_output=True, text=True, encoding="utf-8")  # noqa: E731
pins = json.loads(run("campaign/_brief_pin_check.py", "--brief", brief).stdout)["verdict"]
if pins != "MATCH": raise SystemExit("REFUSED: the brief's pins read %s" % pins)
rv = json.loads((out / RVF).read_text(encoding="utf-8"))
check = {"brief_pins_after_the_lane": pins}
if L == "LX1":
    a = (SP / "Rev/lexical/lexical_layer.py").read_text(encoding="utf-8").split("\n")
    b = (A / "lexical_port/lexical_layer.py").read_text(encoding="utf-8").split("\n")
    ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != "equal"]
    check["my_diff"] = {"hunks": len(ops), "source_lines_removed": sum(o[2] - o[1] for o in ops), "lines_added": sum(o[4] - o[3] for o in ops)}
if L == "LX2":
    man = {}
    for d in ("strict/build1", "strict/build2", "declared/build1", "declared/build2"):
        for n in ("acts_words.v1.jsonl", "acts_lemmas.v1.jsonl", "MANIFEST.v1.json"):
            p = S / "work_LX2" / d / n
            man[d + "/" + n] = sha(p.read_bytes()) if p.is_file() else "ABSENT"
    trial = {n: sha((TRIAL / n).read_bytes()) for n in ("acts_words.v1.jsonl", "acts_lemmas.v1.jsonl")}
    check["products_equal_my_trial_build"] = {k: v == trial[k.split("/")[-1]] for k, v in man.items() if not k.endswith("MANIFEST.v1.json")}
    check["manifests"] = sorted({v for k, v in man.items() if k.endswith("MANIFEST.v1.json")})
if L == "LX3":
    W = [json.loads(x) for x in (TRIAL / "acts_words.v1.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    un = [w for w in W if w["parse_decoded"]["tier"] == "UNRESOLVED"]
    check["undecoded_in_my_trial_build"] = sorted("%s %s %s" % (w["witness"], w["ref"], (w.get("parse_code") or {}).get("value"))
                                                  for w in un if (w.get("parse_code") or {}).get("value"))
    check["words_with_no_code"] = sorted({(w["ref"]) for w in un if not (w.get("parse_code") or {}).get("value")}), sum(1 for w in un if not (w.get("parse_code") or {}).get("value"))
print(json.dumps({"verdict": rv["verdict"], "defects": len(rv["defects"]), "check": check}, ensure_ascii=False, indent=1))
files = [p for p in sorted(out.rglob("*")) if p.is_file() and "__pycache__" not in p.parts]
stage = S / "lx" / "stage" / L
stage.mkdir(parents=True, exist_ok=True)
ents = []
for p, n, role in [(p, "_".join(p.relative_to(out).parts), "lane output") for p in files] + [(brief, brief.name, "brief"), (msg, msg.name, "launch message")]:
    b = p.read_bytes(); c = b.replace(b"\r\n", b"\n").removeprefix(b"\xef\xbb\xbf")
    if len(b) > 2_000_000 or b"\r" in c: raise SystemExit("REFUSED: %s is too large or holds a bare CR" % p.name)
    (stage / n).write_bytes(c)
    ents.append({"file": n, "sha256": sha(c), "role": role, "as_written_sha256": sha(b), "bytes_changed": b != c})
mf = "".join(json.dumps(e) + "\n" for e in ents).encode()
(stage / "MANIFEST.v1.jsonl").write_bytes(mf)
if dry: raise SystemExit("DRY: %d files staged, nothing written" % len(ents))
dst = A / "phase0_landed" / L
dst.mkdir(parents=True, exist_ok=True)
args = []
for n in [e["file"] for e in ents] + ["MANIFEST.v1.jsonl"]:
    args += ["--pair", "%s=phase0_landed/%s/%s=%s" % (stage / n, L, n, sha((stage / n).read_bytes()))]
r = run("Acts/p0_scripts/guarded_install_acts.py", *args)
if r.returncode: raise SystemExit("REFUSED by the installer: " + (r.stdout + r.stderr)[-400:])
row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Acts", "attempt_id": lr["attempt_id"],
       "amends_execution_id": lr["execution_id"], "lane": lr["lane"], "agent_id": lr["agent_id"], "model_ordered": "claude-opus-5-5",
       "model_actual": "UNAVAILABLE at landing - the notification's usage block names no model; never inferred", "model_actual_tier": "UNAVAILABLE",
       "grader_role": "grader_fallback (OW-25)",
       "outcome": "COMPLETED. Read by the landing tool from %s: verdict %s, %d defects. LANE REPORT (REPORTED; the landing tool re-ran only "
                  "what orchestrator_check lists): %s" % (RVF, rv["verdict"], len(rv["defects"]), Path(report).read_text(encoding="utf-8").strip()),
       "orchestrator_check": check, "tool_calls_used": int(calls), "subagent_tokens": int(toks), "duration_ms": int(ms), "out_dir": str(out),
       "outputs": {e["file"]: e["as_written_sha256"] for e in ents if e["role"] == "lane output"},
       "filed_in": "Acts/phase0_landed/%s" % L, "filed_manifest_sha256": sha(mf)}
rf = S / "lx" / ("landing_%s.json" % L)
rf.write_bytes(json.dumps(row, ensure_ascii=False).encode("utf-8"))
r = run("Acts/phase0_lanes/append_landing_row.py", "--row-file", rf, "--expect-before", sha(REC.read_bytes()))
print(r.stdout.strip()[-300:], r.stderr.strip()[-300:]); raise SystemExit(r.returncode)
