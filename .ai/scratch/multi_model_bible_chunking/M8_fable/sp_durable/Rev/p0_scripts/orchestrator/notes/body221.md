This section covers receipts lines 1-138 (Phase 0) and review receipts lines 1-152.
REPORTED by the parent (after 17:55Z): from the usage records, PB W7 had cost 2.92 weighted units by 17:52Z (about 4.8 Fable points) and L2 W9 2.48 units (about 4.1 points), against 1.0 to 1.5 units for earlier Fable lanes (PB W6: 1.41). It suggests: rulings for W8 to W10 and the W10 Greek review first, second rulings only where a fix-up needs one, the whole-book lanes after the reset; and asks why PB W7 cost so much more. Romans' final readers now run on Opus.
MEASURED by rev_p0/lane_cost.py and rev_p0/lane_out.py (they sum the usage fields of each lane's transcript and count calls; no transcript text was read):
  lane      requests  cache-write  cache-read  output  minutes  Write/Edit calls
  PB W6        25        301K        5.12M      103K      17          9      (launched before the model switch)
  L2 W8        21        443K        3.36M      101K      16          9      (before)
  PB W7        48        918K        9.14M      300K      50+        48      (after; still running when measured)
  L2 W9        29        875K        4.01M      293K      47          8      (after)
  L2O W9       26        207K        3.84M       67K      11                 (Opus, after)
  L2O W10      41        233K        6.90M       82K      13                 (Opus, after)
Output tokens per minute are the same before and after (about 6K a minute), so the two dear lanes were not slow: each produced about three times the output. In L2 W9 the tool-call text is 158K characters against 102K in L2 W8, so most of the extra output is not written files. Each dear lane also had 3 requests that rewrote more than 60K tokens of cache, and L2 W9 had 2 gaps longer than five minutes.
MEASURED (get_session, about 17:58Z): this session's model is claude-fable-5-2 and its effort is xhigh. Its effort before the switch is UNAVAILABLE.
INFERRED, not proven: since the switch of about 16:50Z, a subagent launched with model 'fable' is the same model as this session and takes this session's xhigh effort, where earlier Fable lanes (launched from an Opus session) ran at the agent default. It fits the four Fable lanes and the two unaffected Opus lanes. The other reading, that W7's ruling and W9's review were simply bigger jobs, explains PB W7 (48 unit writes, the largest finding list) but not L2 W9 (8 rows).
TEST: L2 W10 and PB W8 (launched 17:55Z, after the switch). If each runs about 45 minutes with about 300K output tokens, the inference stands.
NOT MINE TO CHANGE: the session's model and effort, and an effort value on an Agent call, are Lowell's (the Agent tool allows an effort value only on the user's or an instruction's word). Lowell is being told and asked.
HOLD (mine): no new Fable lane (PB W9, PB W10) launches until L2 W10 or PB W8 has landed and its cost is read, or Lowell answers. Landing and accepting go on.
Next body number: 222. Method: the section of 15:54:21Z.
