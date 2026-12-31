"""K1 assembler: builds OUT\\toolkit_review_k1.json from this lane's own measurement files and the findings below.
Usage: python -B k1_write.py STAGE TOOL_CALLS   (STAGE = after_s2 | after_s3 | after_s4 | final)"""
import hashlib, json, os, sys

OUT = os.path.dirname(os.path.abspath(__file__))
STAGE, CALLS = sys.argv[1], int(sys.argv[2])
NEXT = {"after_s2": "section_3_strategy", "after_s3": "section_4_numbers", "after_s4": "section_5_6_rules_provenance_and_final",
        "final": "none: review complete",
        "interrupted": "HARD STOP (brief: no inline Python, not even an empty one) after section 3. Resume, only on the orchestrator's word and under a new execution id, at section_4_numbers: fix k1_numbers.py's known first-pass issues (listed in pending_checks), re-run it, then sections 5-6 write-up and final."}[STAGE]


def load(n):
    p = os.path.join(OUT, n)
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return None


meas = load("k1_measured.json")
strat = load("k1_strategy.json")
nums = load("k1_numbers.json")
F = load("k1_findings.json") or {}
DEFECTS = F.get("defects", [])
review = {
    "schema": "acts_toolkit_review_k1.v1",
    "attempt_id": "acts_toolkit_review_k1_a1", "execution_id": "acts_toolkit_review_k1_a1#e1",
    "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25)",
    "authority": "OW-48 (ledger lines 4165-4224, read in range); authorization_ref lowell_chat_2026-12-09_m8_opus_orchestration_acts_mark_luke",
    "status": {"final": "complete", "interrupted": "interrupted"}.get(STAGE, "partial"),
    "accepted": False,
    "lane_incidents": F.get("lane_incidents", []),
    "pending_checks": F.get("pending_checks", []),
    "verdict_basis": F.get("verdict_basis"),
    "input_identities": {"brief": "0a712445a414d58861b47eaea7606c4df190079bf372bd5adf2a18640916e1e5",
                         "TOOLKIT.md": "725ff6ac99b8fa0db6d909b7464c84fc1aa9ae3ccd4f28845abdcda8f288b3e0",
                         "all_19_pins": "verified equal to the brief's table by k1_util.py digests (0 mismatches, 0 CRLF)"},
    "verdict": ("not_fit" if DEFECTS else "fit_to_accept") if STAGE in ("final", "interrupted") and (DEFECTS or STAGE == "final") else "pending",
    "book_facts": F.get("book_facts"),
    "data_files_and_encoding": F.get("data_files_and_encoding"),
    "strategy": F.get("strategy"),
    "numbers_audit": (nums or {}).get("numbers"),
    "numbers_audit_summary": (nums or {}).get("summary"),
    "rules": F.get("rules"),
    "provenance": F.get("provenance"),
    "measured_claims": {"k1_measure.py": [{k: c[k] for k in ("id", "line", "written", "measured", "ok", "note")} for c in (meas or {}).get("claims", [])],
                        "k1_strategy.py": [{k: c[k] for k in ("id", "line", "written", "measured", "ok", "note")} for c in (strat or {}).get("claims", [])]},
    "defects": DEFECTS,
    "what_i_could_not_verify": F.get("what_i_could_not_verify", []),
    "e19_selfreport": "This lane ran no directory listing, no glob, no recursive search and no existence probe; every file was opened by the exact path the brief names (or by this lane's own OUT file names). The Grep tool was used only on single named files, with no glob or type filter.",
    "tool_calls_used": CALLS, "limit": "about 50 (brief Budget)",
    "next_cursor": NEXT,
    "scripts": ["k1_util.py", "k1_probe.py", "k1_probe2.py", "k1_measure.py", "k1_strategy.py", "k1_numbers.py", "k1_write.py"],
}
p = os.path.join(OUT, "toolkit_review_k1.json")
with open(p, "w", encoding="utf-8", newline="\n") as f:
    json.dump(review, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(p, "rb") as f:
    h = hashlib.sha256(f.read()).hexdigest()
print("wrote", p, "sha256", h, "defects", len(DEFECTS), "stage", STAGE)
if STAGE in ("final", "interrupted"):
    by = {}
    for d in DEFECTS:
        by[d["section"]] = by.get(d["section"], 0) + 1
    lines = ["# Acts Phase 0 lane K1 (toolkit review, bytes) - " + ("final" if STAGE == "final" else "INTERRUPTED AT A HARD STOP"),
             "",
             "Attempt acts_toolkit_review_k1_a1, execution acts_toolkit_review_k1_a1#e1, claude-opus-5-5 (OW-25 grader_fallback).",
             "Verdict: **%s**." % review["verdict"],
             "DEFECT count by section: " + (", ".join("%s %d" % kv for kv in sorted(by.items())) or "none") + " (total %d)." % len(DEFECTS),
             "toolkit_review_k1.json sha256: %s" % h,
             "All 19 pinned digests matched the brief's table; brief and contract digests matched the launch message.",
             "Re-measured claims: %d in k1_measure.py, %d in k1_strategy.py; numbers audited: %s." % (len((meas or {}).get("claims", [])), len((strat or {}).get("claims", [])), (nums or {}).get("summary", {}).get("total", "n/a")),
             "E-19: this lane ran no listing and no glob (and no recursive search or existence probe)."]
    lines += F.get("final_message_extra", [])
    with open(os.path.join(OUT, "final_message.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines[:20]) + "\n")
    print("final_message.md lines", len(lines[:20]))
