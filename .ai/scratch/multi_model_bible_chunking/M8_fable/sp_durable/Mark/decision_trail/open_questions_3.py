"""After K4's later answer and the count of shown breaks: point G gets the answer, K and L are new, and the pointer in questions.v1.json names them. usage, from sp_durable: open_questions_3.py OPEN.md QUESTIONS.json SHOWN_BREAKS.json LATER_ANSWER.json OUT.md OUT.json"""
import json, re, sys
from pathlib import Path
O, Q, B, L = (Path(p).read_text(encoding="utf-8") for p in sys.argv[1:5]); Q, B, L = json.loads(Q), json.loads(B), json.loads(L); W = lambda t: re.sub(r"\s+", " ", t)  # noqa: E731
r = L["reply"]
for x in ("not an independent grader here", "The word-stop point is only weak support", "drop the word-stop clause or mark it as supporting only, and add the tags"): assert x in r, x
def wrap(t, w=150):
    out, cur = [], ""
    for k in t.split(" "):
        if len(cur) + len(k) + 1 > w: out.append(cur); cur = "   " + k
        else: cur = cur + " " + k if cur else k
    return "\n".join(out + [cur])
i = O.index("\nH. "); assert O.count("\nH. ") == 1
G2 = wrap('   Asked once more after the correction, the same reader called the reason real (review/r1/record_K4_out/later_answer_K4.json). It also said that it is "not an independent grader here", because two sentences of the reason are its own words; that "the word-stop point is only weak support", since the meal could be the Passover meal without the word; and that one should "drop the word-stop clause or mark it as supporting only, and add the tags" that name the kind of evidence. The entry was left as it is, because a change would have cancelled the answer. Question: should the clause go, and is the reason real in the eyes of someone who wrote none of it?'.strip())
G2 = "   " + G2; O = O[:i] + "\n" + G2 + O[i:]
only, none = B["drawn_first_only_by_readers_who_had_been_shown_it"], B["drawn_first_by_no_reader"]; j = O.index("\n## ", O.index("\nJ. ")); K = B["capital_letters_in_SBLGNT"]
kt = wrap("K. %d of our 120 breaks were drawn first only by readers whose papers had named them, and %d by no reader. The lists are in decision_trail/shown_breaks.v1.json (drawn_first_only_by_readers_who_had_been_shown_it, drawn_first_by_no_reader). No row was changed for it, and nothing here says that one of these breaks is wrong. Question: do they hold for a reader who has seen no paper of ours?" % (len(only), len(none)))
lt = wrap("L. The plan forbids the WEB's capitals and quotation marks and all chapter divisions as evidence, but it doesn't mention the capital letters of SBLGNT, which stand at %d of our 120 breaks and at %d other verses after 1:1. Question: should the method forbid them by name, and should readers get the Greek in small letters?" % (K["our_breaks_at_one"], len(K["capitals_where_we_have_no_break"])))
O = O[:j].rstrip("\n") + "\n\n## What the readers had been shown before they marked\n\n" + kt + "\n" + lt + "\n" + O[j:]; a = "Four more questions for the same review stand in fable_end_review/open_questions.v1.md, G to J. They ask about words and not about a division: "; b = "They are named here so that nobody misses them"
assert Q["wording_questions"].startswith(a) and Q["wording_questions"].count(b) == 1; Q["wording_questions"] = Q["wording_questions"].replace(a, "Six more questions for the same review stand in fable_end_review/open_questions.v1.md, G to L. G to J ask about words and not about a division: ").replace(b, "K asks about the breaks that only readers drew whose papers had named them, and L about the capital letters of SBLGNT. " + b)
Path(sys.argv[5]).write_text(O, encoding="utf-8", newline="\n"); Path(sys.argv[6]).write_text(json.dumps(Q, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(len(only), len(none), Q["wording_questions"])
