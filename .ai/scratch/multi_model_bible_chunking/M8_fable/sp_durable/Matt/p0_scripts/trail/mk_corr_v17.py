"""corrections.v17.json: one verse number in the still_open sentence of 093's story, the sentence that repeats the clause batch 9 corrected in the row (b9.py). R265: "in the two places of its entry that repeat it. Nothing else."
The other place, positions/0/view, is copied from the row by gen_disputes. The old sentence is read from the story file, so nothing of it is typed here but the number. usage: mk_corr_v17.py THIRD_WRITING_DIR OUT.json (create-only)"""
import json, re, sys
from pathlib import Path
SPL = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]  # noqa: E731
got = [v for b in sorted(Path(sys.argv[1]).glob("b[0-9][0-9].json")) for k, v in json.load(open(b, encoding="utf-8")).items() if k[-3:] == "093"]; assert len(got) == 1
s, src = SPL(got[0]["still_open"]), got[0]["sources"]["still_open"]; a, b = "14:22 begins the crossing of the sea that runs to 14:33;", "14:22 begins the crossing of the sea that runs to 14:34;"
i = [n for n, x in enumerate(s) if a in x]; assert len(s) == len(src) and len(i) == 1 and s[i[0]].count(a) == 1 and not any(b in x for x in s)
json.dump({"schema": "m8_story_corrections.v1",
           "why": "One verse number. The confirm lane FC (sitting 5, run matt_fixconf_FC_a1#e5) found that the crossing of the sea does not end at 14:33, where they are still in the boat, but at 14:34. Batch 9 corrects the row; this corrects the sentence of the entry that repeats the row's clause. Ordered by the coordinating session (R265).",
           "corrections": [{"decision": "093", "field": "still_open", "old": s[i[0]], "new": s[i[0]].replace(a, b), "sources": src[i[0]],
                            "reason": "the crossing ends at 14:34 (rp:Matt.14.34 \"Καὶ διαπεράσαντες ἦλθον\"); at 14:33 they are still in the boat (\"οἱ δὲ ἐν τῷ πλοίῳ\")",
                            "finding": "FC sitting 5, item R003 (decision_trail/readers/FC/s5/fc_verdicts_FC_s5.json)"}]}, open(sys.argv[2], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("ok, sentence", i[0] + 1, "of", len(s), "sources", src[i[0]])
