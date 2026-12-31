# Lane R0A1, check of Revelation's review tooling by running it: final message
attempt_id: rev_review_tooling_check_r0a1_a1; execution_id: rev_review_tooling_check_r0a1_a1#e1; model: Fable (claude-fable-5-2 per the session; the dispatch is the record); role: blind CHECKER
verdict: fit, with 6 minor defects, each with an exact correction measured on a patched copy; 0 blocking
sources: 36 of 36 pinned inputs at their digests; brief 222ca2b6...1eb9 verified before reading
harness: as landed it HARD STOPs (D1: it pins build_launch.py at 4a2595cd, now 262e446f). With that one digest replaced: 14/14 arms, 113 runs, 24 refusing, as R0 recorded
my fixtures: 93 across the 14 arms; 69 as expected; 18 bad fixtures passed (D2: 1, D3: 13 book names, D4: 2 case variants, 2 to end review)
D2 builder: CRLF neighbour rows put a CR byte into a written W4 brief; pin check and message check still MATCH
D3 builder: E-65 refuses only its own short name list; Isaiah, Zechariah, Exodus, Psalms, Jeremiah, Lamentations, Job, Genesis and others pass
D4 builder: the blindness scan is case-sensitive; LENS_L2_W4.JSON passes, and Windows opens it
D5 applier: a null `new` on a string field gives a TypeError traceback, not a REFUSED record (fails closed)
D6 applier: two span corrections moved a seam (1:11/1:12 to 1:10/1:11) through the full accept step, validator GREEN; the PB brief reserves that for FIXUP. A design ruling for the BOSS
renders: 29 real renders on W1-W4 real rows (L1 L1F L2 PB FIXUP PB2 RC, plus L3): 0 placeholders, 0 other-book names outside verbatim blocks, E-19 present in every brief and message, all 29 messages MATCH on the mirror launch check
models: L2 L1F PB PB2 RC on Fable; L1 L3 FIXUP on Opus; no Fable message names Opus
W4 seam: refuses cleanly while W5 has not landed; once landed, carries exactly W5's first row (opening 8:6) as read-only context
applier accept step (R0 could not test it), real W1 rows and the real validator behind my shim: ACCEPT byte-exact; ACCEPT_WITH_CORRECTIONS equals my own digest ded51422, one line changed; a RED correction leaves nothing under accepted/; FIXUP refused, nothing written
validator: GREEN on W1, W2, W3 and W4 copies (30 rows), inputs unchanged
with all six corrections applied: harness 14/14; renders 29, refusals 0; the seam-move ruling is refused at stage match
for the BOSS: the 80% cap is not a gate in any tool; RC is one per part, not one per byte fix; R0's four questions; three brief/tool disagreements (in the JSON)
not checked: real SP runs; W5-W10 on real rows; the validator at its installed path; real §3/§5/§6 and inventory in the builder (stand-ins)
e19_selfreport: I ran no listing and no glob. Every Read and Grep named one exact file. Disclosed: R0's harness, which I ran, rmtree-walks the OUT\mirror tree it builds, and the mirror pin guard rglobs the mirror Rev folder.
I wrote only under OUT. I ran no git, wrote no receipt and touched no registry. tool_calls_used: 44 (counted)
deliverable: OUT\check_r0a1.json, written after this file; it holds this file's sha256
limit: an accountable work summary; not chain of thought and not independent proof.
