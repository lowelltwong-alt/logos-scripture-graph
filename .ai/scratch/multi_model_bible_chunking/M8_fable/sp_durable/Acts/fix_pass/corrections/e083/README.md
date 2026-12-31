# Acts 15:36-41 (M8-Acts-083): the end-review item and the record entry (2026-12-30T00:20Z)

The confirm reader CR5 could not decide one statement in this row: that Paul at 15:41 does what 15:36 had proposed. The coordinating session's ruling R285 sends it to the end review. The row does not change, and no break moves.

A passage about which something was sent on counts as a hard decision (R35), so it needs an entry in `Acts/disputes.json` and a grade by a record reader. The entry was made here. The record before it is `Acts/decision_trail/disputes.as_read.v6.json`. The reader is K35, on packet_v10.

| File | sha256 | What it does |
|---|---|---|
| `gen_routed_cr5.py` | `819e5d0bbbf256a3edf393dcc037996dc2306b4402774832fc168edd526f4eb5` | writes the end-review item about Acts 15:41 from the confirm reader CR5's own words (R285) |
| `mk_entry083.py` | `e73fd4903f11c3e488d0ebc972e7057fed4a0812b538043da4b64abe2f34fa3d` | makes the record entry of M8-Acts-083 with the record's own generator and puts it in its place; every other entry stays as it was |
| `words083.json` | `f77d283fe2a39069affbda28bd78a5c35ad67184b88f47e94f59d7b812f1b2c1` | the plain words of the entry: reason, what is still open, what would change it, the story (written by claude-opus-5-6) |
| `facts083.json` | `fba4ed2657acc3514ee1fd625859ded94b9849bfbcc2e08595d8263332091465` | what the generator collected for the entry |
| `entry083.json` | `e046395bd418bcee42110b50bf124aac1c14b98166908c8728e735c31a602fa8` | the finished entry |
| `day.txt` | `1517009656657a4bc1c80b8c43d829aa9234d241eefb0bc48452ed86de2c34aa` | the date from the computer's clock |
| `trail.txt` | `db750abefc2c4b15a6e4410c4847d19b4bf6b1f4ed6e2a41bcfc3da31fe3ba08` | the closing check that asked for the entry (run on staged copies) |
| `staged_index.v2.py` | `7cdd8dc6c3d33db769e1db6961412c903fb7179f06c00b8fb39230092e7fcc9a` | builds the index on staged copies, also for files that are new; it replaces third/staged_index.py, which gave a brand-new end-review file no step and no line in the side list |
| `staged_trail_check.out` | `f2d7855a2e556d79312b8b217a2874cfadab3c753be32d2cba905b2fccd85421` | the closing check on staged copies with item, record and index in place, before the reader's grade |
| `port_v16.py` | `8b2b80470d457dbd03b6934dfca88f081073e0f5f136eafce4543c1b3c2468fc` | makes the v9 brief template, brief builder and landing tool for reader K35 |
