"""usage: notes4.py OUT_NOTES OUT_NOTE_FOR_THE_COORDINATING_SESSION"""
import json,sys
from pathlib import Path
h=Path(__file__).resolve().parent; s=(h/"NOTES.next.v2.md").read_text(encoding="utf-8"); J=json.loads((h/"r2/shown2.json").read_text(encoding="utf-8")); F,C=J["counts"]["two_full_readers"],J["counts"]["confirm_readers"]; O=J["drawn_first_only_by_readers_who_had_been_shown_it"]; Y=J["drawn_first_by_a_reader_who_had_not_been_shown_it"]; Z=J["drawn_first_by_no_reader"]; K=J["capital_letters_in_SBLGNT"]; Q=J["other_hints_in_the_text_pages"]; assert not Q["drawn_by_either_at_the_others"]; assert json.loads((h/"r2/caps.json").read_text(encoding="utf-8"))["RP_capital"]==585
i=s.index("**But from the second packet on (2:1 onward)"); j=s.index("**The Sonnet full read is weak evidence on facts.**"); pc=lambda a,b:"%d%%"%round(100*a/b)
one=lambda n,d:"| %s | %d | %d (%s) | %d | %d |"%(n,d["breaks"],d["drew"],pc(d["drew"],d["breaks"]),d["unsure_only"],d["no_mark"]); two=lambda n,d:"| %s | %d | %d (%s) | %d | %d |"%(n,d["breaks"],d["both_drew"],pc(d["both_drew"],d["breaks"]),d["both_drew_and_neither_was_unsure"],d["neither_drew"])
new="""**But their papers had already named most of our breaks, so most of these marks are not independent.** This was found on 2026-12-21, after all the reads. `decision_trail/named_first.py` measured it on each reader's own record, up to the moment it saved its division of a part. Five things showed them our breaks:
- **The book plan, by far the most.** Before they marked anything from 2:1 on, the Fable reader had read its sections 3 and 5 to 7. The Sonnet reader and both confirm readers had read all of it.
- **An example of the answer's form** in both full readers' briefs, by our mistake: 7:30/7:31, 8:9/8:10 and 8:13/8:14. A second example ended at 8:21/8:22.
- **The list of their eleven parts,** which showed the ten breaks where the parts meet and how many rows each part had.
- **The word "(context)"** in the confirm readers' pages, beside the verses outside each stretch. It began or ended exactly at a break of ours.
- **The rows of earlier parts,** which now and then name a verse range further on.

The count is strict: a break counts as shown when any of these wrote it as a break, or gave it as the start or end of a verse range, even in a list of evidence. A verse number alone doesn't count.

| Both full readers | Breaks | Both drew first | Both drew, neither unsure | Neither drew |
|---|---|---|---|---|
%s

| Each reader alone, 2:1 to the end | Breaks | Drew | Unsure only | No mark |
|---|---|---|---|---|
%s

| The two confirm readers | Breaks | Drew | Unsure only | No mark |
|---|---|---|---|---|
%s

So at most %d of %d can count as independent agreement of the two full readers, not %d of 120. For the confirm readers it is at most %d of %d, not 74 of 98. Two cautions: a break that a plan names may also be a plainer one, so the gap doesn't measure how far the naming swayed anyone; and none of this shows that a break is wrong. Of the 120 breaks, %d were drawn first by at least one reader who had not been shown them, %d only by readers who had, and %d by no reader (`decision_trail/shown_breaks.v1.json` lists them). The disputes record says at every entry what had been named. @@BLIND@@

**The text pages themselves held three more hints.** SBLGNT opens %d of Mark's 673 verses with a capital letter, probably where its paragraphs open (inferred). %d of our 120 breaks stand at one of them, and only %d other verses after 1:1 have one. RP opens %d verses with a capital, so it gives no such hint.

| Drew first | At our %d breaks with a capital | At our %d breaks without one | At the %d capitals where we have no break |
|---|---|---|---|
| Fable | %d | %d | %d |
| Sonnet | %d | %d | %d |

The one capital outside our breaks that both drew is 15:40. All %d breaks that both drew and no paper had named are at a capital. The WEB repeats its opening quotation mark at a new paragraph inside a running speech: that is so at the head of %d verses, and %d of our passages open there (%s). Of our breaks at these verses Fable drew %d of %d first and Sonnet %d; neither drew any of the other %d. The chapter numbers stood on the page too, and %d of the 15 chapters after the first open at a break of ours. At the only %d breaks with no hint that we know of (%s) the two never both drew one.

So the pages gave every reader hints, and the writer too, and we can't tell how far they guided anyone. The plan forbids the WEB's capitals and quotation marks and all chapter divisions as evidence; it doesn't mention the capitals of SBLGNT. The fresh reader's papers leave out all three.

Neither full reader drew 15 of the 120 first; they kept all 15 afterwards. Both drew 15:39/15:40, where our rows have no break. The confirm readers also drew 6:5/6:6, 8:12/8:13 and 15:39/15:40, where our rows have none.

"""%("\n".join([two("All",F["all"]),two("Named in a paper of one or both",F["shown_to_one_or_both_in_any_way"]),two("Named in no paper of either",F["shown_to_neither"])]),
"\n".join([one("Fable: named in the plan",F["Fable"]["named_in_the_plan_or_edge_of_a_verse_range_there"]),one("Fable: not named in the plan",F["Fable"]["not_so_named_in_the_plan"]),one("Sonnet: named in the plan",F["Sonnet"]["named_in_the_plan_or_edge_of_a_verse_range_there"]),one("Sonnet: not named in the plan",F["Sonnet"]["not_so_named_in_the_plan"])]),
"\n".join([one("All",C["all_shown_on_both_sides"]),one("Shown in one of their papers",C["shown_in_any_way"]),one("Shown in none of them",C["shown_in_no_way"])]),F["shown_to_neither"]["both_drew"],F["shown_to_neither"]["breaks"],F["all"]["both_drew"],C["shown_in_no_way"]["drew"],C["shown_in_no_way"]["breaks"],len(Y),len(O),len(Z),K["verses_that_SBLGNT_opens_with_a_capital"],K["our_breaks_at_one"],len(K["capitals_where_we_have_no_break"]),585,K["our_breaks_at_one"],len(K["our_breaks_without_one"]),len(K["capitals_where_we_have_no_break"]),*K["Fable_drew"].values(),*K["Sonnet_drew"].values(),K["named_in_no_paper_of_the_two"]["at a capital: both drew, of"][0],len(Q["verses_the_WEB_opens_with_a_repeated_quotation_mark"]),len(Q["our_breaks_at_one"]),", ".join(x.split("/")[1] for x in Q["our_breaks_at_one"]),len(Q["Fable_drew"]),len(Q["our_breaks_at_one"]),len(Q["Sonnet_drew"]),len(Q["verses_the_WEB_opens_with_a_repeated_quotation_mark"])-len(Q["our_breaks_at_one"]),Q["chapters_after_the_first_that_open_at_a_break_of_ours"],len(K["no_hint_that_we_know_of"]),", ".join(K["no_hint_that_we_know_of"][:-1])+" and "+K["no_hint_that_we_know_of"][-1])
assert len(Y)+len(O)+len(Z)==120; s=s[:i]+new+s[j:]; assert s.count("| 4 Two independent full readers |")==1; s=s.replace("| 4 Two independent full readers |","| 4 Two full readers, each working alone |"); assert "their marks are independent" not in s; Path(sys.argv[1]).write_text(s,encoding="utf-8",newline="\n"); print(new)
D=lambda f:json.loads((h/"r2"/f).read_text(encoding="utf-8")); a,b=D("disputes.json"),D("disputes_s2.json"); E=[x for x in b["entries"] if x["passage"] in("4:10-12","9:14-27","14:12-16")]
Path(sys.argv[2]).write_text("# Mark: what the readers had been shown before they marked their own divisions\n\nNot installed. Version 6983e29e7fe1 of the record, in place of 963c308506d0.\n\n## The new part of the closing notes\n\n"+new.replace("@@BLIND@@","(The fresh reader's result comes here.)")+"\n## The opening note of the record\n\nOld (53d1478f268e):\n\n"+a["first_marks_note"]+"\n\nNew:\n\n"+b["first_marks_note"]+"\n\n## Three of the 97 lines under the stories\n\n"+"\n".join("- **%s:** %s"%(x["passage"],x["first_marks_limit"]) for x in E)+"\n",encoding="utf-8",newline="\n")
