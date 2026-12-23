# W0 heb_writer_tooling_w0_a1#e1 (claude-opus-5-5, grader_fallback (OW-25)): Hebrews writer-lane tooling
VERDICT: the seven files are built and proven in the OUT mirror. No hard stop fired.
- Inputs: 42/42 pins verified; the 3 COMMON pins were verified and copied byte-exact into the mirrors.
- Validator f076caad354d: 25 fields (Romans' 23 plus lxx_vs_mt and confidence_reason), §6 types, tiling (its own check plus check_tiling), parent seams, C1-C14, E-01/A-1 and E-65. It writes nothing.
- Harness: CASES 102 FAILED 0 GREEN on run 3 (mirror). Every arm C1-C14 has at least one must-fail and one pass fixture, spliced from the Hebrews bytes. Run 1 caught my own C14 defect: it read the C8 label 'LXX-vs-MT:' as an MT token (33 RED). Fixed, with a regression case added.
- Template: §8 rules 1-12 are inserted by script and digests are equal (strategy = template = 2f986090fc00). The attribution lines come from the inventory, and the book-fact counts were re-measured from the bytes.
- Builder: dry-run W1-W8 gives 0 placeholders, §8 verbatim, 30 pins and 0 mismatches against the W0 digests. An injected 'Romans' gives REFUSED: the brief names another book, 'Romans' (E-65)
- Real W1 build (twin mirror M8_fable): _brief_pin_check MATCH, _launch_message_check --book Heb MATCH.
- Receipts (a scratch file in the twin): a launch row and a landing row were appended, and a wrong --expect-before was REFUSED for each.
FINDINGS:
1. The brief's mirror root OUT\mirror\M8 cannot pass _launch_message_check. That check needs the literal path M8_fable\ERROR_PATTERN_LEDGER.v1.md, so the M8 build was REFUSED with "ledger path to verify". A byte-identical twin at OUT\mirror\M8_fable MATCHes. The production root is M8_fable.
2. The writer root SCR ...\scratchpad\heb_w is ASSUMED. The builder and append_launch_row share it; confirm it before launch.
3. The COMMON pins have READ-only use lines, but I copied them into the mirrors so the pin rows resolve. This is a deviation (digest-checked).
4. E-19 self-report: I ran no listing and no glob. My helper scripts did make existence calls on OUT files; details are in report.json e19_selfreport.
5. For Fable end review: C1 is strict, with no plan-seam escape. At parent starts whose §5 evidence names no closure of the listed kinds (1:5, 3:7, 8:1; INFERRED), a writer must name a closure. C11 exempts every byte-exact Greek run, which is narrower than the method record. Every predicate is an ASSUMED form reading.
I ran no git, wrote no receipt outside the mirror scratch file and did not touch the registry. All writes are in OUT. Report: OUT\report.json (written last).
