"""Two story fixes the trail check's T5 asked for (no internal labels; at most 8 sentences). usage: fix_stories.py STORIES"""
import json, sys
p = sys.argv[1]; S = json.load(open(p, encoding="utf-8"))
a = S["Rev.6.9-Rev.6.11"]["story"]; o = "It is routed as REV-FE-WBF-02 and, under OW-40, goes to the campaign-end review."
assert a.count(o) == 1; S["Rev.6.9-Rev.6.11"]["story"] = a.replace(o, "It is routed as REV-FE-WBF-02 and, under the owner's rule for late wording findings, goes to the campaign-end review.")
S["Rev.13.11-Rev.13.18"]["story"] = ("This passage is the second beast, from Καὶ εἶδον ἄλλο θηρίον at 13:11 to the number at 13:18, and its boundaries were not contested. "
 "It needs an entry because the Opus checker of the last close pair (a4) read the row whole and left one low finding. "
 "The checker tested both edges: the onset at 13:11, where the Robinson-Pierpont text has a paragraph mark, and the close at 13:18, before 14:1 opens again with Καὶ εἶδον. "
 "The finding concerns a label. "
 "The row cites a rule of the book strategy, to give no weight to a missing paragraph mark at a chapter's first verse, and marks that citation as evidence that could not be found. "
 "The checker measured that the rule says exactly that, so the citation should be marked as text taken from its source, and said the slip misleads no reader. "
 "Under the owner's rule for late wording findings it goes to the campaign-end review, deferred rather than dropped.")
json.dump(S, open(p, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print("fixed")
