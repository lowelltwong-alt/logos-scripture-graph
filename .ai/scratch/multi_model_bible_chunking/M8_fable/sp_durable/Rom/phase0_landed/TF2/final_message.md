# TF2 confirm lane: all three changes confirmed, 7 minor defects, none blocking

- Pins: 114 of 114 match, at the start and at the end.
- Change 1 (supplements install): confirmed. Holding copies plus S1C2 D1 to D4 rebuild the installed files byte for byte; the harness differs only by the orchestrator insert, the build_launch.py pin and change 3.
- Author rule: same lane accepted; other lane, no landing row, no launch row and no lane on either side are all refused.
- Harness: 165 of 165 arms ok. With the D2 field check removed: 163 of 165, and the two that fail are the inserted arms.
- No supplement: the old and new applier print the same on all nine rulings.
- Change 2 (ngram7 test): confirmed. Relative, "..", in-tree and other-case paths are refused with nothing created; the outside path passes 8 of 8.
- Change 3 (tag rule): confirmed. The sweep emits no tag change on any part and its class A output is unchanged. W2 and W4 rebuild to the accepted files; suite GREEN, 0 role_tokens flags on both.

Act on these two first:
- TF2-D6: all 8 accepted W2 rows still say "near side" and "far side" of their own opening edge, which the amendment forbids. It needs a part BOSS amendment.
- TF2-D7: the PBB brief builder pins the old class ruling without the amendment. Fix it before the next PBB launch.

The other five have exact corrections: a path spelling that gets past the ngram7 guard (D1), stale text in two tools (D2 to D4), and a weak fixture in one inserted arm (D5).
The applier does not run the suite before it accepts a part, though the amendment requires it GREEN; that rests on procedure.

E-19: no listing or glob on SP. Two on my own OUT (a folder walk to detect created files, and one find with its output discarded), so I cannot report "none".
Not checked: the real review receipts, and whether the W3 trial copy was discarded. Tool calls: about 45, over the budget of 35.
