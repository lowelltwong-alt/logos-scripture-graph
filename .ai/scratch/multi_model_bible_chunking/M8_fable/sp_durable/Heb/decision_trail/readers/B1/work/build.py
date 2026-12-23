import json,glob
o="C:/Users/lowel/AppData/Local/Temp/claude/s/768519703158/scratchpad/heb_blind/B1/out/"
br={};un={}
for i in range(1,7):
    d=json.load(open(o+"marks_T0%d.json"%i,encoding="utf-8"))
    for b in d["breaks"]:
        k=b["after"]
        if k not in br or ("Repeat" in br[k]["why"] and "Repeat" not in b["why"]): br[k]=b
    for u in d["unsure"]:
        un.setdefault(u["after"],u)
for k in br: un.pop(k,None)
for k,b in br.items():
    b["before"]=k+1
    if b["why"].startswith("Repeat of"):
        pass
out={"schema":"m8_bare_text_division.v1","lane":"B1","reviewer_model":"claude-sonnet-5-5",
"breaks":[br[k] for k in sorted(br)],
"unsure":[un[k] for k in sorted(un)],
"changed_from_first_marks":["No first mark was withdrawn after reading the whole letter. Places marked again in overlapping files (38|39, 43|44, 77|78, 84|85, 89|90, 93|94, 135|136, 195|196, 249|250) were kept once, with the first full reason. 62|63 and 81|82 stay undrawn: after seeing the whole letter the word of God (63-64) still serves the rest warning and the 'press on' (82-84) still answers the milk rebuke.",
"The 'close' places in the faith catalogue (216|217, 228|229, 231|232) were kept: with 210-249 being 40 verses, I judged a pause at each change of figures to be better than one very long passage, but they are my weakest breaks."],
"remembered":"The printed chapter divisions of Hebrews came to mind at several places (after 4, 14, 18, 38, 43, 51, 64, 77, 89, 101, 129, 142, 152, 188, 201, 209, 249, 260, 266, 278). In each case I kept a break only where I could cite words. Some printed ones I did not follow: I did not split at 5-6 (the catena inside one sentence thread) and I did not put a break where a printed section starts at v62/v81 style points. The printed chapter boundary at the opening of the high-priest section (v65) matched my text reasons, so it may have nudged me; the break before the Melchizedek description (v102) and after the oath/anchor passage was drawn from οὗ τος γὰρ ὁ μελχισεδέκ, not from memory.",
"remarks":"Verse numbers are the continuous ones of the bare text. The long stretches without a break (e.g. 52-64, 68-77, 102-111, 112-129, 130-135, 136-142, 143-152, 153-170, 171-188, 189-195, 196-201, 202-209, 210-216, 250-260) are each one connected argument or exhortation; any later reader splitting them should show the turn in the words. Edition differences matter little to the breaks; SBLGNT v121-122 and v128 use parentheses where RP has dashes, which does not move any break. The SBLGNT text of v41-42 shows the Psalm line differently split between verses, which only changes where the verse boundary falls inside the quotation, not the breaks."}
json.dump(out,open(o+"division.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(br),len(un),sorted(br))
