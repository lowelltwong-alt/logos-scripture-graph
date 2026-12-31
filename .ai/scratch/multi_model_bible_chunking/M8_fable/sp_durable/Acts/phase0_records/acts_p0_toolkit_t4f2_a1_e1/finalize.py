"""T4F2 last step: write the fix/findings blocks into report.json and write final_message.md (LF only)."""
import hashlib, json, os

OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4F2"
RP = os.path.join(OUT, "report.json")
rep = json.load(open(RP, encoding="utf-8"))
new_sha = hashlib.sha256(open(os.path.join(OUT, "_toolkit_selfcheck.py"), "rb").read()).hexdigest()
rep["status"] = "ready_for_final_check"
rep["fix"] = {
    "file": "OUT/_toolkit_selfcheck.py (from SP/Acts/tools/_toolkit_selfcheck.py, expected-before "
            "27939c4974c09dfc9fdb9a909a3cf5e4a3f414ccd1f16bf24dec27c38158b686)",
    "sha256_after": new_sha,
    "changes": [
        "docstring item 5: states the two asserted spans; no digits added to any string constant",
        "new constants CENSUS_TOOLS and WRITE_RX (byte-identical copies of the generator's TOOL_FILES and WRITE_RX), "
        "CENSUS_SENTENCE (the generator's census template text, newlines included) and APOS_CLAUSE (formatted from "
        "0x2019/0x27, so the selfcheck's own constants carry no code-point digits)",
        "new _gen_constant: reads TOOL_FILES and WRITE_RX from gen_toolkit_acts.py by ast (never imports or runs it)",
        "new _census_mask: re-derives the census line by line from the tool sources beside the selfcheck; ok only if "
        "the generator's two constants equal the selfcheck's AND the full census sentence occurs exactly once; masks "
        "line numbers only of clauses equal to their re-derivation, only inside the re-derived frame (head/tail with "
        "the 24/10/14 counts), each clause at most once",
        "new _apos_mask: re-counts U+2019 and U+0027 in Acts_web_clean.txt bytes; ok only if U+0027 is 0 and the "
        "clause occurs exactly once; then masks that one count",
        "section 6: two new checks (census assertion, apostrophe assertion) before TOOLKIT_PINS; the E-65 floor pin "
        "now scans floor_text instead of text; every other number in TOOLKIT.md is scanned unchanged",
    ],
    "not_changed": "generator (0 of 2 generator runs used), TOOLKIT.md (SP bytes stand; no regeneration needed), "
                   "E65_EXEMPT (no TOOLKIT.md entry), Acts-own number set, PREDECESSOR lists, floor blind spots",
    "checks_full": "158 -> 160 (two added); artifacts-only stays 124",
}
rep["findings"] = [
    {"id": "F1", "tier": "MEASURED", "kind": "design choice the orchestrator should see",
     "text": "Masking granularity is per census clause inside the re-derived frame, not whole-sentence-only. With "
             "whole-sentence-only masking, B1 (126->127) would also fail the floor through 174 and 193, which stand "
             "in still-correct clauses, breaking 'each failing only on its target check'. When the census assertion "
             "passes the two designs mask exactly the same numbers; when it fails the verdict is RED anyway, and an "
             "edited clause keeps its numbers under the floor (B1 measured: only the census check failed)."},
    {"id": "F2", "tier": "MEASURED", "kind": "result",
     "text": "Mirror full run GREEN 160/160, declared_unread [], e65_exempt_unverified [], 38 E-65 sources read; "
             "artifacts-only GREEN 124/124. B1..B4 each RED on exactly its target check."},
    {"id": "F3", "tier": "INFERRED", "kind": "note",
     "text": "No other TOOLKIT.md number tripped the floor on the full mirror run (GREEN), so no further span was needed."},
]
rep["for_fable_end_review"] = [
    "The TOOLKIT.md floor reads code-point notation as numbers (U+2019 gives 2019): harmless now (the full run is "
    "GREEN with it unmasked), but the predecessor side strips CODEPOINT and the TOOLKIT.md side does not. Not changed "
    "(the brief keeps every other number under the floor).",
    "The TOOLKIT.md floor check has a fixed name and does not print which numbers hit; the SP RED needed a manual read "
    "to find 199/126/174/193. Not changed (out of scope).",
]
rep["e19_selfreport"] = (
    "Ran no listing, no glob, no recursive search and no existence check. Every file opened by its exact path. Grep "
    "was used only on single exact file paths with no glob/type filter. setup_mirror.py used os.makedirs(exist_ok=True) "
    "to create OUT folders. Two range-print outputs over 10 KB were persisted by the harness outside OUT and read back "
    "by exact path; each range was at most 120 lines, though up to about 136 lines of one file were printed in one call. "
    "No inline Python; every script is a file in OUT.")
rep["selfcheck_run_budget"] = "full 1/3, artifacts-only 1/3, broken copies 4 (each once), generator 0/2"
with open(RP, "w", encoding="utf-8", newline="\n") as f:
    json.dump(rep, f, ensure_ascii=False, indent=1)
    f.write("\n")
fm = """# Acts P0 lane T4F2 (acts_p0_toolkit_t4f2_a1#e1, claude-opus-5-5, grader_fallback (OW-25)): READY FOR INSTALL REVIEW
- All 88 pinned digests matched disk; authority OW-48 read (ledger 4165-4224).
- Fix (selfcheck only): OUT/_toolkit_selfcheck.py, sha256 %s (expected-before 27939c49...b686).
- Census: re-derived with the generator's WRITE_RX over its 24 tool files (both asserted equal to the generator's by ast);
  the census sentence must occur once; only clause line numbers equal to the re-derivation, inside the re-derived frame, leave the floor.
- Apostrophe: U+2019 re-counted from Acts_web_clean.txt (U+0027 must be 0); only then does that one count leave the floor.
- No E65_EXEMPT entry, no bare/global exemption, Acts-own set unchanged; generator and TOOLKIT.md unchanged (0 generator runs).
- Mirror full: GREEN 160/160, declared_unread [], e65_exempt_unverified []. --artifacts-only: GREEN 124/124.
- B1 (126->127) RED census only; B2 (199->198) RED apostrophe only; B3 and B4 (433) RED floor only.
- F1: per-clause masking (not whole-sentence-only) so B1 fails only its target; identical masking when the census passes.
- For Fable: floor reads U+XXXX digits as numbers on the TOOLKIT.md side; floor check does not name its hits.
- E-19: no listing, no glob, no existence check. No git, no receipt, no registry, no write in SP.
- Report: OUT/report.json.
""" % new_sha
with open(os.path.join(OUT, "final_message.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write(fm)
print("final lines", fm.count("\n"), "new_sha", new_sha)
