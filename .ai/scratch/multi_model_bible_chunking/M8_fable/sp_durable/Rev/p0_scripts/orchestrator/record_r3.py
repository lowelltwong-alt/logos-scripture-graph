import hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pre_guard import require_clear
sp = Path(sys.argv[1]); sha = lambda p: hashlib.sha256((sp / p).read_bytes()).hexdigest()
R = json.loads((sp / "Rev/phase0_landed/R3B/ruling_r3b.json").read_text(encoding="utf-8")); P = R["procedure_for_the_orchestrator"]
ref = lambda lane, p: {"lane": lane, "path": p, "sha256": sha(p)}
rec = {"schema": "rev_review_install_record.v1", "book": "Rev", "written_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") + " (clock)",
 "what": "R3's fourteen review files installed by the Fable boss R3B's ruling INSTALL_WITH_BYTE_FIXES (no fix-up round used; OW-40)",
 "ruling": {"path": "Rev/phase0_landed/R3B/ruling_r3b.json", "sha256": sha("Rev/phase0_landed/R3B/ruling_r3b.json")},
 "checks": [ref("R3A1 (Fable, on R3)", "Rev/phase0_landed/R3A1/check_r3a1.json"), ref("R3A2 (Opus, on R3)", "Rev/phase0_landed/R3A2/check_r3a2.json")],
 "changes": {"C1": "lane L2O, the Opus half of the original-language lens, beside L2 (Fable), same template and pins", "C2": "step 8 and layer_recheck; end_review; PB's layer_rulings",
  "C3": "the layer's 17 use rules plus the parse rule and the claim rule, in L2 and PB", "C4": "the hard-stop paragraph in all six templates", "C5": "the lifted usage figure removed; ow44_hold reads as a warning duty", "C6": "harness arms A28-A33"},
 "byte_fixes": R["byte_fixes"]["replacements_in_order"], "installed": [{"path": "Rev/review/" + f, "sha256": sha("Rev/review/" + f)} for f in P["expected_installed_digests"]],
 "baseline_folder": "Rev/review/baseline_r3 (the fourteen pre-install files; every later harness run names it with --baseline)",
 "shared_files": {p: sha(p) for p in ("Rev/phase0_lanes/build_launch.py", "campaign/_launch_message_check.py")},
 "harness_result_from": "Rev/phase0_landed/R3B/h/review/harness_result.json (the boss's run on the fixed bytes; shared files unchanged since, so no orchestrator run was required)",
 "owner_answers_entry": "ERROR_PATTERN_LEDGER.v1.md, OWNER DIRECTIVE OW-47 ADDENDUM (2026-12-10), appended 2026-12-14",
 "guard_only_in_place": "exit 3, naming sp_durable", "installer": "scratch install_r3.py, 120 checks, rc 0",
 "dry_run_proof": "L2 (fable) and L2O (opus) render on W1 with 26 pins each, none missing; PB refused (lens_L2 not landed). The L2O-only refusal is re-checked at the first PB."}
assert all(x["sha256"] == P["expected_installed_digests"][Path(x["path"]).name] for x in rec["installed"])
rel = "Rev/review/INSTALL_RECORD_R3.v1.json"; require_clear(rel)
with open(sp / rel, "x", encoding="utf-8", newline="\n") as h: h.write(json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
print(rel, sha(rel)[:16])
