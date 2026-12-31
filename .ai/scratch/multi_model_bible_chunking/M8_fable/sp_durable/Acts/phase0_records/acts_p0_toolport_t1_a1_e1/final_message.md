# Lane T1: Acts Phase 0 tool port (acts_p0_toolport_t1_a1#e1, claude-opus-5-5, grader_fallback (OW-25))
Result: Romans' citation_sweep.py and _test_tools_rom.py ported to Acts and staged by the mirror adapter with OUT\spec_t1.py (sha256 045aaed9f34e07d22358b20828547a2d86a09b663cc66278e39176fd77d58f62): residual_count 0, both compile. Not installed (no --install, no git).
Staged: OUT\stage\citation_sweep.py da5855650f4bf48a; OUT\stage\_test_tools_acts.py 6a98d77fc7efb25e.
Test (mirror copy, TMP=OUT\tmp): exit 0, 471 checks, 0 failed; 10 groups deferred to the marks lane.
Broken copy (OUT\broken, four named breakages): exit 1, 7 of 471 checks failed, each breakage caught (device pair 2, tier 2, cross name 1, 28:29 refusal 2).
Synthetic sweep on OUT\synthetic_rows.jsonl (path named): 4 problems, 1 zone WARN, status RED, as designed.
Zones: web {19:41, 24:6, 24:8, 28:29}, rp adds 24:7, sbl {19:40 host, 24:6, 24:8}; sbl: 24:7, 28:29, 19:41 RED as ref, range end/start, dual cite, qualifier and quote binding; WEB 19:41 = sbl:19:40 good.
Quotes: byte only; nfc listed (nfd); accent_stripped, skeleton, none RED; SBLGNT sign-free byte listed.
Devices: RESURRECTION_KERYGMA and VISION armed (inventory measured-clean); 8 families constants only.
CROSS: Acts witnesses added, predecessor placement forms dropped; silent on 3011 Acts texts and every Acts ref form; no single capital matches.
Static: acts_lib parity 0 missing; 1244 numbers scanned; 'neither' in emitted output: 2 (code-point escapes, not figures).
Logic changes 34 of 60 subs (UNDESCRIBED 0); keeps 32; adapter findings 3; Fable end-review items 7.
E-19: I ran no listing and no glob, and no existence check; every path was opened by its exact name. Folders in OUT were made with mkdir(exist_ok=True); nothing read that outcome.
Not checked: the workspace lifecycle files (no git or worktree work, writes only in OUT); the base spec only in part; why the broken copy's 'Codex Laudianus' CROSS case still matched (not traced).
Budget: 64 tool calls; stage runs 3 of 6; verification runs 4 of 5.
Full record: OUT\report.json (sha256 in its own output_sha256 map excludes itself).
