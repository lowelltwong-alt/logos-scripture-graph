"""The paragraphs of the closing notes on the reader of the bare text, every number from the files. usage, from sp_durable: blind_note.py bare_text_reader.v1.json OUT.txt"""
import json, sys
from pathlib import Path
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))  # noqa: E731
o = J(sys.argv[1]); c = o["counts"]; t = c["all"]; g = c["by_what_the_papers_had_shown"]; k = c["our_breaks_at_a_capital_of_SBLGNT"]; f = c["our_breaks_without_one"]; N = c["drawn_by_no_such_reader"]
n = lambda d: sum(d.values()); s = g["drawn_first_only_by_readers_who_had_been_shown_it"]; z = g["drawn_first_by_no_reader"]; w = g["shown_to_neither_full_reader"]  # noqa: E731
M = J("Mark/review/blind_B1/marks_B1.v1.json"); Dv = J("Mark/review/blind_B1/out/division.json"); V = J("Mark/review/blind_B1/map_B1.v1.json")["verse"]; K = J("Mark/decision_trail/shown_breaks.v1.json")["capital_letters_in_SBLGNT"]
other = set(K["capitals_where_we_have_no_break"]); at = lambda L: {V[str(x["before"])] for x in L}; nb, places, op = len(Dv["breaks"]), len(V) - 1, M["its_passages"]  # noqa: E731
ch = [x for x in M["breaks"] if x["break"].split("/")[1].endswith(":1")]; assert not at(Dv["breaks"]) & other and "1:1" not in other and all(x["mark"] == "agreed" for x in ch)
assert [x["break"] for x in o["breaks_it_drew_that_we_do_not_have"]] == ["6:33/6:34", "8:12/8:13"] and t["not drawn"] == 22
b = """**So one more reader divided the whole book from bare text.** It was a new Claude Sonnet reader. It got the verses numbered 1 to %d, with no chapters, no capital letters, no critical signs, no plan and no rows; it read all of all three texts (measured), and Lowell chose the run on 2026-12-21. It made %d passages where we have 121.

| Our breaks | Number | It drew | It was unsure, leaning to no break | It did not draw |
|---|---|---|---|---|
| All | %d | %d (%d%%) | %d | %d |
| First drawn only by readers whose papers had named them | %d | %d | %d | %d |
| First drawn by no reader | %d | %d | %d | %d |

By chance, %d marks over the %d places between its verses would hit about %d of our breaks; it hit %d. Of the %d breaks that no paper of the two full readers had named, it drew %d.

That makes %d of 120 breaks drawn by at least one reader whose papers had not named them. **The other %d rest on our own reasons, as far as these tests show**: %s. No row was changed because of this reader; the breaks it didn't draw are a question for the end review (`fable_end_review/bare_text_reader.v1.md`). It drew two breaks that we don't have, 6:33/6:34 and 8:12/8:13, and one of the confirm readers had drawn the second too.

It never saw a capital letter. It drew %d of our %d breaks that stand at a capital of SBLGNT and %d of the %d that don't. At the %d verses after 1:1 where SBLGNT has a capital and we have no break, it drew none, and at %d of them it was unsure and leaned to no break. So where our rows and the printing part, it sided with our rows at every capital where we have no break, but drew only %d of our %d breaks that have no capital.

Its limits: it is the same model as the Sonnet full reader, and it says that printed chapter divisions came to its mind; it drew all %d of our breaks that open a chapter. Its passages are somewhat longer than ours, %d against 121. So it is independent of our papers, but not of what Claude models have learned. At the 22 places where it drew nothing, that is no judgment against our break, and no support for it either.""" % (
    len(V), op, n(t), t["agreed"], round(100 * t["agreed"] / n(t)), t["unsure"], t["not drawn"], n(s), s["agreed"], s["unsure"], s["not drawn"], n(z), z["agreed"], z["unsure"], z["not drawn"],
    nb, places, round(nb * 120 / places), t["agreed"], n(w), w["agreed"], c["drawn_by_a_reader_whose_papers_had_not_named_it"], len(N), ", ".join(N[:-1]) + " and " + N[-1],
    k["agreed"], n(k), f["agreed"], n(f), len(other), len(at(Dv["unsure"]) & other), f["agreed"], n(f), len(ch), op)
Path(sys.argv[2]).write_text(b + "\n", encoding="utf-8", newline="\n")
