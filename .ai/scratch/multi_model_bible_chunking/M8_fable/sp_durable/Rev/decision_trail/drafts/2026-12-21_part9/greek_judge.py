"""Judgement for each word the two parsed Greek editions of Revelation parse differently: does the passage's boundary rest on it? (standard, T7)
The pairs are measured by parse_pairs_rev.py; only the reasons are written by hand, keyed by verse and word. A pair with no reason, or a reason with no pair, is refused."""
import json, sys
R = {
("1.13", "περιεζωσμένον"): "NO: the word describes the sash of the figure inside 1:12-1:16. The passage opens on John turning to see at 1:12, and nothing at either end depends on whether the form is passive or middle.",
("3.4", "αὐτῶν·"): "NO: it is the 'their' of 'their garments', and points back to the names or to the people who bear them, in the middle of the message to Sardis. That message is bounded by its address at 3:1 and its call to hear at 3:6.",
("4.4", "περιβεβλημένους"): "NO: it describes the elders' white clothing inside the throne scene. The scene opens with the vision formula at 4:1 and closes on the elders' praise at 4:11.",
("5.6", "ἀρνίον"): "NO: the Lamb's arrival at 5:6 is weighed as a place to break, but on the seeing formula and the new figure. Both stand whether the noun is taken as what John saw or as a subject.",
("5.6", "ἑστηκὸς"): "NO: the word follows the case of the Lamb at 5:6. It says that the Lamb is standing, and a change of case leaves the figure, the verse and the passage's ends at 5:1 and 5:10 as they are.",
("5.6", "ἐσφαγμένον,"): "NO: the word follows the case of the Lamb at 5:6 and says that he looks slain. The passage's reasons use it for who has come in, not for its case.",
("6.1", "φωνὴ"): "NO: the word belongs to the comparison with thunder. The break at 6:1 rests on the seeing formula and on the Lamb opening the first seal.",
("7.9", "περιβεβλημένους"): "NO: the break at 7:9 rests on the time and seeing formula and on the great multitude coming in. The rival reading uses this word only because the white clothing returns at 7:13, which holds in either voice.",
("7.13", "ἀπεκρίθη"): "NO: the break at 7:13 does rest on this verb, because an elder now speaks to John. But middle and passive are two labels for the same form with the same sense, and the speaker is the same under both.",
("7.13", "περιβεβλημένοι"): "NO: the word stands inside the elder's question about the people in white. The break at 7:13 rests on his starting to speak, not on how the clothing word is parsed.",
("8.12", "τὸ"): "NO: the article goes with the third of the day, later in the verse. The passage is this one verse because the fourth trumpet sounds at its start and the eagle comes in at 8:13.",
("8.12", "τρίτον"): "NO: it is either the subject of the clause about the day or a measure of time in it. The passage's ends rest on the fourth trumpet at 8:12 and on the new sight at 8:13.",
("9.16", "τοῦ"): "NO: the word goes with the horsemen, or with the cavalry taken as a neuter, inside the sixth trumpet. That passage opens on the trumpet at 9:13 and closes on the list at 9:21.",
("9.20", "ἃ"): "NO: the word stands for the idols that cannot see, hear or walk, as subject or object of its clause. The passage's close is weighed on the refusal to repent at 9:20 and the list that ends at 9:21.",
("9.21", "τῶν"): "NO: the passage does close on this phrase about thefts, but only because the list ends there. The gender of the article changes neither the word it goes with nor the new sight that opens 10:1.",
("10.1", "περιβεβλημένον"): "NO: it says that the strong angel is clothed with a cloud. The break at 10:1 rests on the seeing formula and the angel himself. The editions do differ there on the word for 'another', which the passage's reasons state.",
("11.3", "περιβεβλημένοι"): "NO: it says that the two witnesses wear sackcloth. The break at 11:3 rests on the witnesses coming in and on the first-person promise to them.",
("11.8", "Σόδομα"): "NO: the place name is taken as singular or plural inside 11:7-11:13. That passage opens when the witnesses finish their testimony at 11:7 and closes on the earthquake at 11:13.",
("12.1", "περιβεβλημένη"): "NO: the word is quoted as part of the new figure, a woman clothed with the sun. The break at 12:1 rests on the great sign and on the woman, and both stand in either voice.",
("13.2", "αὐτοῦ,"): "NO: 'his' power and throne at 13:2 are the dragon's or the beast's, depending on the gender. The dragon's gift is the other reading's main ground for running on to 13:10, and it is a gift to the beast in either case. The ends rest on the sight at 13:1 and the question at 13:4.",
("13.11", "ὅμοια"): "NO: it compares the second beast's horns to a lamb's. The break at 13:11 rests on the seeing formula and on another beast coming up out of the earth.",
("15.3", "τῶν"): "NO: the article goes with 'nations' in one edition and with 'ages' in the other, inside the song. The passage's ends rest on the sight at 15:2 and on the song's last words at 15:4. The reasons already state that the word itself differs.",
("15.6", "περιεζωσμένοι"): "NO: it describes the angels' golden sashes. The passage opens on the temple being opened at 15:5 and closes on the smoke at 15:8.",
("17.4", "περιβεβλημένη"): "NO: it says that the woman wears purple and scarlet, inside 17:1-17:6. The ends rest on the angel's invitation at 17:1 and on John's wonder at 17:6.",
("18.16", "περιβεβλημένη"): "NO: it describes the great city inside the merchants' cry. The passage closes at 18:16 because the cry ends and the ship masters come in at 18:17.",
("18.23", "φανῇ"): "NO: it is the verb of the lamp that shines no more, inside the list of what has ended. The passage's ends are the angel's millstone at 18:21 and the charge about blood at 18:24.",
("19.13", "περιβεβλημένος"): "NO: it says that the rider wears a robe dipped in blood, inside 19:11-19:16. The ends rest on heaven being opened at 19:11 and on the title at 19:16.",
("21.8", "ἐβδελυγμένοις"): "NO: it names one group in the list at 21:8. The passage closes there because the speech ends on the second death and an angel comes to John at 21:9.",
("21.15", "χρυσοῦν,"): "NO: it says that the measuring reed is of gold. The break at 21:15 rests on the one who speaks with John and on the measuring that starts there.",
("22.19", "τῶν"): "NO: the article goes with the things written in the book, inside the warning of 22:18-22:19. Its gender does not touch where the warning starts or ends.",
("22.19", "γεγραμμένων"): "NO: the word means the things written in this book, at the end of the second warning. The passage's ends rest on the witness at 22:18 and on the promise and answer at 22:20.",
}
d = json.load(open("parse_pairs_rev.json", encoding="utf-8")); K = next(k for k, v in d.items() if isinstance(v, list) and v and isinstance(v[0], dict)); used = set()
for x in d[K]:
    k = (x["verse"][4:], x["rp"]["word"])
    if k not in R: raise SystemExit("REFUSED: no judgement for %s" % (k,))
    x["boundary_rests_on_it"] = R[k]; used.add(k)
if set(R) - used: raise SystemExit("REFUSED: judgements with no pair: %s" % (set(R) - used))
d["judged_by"] = "orchestrating session, claude-opus-5-5, 2026-12-21, from each passage's recorded reasons"; d["judged_for_rows"] = "DRAFT: rows of 2026-12-21 (parts 1 to 9 accepted, part 10 the writer's); to be read again against the final rows"
json.dump(d, open("greek_disagreements.draft.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(len(d[K]), "words judged", len(R), "reasons")
