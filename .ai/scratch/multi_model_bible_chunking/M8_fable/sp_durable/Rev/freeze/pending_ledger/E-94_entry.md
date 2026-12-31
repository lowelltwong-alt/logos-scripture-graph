## E-94 (2026-12-09) - RECURRENCE OF OW-43 (a): A DIGEST COMPLETED BY HAND AT A REVELATION BUILDER RETROFIT; CONTROL MOVED INTO THE TOOLS

**What happened (MEASURED; SP/Rev/freeze/CYCLE_STATE.md, section 16:57:13Z).** At the block 22 retrofit (lane X1R), the
orchestrator passed `retrofit_add_lanes.py` two expected digests it had completed by hand from 16-character prefixes
it had printed earlier, instead of copying them from tool output. The tool's own equality assert refused the first,
and nothing was written. The run was repeated with digests taken from `sha256sum` output in the same command. This is
the second hand-completed digest on 2026-12-09, after the TA2 #e1 prompt (E-93 item 2), and it came after OW-43 (a)
was in force.

**Impact.** Observed: none; one refused run. Counterfactual: the same habit applied to a value that a script records
rather than compares (a launch row's brief or message digest, a landing row's output digest, or a lane prompt) would
put a false digest into a durable receipt and break the audit chain for that lane, or, in a prompt, waste a Fable
dispatch as TA2 #e1 did. It is a recurrence of an owner-adopted rule, so it is scored on that counterfactual, not on
the luck that this tool compared the value.

**Root cause.** OW-43 (a) was enforced for prompts (the prelaunch gate prints them) but not for digests passed as
command-line arguments. The orchestrator printed 16-hex prefixes in its own command output and later needed the full
values, so it reconstructed them instead of re-reading them. A rule held only by care failed the second time.

**Audit of sibling paths (MEASURED by code reading and test arm A7).** Every digest argument in the scripts used
today is compared with a digest the script computes from the named file, and refuses a difference before writing:
the three launch recorders (`--brief-sha`, `--message-sha`, `--expect-before`), the landing recorders and
`install_review_output.py` (`--expect-before`), `campaign/_replace_inplace.py` (`--expect-before`) and
`gen_writer_landing.py` (the deliverable digest). None records a typed value unchecked. The exposure was in the
orchestrator's own composition, which the controls below remove.

**Controls (MEASURED; orchestrator scratch rev_p0, digests at landing).**
- `retrofit_add_lanes.py` v2 takes no digest argument. It computes the installed files' digests itself and writes them,
  full, to `mesh_retrofit_record.json`. Any hex-looking argument is refused. sha256 85de577d0a6495d71fef7563ff4f17f66a030cca64551f741f72e9abfe2ff2b4.
- `record_launch.py` (new) records launch rows with no typed digest or time. It reads both digests and the launch time
  byte for byte from the prelaunch gate's own output file. It checks the SEND block's BRIEF line and the brief on disk
  against them, and computes the receipts' expect-before itself. Any hex-looking argument other than the agent id is
  refused. sha256 9ded2a95b787940d3c075ee4b66880b032ff6fd2fb18d69dad6fd8ac3e9dd8b7.
- `gen_writer_landing.py` v2 refuses an expected deliverable digest that is not a full 64-hex value, before any write.
  sha256 40387bbde55f22ce5b582abfe6946e359eeb4b77a2b5a80f1e2054c33ea71efb.
- Adversarial test `_test_digest_controls.py` passes 7 of 7 arms. A padded prefix is refused by the retrofit, the
  wrapper (as an argument, inside the gate file, and padded to 64 hex) and the landing tool. The installed phase 0
  recorder refuses a padded digest and leaves the receipts byte-identical. The genuine gate file passes a dry run.
  sha256 97326c2181ad08d3d8f4ad5740ff670b5fb138e0836cf6054052eb0783f21a96.
- Output rule: the orchestrator prints full digests to files and shows prefixes only in summaries it reports; any
  value a later command needs is read from a file or from tool output, never re-typed.
- These are orchestrator scratch tools for Revelation. Porting them to the campaign tools is a close-time
  method-change proposal, not adopted here.
