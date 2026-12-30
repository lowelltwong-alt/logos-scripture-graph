"""Build Luke's one FIX_LIST.json (form after Mark/review/gen_fix_list.py). Every "wrong" sentence is copied from the reviewed rows by script (an anchor must match exactly one sentence), so nothing is
retyped. Boundary items come from a JSON file written after the judge's ruling. Neutral wording: the confirm reader sees wrong, evidence and should_stand.
usage: gen_fix_list.py ROWS REVIEW.json BOUNDARY_ITEMS.json|NONE OUT.json [--dry]"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); SP = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(SP / "Luke/tools"))
import luke_lib  # noqa: E402
rows_p, rev_p, bnd_p, out_p = sys.argv[1:5]; raw = open(rows_p, "rb").read(); L = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x]; R = {r["decision_id"][-3:]: r for r in L}; W = luke_lib.load_witnesses(); W["web"] = W.get("web") or luke_lib.load_web_clean(); order = sorted(W["web"]); items = []
sha = lambda b: hashlib.sha256(b).hexdigest(); SPLIT = r"(?<=[.;])\s+(?=[A-ZΑ-Ω\"0-9])"; ends = lambda r: [tuple(map(int, x)) for x in re.findall(r"\.(\d+)\.(\d+)", r["span"])]  # noqa: E731


def leaves(v, p):
    if isinstance(v, str): yield p, v
    elif isinstance(v, list):
        for i, x in enumerate(v): yield from leaves(x, "%s[%d]" % (p, i))


def sents(d): return [(p, q) for k, v in R[d].items() if k not in ("strong_or_hebrew_tags_used", "span", "decision_id") for p, s in leaves(v, k) for q in re.split(SPLIT, s)]


def sent(d, anchor):
    hit = [x for x in sents(d) if anchor in x[1]]
    if len(hit) != 1: sys.exit("REFUSED: %s: %r is in %d sentences" % (d, anchor, len(hit)))
    return hit[0]


def add(finding, d, anchors, evidence, should, kind="fact", source="orchestrator", wrong=None, fields=None):
    H = [sent(d, a) for a in ([anchors] if isinstance(anchors, str) else anchors)]
    items.append({"n": 0, "rows": [R[d]["decision_id"]], "kind": kind, "finding": finding, "fields": fields or sorted({re.sub(r"\[\d+\]$", "", p) for p, _ in H}), "wrong": wrong or " / ".join("%s: \"%s\"" % h for h in H), "evidence": evidence, "should_stand": should, "source": source})


# facts
add("reader", "062", "share two words", "By the parsed text only one word stands in both verses: G5293 (being subject). 10:17 has the noun for joy, G5479, and 10:20 has the verb to rejoice, G5463, twice. They are related words, not one word. Both editions agree.", "Say that the two verses share one word, G5293, and that the joy of 10:17 (G5479) comes back in the related verb of 10:20 (G5463). Keep the tier MEASURED for what was counted. The boundary does not change.", source="review")
add("places", "005", "not again before 1:57", "Elizabeth's name, G1665, stands at 1:40 as well, inside the unit, and twice at 1:41; then not before 1:57.", "Name 1:40 and 1:41 as the places in this unit, and keep \"not again before 1:57\". The conclusion does not change.")
add("places", "077", "but the unknown hour (G5610) belongs to both", "The word for hour, G5610, stands at 12:39 and 12:40. 12:38 has the watch of the night, not the hour.", "Say what each side has: the watch at 12:38, the hour at 12:39 and 12:40. Then say whether the idea of an unknown time still ties the two sides, as an inference without the word's number.")
add("places", "077", "the shared unknown hour ties them", "As above: the word for hour does not stand on the servants' side.", "Say \"the unknown time\" or name the two words, so that the sentence does not claim one shared word.")
add("editions", "050", "at 9:5 on the dust", "The four SBLGNT signs in 9:5 stand on the particle ἂν, the verb of receiving, the demonstrative and the verb of shaking off. None stands on the noun for dust.", "Say on which words the signs of 9:5 stand. Read them in Luke_sbl.txt first.", source="review")
add("wording", "106", "“He took the twelve aside” (WEB)", "\"Aside\" is the WEB's word. RP and SBLGNT have Παραλαβὼν δὲ τοὺς δώδεκα at 18:31, and no word for aside. At 9:10 Luke has κατ’ ἰδίαν for that.", "Say that Jesus takes the Twelve to himself, and that \"aside\" is the WEB's word. The argument about the narrower audience stands.", source="review")
add("wording", "106", "the edge rests on the taking aside", "As above.", "Say \"the taking of the Twelve\".")
add("wording", "106", "RP pilcrow 18:31 where the Twelve are drawn aside", "As above.", "Say \"where he takes the Twelve\".", kind="form")
add("wording", "148", "is parsed at 24:50, 24:51 and 24:53", "The verb G2127 also stands at 24:30, outside this unit. The three places are those of the unit.", "Say \"in this unit\".", kind="form", source="review")
add("wording", "038", "The form changes as well, from maxim to reproach", "A reproachful question with Τί δὲ already stands at 6:41, inside the unit before.", "Say that the form changes from the maxim of 6:45 to the reproach of 6:46, and that a like question stands at 6:41, so that the change is local.", source="review")
add("wording", "144", "the undivided story has 23 verses", "Length is no evidence for or against a seam here.", "Drop the sentence, unless the row uses it to answer a size rule of the strategy. If it does, say so in the sentence.", kind="form", source="review")
add("wording", "132", "ἰδοὺ ὄχλος (SBLGNT)", "RP is the primary text and has the same two words, with a comma.", "Quote RP, with its reference.", kind="form", source="review")
add("wording", "138", "so I argue nothing from it", "The row speaks in the first person.", "Say \"so nothing is argued from it\".", kind="form", source="review")
items.append({"n": 0, "rows": [R["118"]["decision_id"]], "kind": "form", "finding": "reader", "fields": ["strong_or_hebrew_tags_used"], "wrong": "strong_or_hebrew_tags_used: names G0308, which no sentence of the row uses.", "evidence": "By script, G0308 stands in no other field of the row. The word stands at 21:1, outside the unit.", "should_stand": "Take G0308 out of the list.", "source": "review"})
if "G0308" not in R["118"]["strong_or_hebrew_tags_used"] or "G0308" in json.dumps({k: v for k, v in R["118"].items() if k != "strong_or_hebrew_tags_used"}): sys.exit("REFUSED: 118")
# 009: the rival is missing, so there is no sentence to copy
if re.search(r"2:7/2:8", R["009"]["strongest_rejected_alternative"]): sys.exit("REFUSED: 009 already names the rival")
items.append({"n": 0, "rows": [R["009"]["decision_id"]], "kind": "fact", "finding": "rival", "fields": ["strongest_rejected_alternative"], "wrong": "strongest_rejected_alternative does not weigh the rival with no seam at 2:7/2:8, that is 2:1-20 as one unit.",
              "evidence": "At 2:8 the shepherds are in the same country (WEB), and the manger of 2:12 and 2:16 is the manger of 2:7.", "should_stand": "Weigh that rival: its best case from these verses, and why the seam still stands. Keep the rival already there. If the text does not support the seam, answer not_done and say why.", "source": "review"})
# found by the judge of 21:10-21:36
add("ruling", "121", "It ends on two promises, that", "21:18 is a promise (οὐ μὴ ἀπόληται). At 21:19 the verb is κτήσασθε in RP and in SBLGNT, which marks a variant at the word. It is an aorist imperative, a command. Only the WEB words it as a promise.", "Say that the unit ends on a promise (21:18) and a command to endure (21:19), which the WEB renders as a promise. Correct every sentence and label of the row that calls 21:19 a promise. The verse still closes the sayings on arrest, and the boundary does not change.", fields=["boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "observed_substrate_signals", "device_notes"])
add("ruling", "122", "The persecution sayings come to rest on a promise", "As for the row before: the RP words quoted from 21:19 open a command, and the future is the WEB's wording. Also, inside the speech that the narrator opens at 21:10, the verb G1448 stands only at 21:20 and 21:28, but it stands at 21:8 too.", "Say that the persecution sayings come to rest on a promise and a command to endure. Correct every sentence and label of the row that calls 21:19 or the close a promise only. Where the row says that one verb frames 21:20-28, say within which stretch, and name 21:8. The boundary and its confidence do not change.", fields=["boundary_rationale", "boundary_evidence_refs"])
add("places", "077", "repeats the point about the hour", "The word for hour is not in 12:35-38, so the thief does not repeat it.", "Say \"the point about the unknown time\", or name what each side has.")
# R40, applied by R41: cut the attribution, keep the question, name no church, teacher or tradition
E = "The sentence says what a church, a tradition or a group of readers holds, and no saved, named source stands behind it."; NO = " Name no church, teacher, tradition or group. Adopt no reading, and rest no edge on it. Give the statement about the dispute the tier it has: ASSUMED, unless a saved source says it. Check each textual fact in both editions first."
add("R40", "004", "'full of grace'", E, "Say that the greeting of 1:28 is rendered in two ways, \"full of grace\" and \"highly favored one\", and give the textual reason: the word is one perfect passive participle of the verb for showing favor, and 1:30 says that Mary has found favor with God." + NO)
add("R40", "006", "a place of Marian veneration", E, "Say that it is disputed how far the line of 1:48 reaches, and give the text: all generations will call her blessed, and the reason given is that God looked at her and did great things for her (1:48-49)." + NO)
add("R40", "009", "in connection with Marian veneration", E, "Say that it is disputed what \"firstborn\" at 2:7 implies about later children, and give the text: the word speaks of the first birth, 2:23 uses the law of the one who opens the womb, and 2:7 says nothing of later births." + NO)
add("R40", "095", "Churches differ over what 16:18 means", E, "Say that the reach of 16:18 for divorce and remarriage is disputed, and give the text: the saying names both cases, with \"everyone\" and with no exception." + NO)
add("R40", "096", "Traditions differ on whether 16:22-26", E, "Say that it is disputed whether 16:22-26 describes the state of the dead or serves the story's point, and give the text: the rich man is in Hades at 16:23, and the story never calls itself a parable." + NO)
add("R40", "103", "have drawn different teachings on justification", E, "Say that it is disputed what \"justified\" at 18:14 means, and give the text: a perfect passive participle, said of the one who asked for mercy, and followed by the saying on being humbled and exalted." + NO)
add("R40", "104", "Some churches appeal to these verses", E, "Say that it is disputed whether 18:15-17 bears on baptizing infants, and give the text: infants are brought so that he may touch them, and these verses do not speak of baptism." + NO)
add("R40", "140", "argued between Christian readers", E, "Say that it is disputed whether the pause at 23:43 falls before or after the word for today, and give the textual reason: the word for today can go with the verb of saying before it or with the verb of being after it, and say where RP and SBLGNT print the comma." + NO, source="review")
add("R40", "148", "Christian tradition reads the words at 24:51", E, "Say what 24:51 says in each edition: he parted from them and was carried up into heaven. Say that whether this is the event of Acts 1 or an earlier parting is disputed." + NO)
# sources
add("source", "006", "gives the song to Elizabeth", "The sentence names no source for its REPORTED tier, and none is saved.", "Give the tier it has: ASSUMED.")
for d, a in (("020", "imperfect teaching at 4:15"), ("024", "matching genitive time phrases"), ("036", "second person plural commands from 6:27"), ("044", "imperfects of travelling and serving"), ("046", "The family comes with a plural verb"), ("048", "return verb at 8:37"), ("048", "At 8:31 the begging is singular"), ("054", "the earlier question, with an aorist"), ("097", "word family of stumbling"), ("129", "plural and then singular address")):
    add("source", d, a, "The tier word REPORTED stands alone. The statement comes from the project's parsed text.", "Check the statement in the parsed text and name that source beside the tier word, in the form this row or its neighbours already use.", kind="form")
# sets found by script
for w in ("5", "6", "7", "9", "10", "12", "13", "14", "15", "16", "17", "18", "19"):
    d = next(k for k, r in R.items() if r["writer_decision_id"] == "W03-" + w); a = ends(R[d])[0]; p = order[order.index(a) - 1]; t = R[d]["boundary_rationale"]; tk = lambda s: re.findall(r"\w+", s.lower()); have = " ".join(tk(t))  # noqa: E731
    hit = [k for k in ("rp", "sbl", "web") for q in [tk(W[k].get(p, ""))] for i in range(len(q) - 2) if " ".join(q[i:i + 3]) in have]
    if hit: print("note: %s already quotes three words of %d:%d" % (d, *p)); continue
    items.append({"n": 0, "rows": [R[d]["decision_id"]], "kind": "form", "finding": "set 1", "fields": ["boundary_rationale"], "wrong": "boundary_rationale describes %d:%d, the verse before the unit, and quotes no words of it." % p, "evidence": "By script, no three words of %d:%d in RP, SBLGNT or WEB stand in the field." % p,
                  "should_stand": "Quote the closing words of %d:%d that the reason rests on, spliced from the RP or WEB, with the reference and tier in this row's own form. The reasons themselves stay." % p, "source": "orchestrator"})
for d in ("001", "002", "004", "005", "006", "007", "008"):
    A = [x for x in ("SBLGNT sign verses in the span", "WEB has paragraph starts at") if any(x in q for _, q in sents(d))]
    add("set 2", d, A, "The sentence opens with the same stock words as in the neighbouring rows and lists numbers that are tied to nothing.", "Say in this passage's own words what stands at the marks that matter here. Keep every verse number that you keep true, and change no fact.", kind="form")
for d, r in R.items():
    if "World English Bible" not in json.dumps(r, ensure_ascii=False):
        add("set 3", d, "Greek witnesses: Robinson-Pierpont", "The row quotes the World English Bible and carries no credit line for it.", "Add after the line on the Greek witnesses, as rows 009 and later have it: \"World English Bible (WEB); its attribution terms travel with any quotation.\"", kind="form", wrong="device_notes: the credit line for the World English Bible is missing.")
for d, r in R.items():
    if r["wj_or_red_letter_considered"] is True:
        items.append({"n": 0, "rows": [r["decision_id"]], "kind": "form", "finding": "set 4", "fields": ["wj_or_red_letter_considered"], "wrong": "wj_or_red_letter_considered: true", "evidence": "No words-of-Jesus layer is staged for Luke, so none was weighed. The other rows say false.", "should_stand": "false. Change no sentence for this item.", "source": "orchestrator"})
b = json.loads(Path(bnd_p).read_text(encoding="utf-8")) if bnd_p != "NONE" else []; items = b + items; gone = {x for i in b for x in i["rows"]}
items = [i for i in items if i in b or not (set(i["rows"]) & gone)]; items.sort(key=lambda i: (i["rows"][0], i["kind"] != "boundary"))
for n, i in enumerate(items, 1): i["n"] = n
o = {"schema": "m8_luke_fix_list.v1", "book": "Luke", "rows_sha256": sha(raw), "review": {"file": Path(rev_p).name, "sha256": sha(Path(rev_p).read_bytes())}, "items": items}; from collections import Counter  # noqa: E402
print(json.dumps({"items": len(items), "rows": len({x for i in items for x in i["rows"]}), "by_finding": Counter(i["finding"] for i in items), "by_kind": Counter(i["kind"] for i in items)}))
if "--dry" not in sys.argv:
    with open(out_p, "xb") as fh: fh.write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
