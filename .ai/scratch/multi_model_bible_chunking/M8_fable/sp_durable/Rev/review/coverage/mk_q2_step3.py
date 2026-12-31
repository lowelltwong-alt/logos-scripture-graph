"""mk_q2_step3.py: the third, short step for the judge of Q2: the two lexicon entries behind its own open doubt at 19:5, nothing leaning either way. Also prints what the allusion readers said at 19:5."""
import json, re, unicodedata
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"); H = Path(__file__).resolve().parent; LX = SP.parents[1] / "lexical_substrate/C_greek_lexicons"
for x in ("A", "B"):
    d = json.load(open(SP / ("review/landed/lens_L3_%s.json" % x), encoding="utf-8"))
    def w(o, p=""):
        if isinstance(o, dict): [w(v, p + "/" + k) for k, v in o.items()]
        elif isinstance(o, list): [w(v, p) for v in o]
        elif isinstance(o, str) and re.search(r"19[:.]5\b|19[:.]1-19[:.][48]|allelu|hallelu", o, re.I): print("L3", x, p, o[:260])
    w(d)
clean = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()
E = {re.match(r"G0*(\d+)", l)[1]: clean(l.split("\t")[-1]) for l in next(LX.glob("TBESG*")).open(encoding="utf-8", errors="replace") if re.match(r"G0*(?:239|134)\b", l)}
b = lambda z: "".join(c for c in unicodedata.normalize("NFD", z.lower()) if not unicodedata.combining(c))
T = {w: dict(l.rstrip("\n").split("\t", 1) for l in (SP / ("Rev_%s.txt" % w)).open(encoding="utf-8") if l.startswith("Rev.")) for w in ("rp", "sbl")}; V = list(T["rp"]); f = lambda v: v[4:].replace(".", ":")
A = {w: [v for v in T[w] if re.search(r"\bαμην\b", b(T[w][v]))] for w in T}; both = [v for v in V if v in A["rp"] and v in A["sbl"]]; only = {w: [v for v in A[w] if v not in both] for w in A}
print("amen both", list(map(f, both)), "one edition only", {w: list(map(f, x)) for w, x in only.items()})
show = lambda v: ["%s %s  %s" % (n, f(v), T[w].get(v, "(no such verse)")) for w, n in (("rp", "RP"), ("sbl", "SBLGNT"))]
after = [V[V.index(v) + 1] for v in both if V.index(v) + 1 < len(V)]; rponly = [V[V.index(v) + 1] for v in only["rp"] if V.index(v) + 1 < len(V)]
title = [v for v in both if v == "Rev.3.14"]; after = [v for v in after if V[V.index(v) - 1] not in title]; rponly = [v for v in rponly if v not in after]
o = ["# Step 3 on Q2: the word at 19:5, and the second sentence of your rule", "", "## A. The word at 19:5", "", "In your follow-up you wrote that the command at 19:5 may be the Greek counterpart of the acclamation word around it, from memory, and that no lexical source for part 8 was pinned to you. The campaign holds two Greek lexicons. This is what they say (REPORTED).", "",
     "- The acclamation word of 19:1, 19:3, 19:4 and 19:6 (TBESG, G239, after Abbott-Smith): " + E["239"][:330], "- The verb that 19:5 commands with (TBESG, G134, after Abbott-Smith): " + E["134"][:420], "", "The verses again:", ""] + sum([show(v) for v in ("Rev.19.4", "Rev.19.5", "Rev.19.6")], [])
o += ["", "In the Greek Old Testament the verb of 19:5 stands chiefly for two Hebrew verbs, and one of them is the verb inside the acclamation word. Neither lexicon says that 19:5 answers 19:4, nor that it does not.", "", "Say:", "", "1. Whether 19:5 is a summons, an answer, or both, and why.", "2. Whether the seam 19:4/19:5 stands, with its confidence, or the one-row rival 19:1-19:8 is the better reading. Neither is preferred here.",
      "3. Whether the rows 19:1-19:4 and 19:5-19:8 should state this link beside the rival. If so, give the exact correction, with the tier REPORTED for what the lexicon says and INFERRED for what you draw from it.", "", "## B. The second sentence of your rule", "",
      "The sentence: \"Words that answer nothing, a summons by a new voice or a speech turned to the seer, coming after an amen has closed the exchange, are not answers: this rule does not hold them in the row, and whether they open one is decided by the speech-end signals of section 8 rule 6 and the hymn-row sentence of line 229.\"", "",
      "You wrote it when both edges it serves, 7:12/7:13 and 19:4/19:5, were known to you, and you said that you cannot show you were not steered.", "",
      "The word amen stands in both editions at %s (at 3:14 as a name), and in RP alone at %s. These verses follow an amen of both editions, apart from 7:13 and 19:5:" % (", ".join(map(f, both)), ", ".join(map(f, only["rp"]))), ""]
o += sum([show(v) for v in after if f(v) not in ("7:13", "19:5")], []) + ["", "These follow an amen that only RP prints:", ""] + sum([show(v) for v in rponly], []) + ["", "And the amen verses themselves, where you have not yet had them:", ""] + sum([show(v) for v in both if f(v) in ("1:6", "1:7", "22:20")], [])
o += ["", "4. Say what the sentence says at each of these places: not an answer, an answer, or not reached, with the reason from the words. Write it to work\\followup_step3.json before you open followup_4_edges.md, which says where the draft opens a row.", "5. Then say whether the sentence holds as a rule, or whether 7:12/7:13 and 19:4/19:5 should each rest on their own reasons, without it. Neither is preferred here.", ""]
(H.parent / "lane_WBQ1/followup_3_word.md").write_text("\n".join(o), encoding="utf-8", newline="\n"); B = {json.loads(l)["span"].split("-")[0] for l in (H / "draft_book.jsonl").open(encoding="utf-8")}
q = ["# Step 4: where the draft opens a row at those places", ""] + ["- %s: %s" % (f(v), "opens a row" if v in B else "does not open a row") for v in sorted(set(after + rponly), key=V.index)] + ["", "7:13 and 19:5 are listed with the others for completeness. Compare, and then answer question 5.", ""]
(H.parent / "lane_WBQ1/followup_4_edges.md").write_text("\n".join(q), encoding="utf-8", newline="\n"); print(sum(map(len, o)), "characters; longest line", max(map(len, o))); print("\n".join(q)); print("\n".join(o[22:]))
