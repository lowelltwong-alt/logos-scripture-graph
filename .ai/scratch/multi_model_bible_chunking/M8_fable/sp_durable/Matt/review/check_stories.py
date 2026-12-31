"""Check the hand-written trail stories of Matthew. RED: form, length, labels, Greek or quotation marks, a verse the facts do not name, a church or group, a reason or a story used twice.
Every sentence of all four fields names, in "sources", the ids of the facts it rests on. RED too: a sentence without a source or with an unknown one; a person named and not cited; "before" without a first
judgement cited, or "after reading" without a later one; a question said to be sent on that is not cited; a doubt on record that the story or still_open leaves out; "nothing is open" where the confidence is held down or a question was sent on.
LISTED: a number, a strong word or a reader's reason that the cited facts may not bear out; and a sentence about a reader, the judge or the confirm reader that their records may not bear out, for reading by hand.
usage: check_stories.py IDS.json STORY.json [STORY.json ...]   (exit 0 when the form is GREEN)"""
import json, re, sys
from pathlib import Path
F = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); D, red, lst = {}, [], []
for p in sys.argv[2:]:
    for i, e in json.loads(Path(p).read_text(encoding="utf-8")).items():
        if i in D: red.append((i, "written twice"))
        D[i] = e
LAB = re.compile(r"\bM8-|\b[PWT]\d+(?:-\d+)?\b|\b(?:OW|E|R|RT|HD)-?\d+\b|\bG\d{4}\b|\b(?:MEASURED|EXTRACTED|INFERRED|REPORTED|ASSUMED)\b|\b(?:lane|tier|packet|sitting|row|rows|pilcrow|grader|orchestrat\w+|fix pass|fix list)\b|\bparent (?:section|unit|row)", re.I)
GRP = re.compile(r"\b(?:Roman|Catholic\w*|Protestant\w*|Lutheran\w*|Reformed|Reformers|Anabaptist\w*|Calvin\w*|Arminian\w*|Luther|Marian|Adventist\w*|Pentecostal\w*|Baptists?\b(?! )|Jesuit\w*|Anglican\w*|papal|[Cc]hurch (?:holds?|teaches|reads?|fathers?)|[Cc]hurches|traditions?|Augustine|Chrysostom|Origen|Jerome|scholars?|commentators?|interpreters?|(?:[Ss]ome|[Mm]any|[Mm]ost|[Oo]ther) (?:readers|Christians|people hold))\b")
BIG = re.compile(r"[Ͱ-Ͽἀ-῿“”\"«»]"); norm = lambda s: " ".join(re.findall(r"[a-z]+", s.lower())); seen, runs = {}, {}  # noqa: E731
SP = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]  # noqa: E731
NUM = dict(zip("two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split(), range(2, 21)))
PER = (("the Sonnet reader", r"Sonnet reader", "S"), ("the Fable reader", r"Fable reader", "F"), ("the judge", r"\b[Tt]he judge\b", "J"), ("the confirm reader", r"[Cc]onfirm reader", "C"), ("the writer", r"\b[Tt]he (?:writer|first draft)\b", "WN"), ("both readers", r"\b(?:[Bb]oth|[Tt]wo|[Nn]either)(?: blind)? readers?\b|\b[Bb]oth of them\b|\b[Nn]either of (?:them|the two)\b", "SF"))
DOUBT = re.compile(r"\bunsure\b|\bnot sure\b|\buncertain\b|either way|\bin doubt\b"); NOTH = re.compile(r"nothing (?:is|was|has been)?\s*(?:left )?open", re.I)
def sources(i, e, f):
    s0 = e["sources"] if isinstance(e["sources"], dict) else {}; X, D0 = f["facts"], f["doubt"]
    for fld in ("reason", "story", "would_change_it", "still_open"):
        sn = SP(e[fld]); sr = s0.get(fld); free = fld == "would_change_it" and e[fld].strip() == "UNAVAILABLE" or fld == "still_open" and NOTH.search(e[fld]) and len(sn) == 1
        if free: continue
        if not isinstance(sr, list) or len(sr) != len(sn): red.append((i, "%s has %d sentences and %s source lists" % (fld, len(sn), len(sr) if isinstance(sr, list) else "no"))); continue
        for s, q in zip(sn, sr):
            if not isinstance(q, list) or not q or [x for x in q if x not in X]: red.append((i, "%s: a sentence with no source, or an unknown one: %s %r" % (fld, q, s[:70]))); continue
            hd = {x[0] for x in q}
            if any("from the judge" in (X[x].get("text", "") if isinstance(X[x], dict) else str(X[x])) for x in q): hd |= {"J"}  # a question the judge itself sent on names it
            for nm, rx, c in PER:
                if re.search(rx, s) and (not set(c) & hd if nm != "both readers" else not {"S", "F"} <= hd): red.append((i, "%s names %s and cites %s: %r" % (fld, nm, ",".join(q), s[:80])))
            who = [c for nm, rx, c in PER[:2] + PER[3:4] if re.search(rx, s)] + (["S", "F"] if re.search(PER[5][1], s) else [])
            if who and re.search(r"\bbefore (?:it|they|either|seeing|being|reading|any)\b|\bat first\b|\bunaided\b|\bfor (?:it|them)sel", s, re.I) and not any(x[1:] == "1" and x[0] in who for x in q): red.append((i, "%s speaks of a first judgement and cites %s: %r" % (fld, ",".join(q), s[:80])))
            if who and re.search(r"\bafter (?:reading|it (?:had )?read|they (?:had )?read|seeing|it saw)\b|\bhaving read\b|\bonce (?:it|they) had read\b", s, re.I) and not any(x[1:] == "2" and x[0] in who for x in q): red.append((i, "%s speaks of a later judgement and cites %s: %r" % (fld, ",".join(q), s[:80])))
            if re.search(r"end review|sent on|final review|end of the campaign", s, re.I) and not {"S3", "F3", "Q"} & set(q): red.append((i, "%s says a question was sent on and cites %s: %r" % (fld, ",".join(q), s[:80])))
            body = " ".join(X[x]["text"] for x in q); P = []; b0 = re.sub(r"\d+:\d+(?:-\d+(?::\d+)?)?", " ", s)
            for w in re.findall(r"\b(?:%s|\d+)\b" % "|".join(NUM), b0, re.I):
                n = NUM.get(w.lower(), w); 
                if not re.search(r"(?<![\d:])(?:%s|%s)(?![\d:])" % (n, w), body, re.I) and not re.search(r"\b%s (?:blind )?readers" % w, s): P.append("the cited facts do not hold the number %s" % w)
            P += ["a strong word: %s" % w for w in re.findall(r"\b(?:only|never|always|throughout|nowhere|every|all|firm\w*|most|least|strongest|weakest|hardest|silen\w+|ended there)\b", s, re.I) if not re.search(r"\b%s\b" % w, body, re.I)]
            if re.search(r"\b(?:because|since|so that)\b", s, re.I): P += ["%s reader wrote no note; its reason can only be the rival it named" % {"S": "the Sonnet", "F": "the Fable", "C": "the confirm"}[c] for c in dict.fromkeys(who) if c + "2" in X and not X[c + "2"]["note"]]
            if P: lst.append((i, sorted(set(P)), s, " ".join("[%s] %s" % (x, X[x]["text"][:260]) for x in q)))
    held = D0["confidence_below_high"] or D0["sent_on"]
    if held and NOTH.search(e["still_open"]): red.append((i, "still_open says that nothing is open, but %s" % ("the confidence is held down" if D0["confidence_below_high"] else "a question was sent on")))
    if not held and not NOTH.search(e["still_open"]): lst.append((i, ["the confidence is high and no question was sent on"], e["still_open"], "doubts: %s" % D0))
    if D0["sent_on"] and not {"S3", "F3", "Q"} & {x for q in s0.get("still_open") or [] for x in q}: red.append((i, "still_open leaves out the question that was sent on (%s)" % ", ".join(D0["sent_on"])))
    for w, v in D0["unsure_at_an_edge"].items():
        if v and not any(DOUBT.search(s) and (W[w] in s or re.search(PER[5][1], s)) for s in SP(e["story"])): red.append((i, "the story does not tell that the %s was unsure at %s" % (W[w], ", ".join(v))))
W = {"RS": "Sonnet reader", "RF": "Fable reader"}; g = lambda s: tuple(map(int, s.split(":")))  # noqa: E731
for i, e in D.items():
    if i not in F: red.append((i, "is not in this share")); continue
    f = F[i]
    if set(e) != {"reason", "story", "would_change_it", "still_open", "sources"} or not all(isinstance(e[x], str) and e[x].strip() for x in ("reason", "story", "would_change_it", "still_open")): red.append((i, "fields")); continue
    sources(i, e, f); al = " ".join(e[x] for x in ("reason", "story", "would_change_it", "still_open")).replace("UNAVAILABLE", ""); n = len(re.findall(r"[.?!][’)]*(?=\s|$)", e["story"])); lo, hi = (1, 8) if f["length"].startswith("1") else (4, 8)
    if not lo <= n <= hi: red.append((i, "the story has %d sentences, not %d to %d" % (n, lo, hi)))
    if len(re.findall(r"[^\W\d_]+", e["reason"])) < 12 or not re.search(r"\d+:\d+", e["reason"]): red.append((i, "the reason has under 12 words or names no verse"))
    for nm, rx in (("label", LAB), ("a church or group", GRP), ("Greek or a quotation mark", BIG)):
        if rx.search(al): red.append((i, "%s: %r" % (nm, rx.search(al)[0])))
    a0, b0 = (re.findall(r"\d+:\d+", f["span"]) * 2)[:2]
    for v in set(re.findall(r"\d+:\d+", al)) - set(f["refs"]):
        if not g(a0) <= g(v) <= g(b0): red.append((i, "names %s, which the facts do not" % v))
    for x in ("reason", "story"):
        if seen.setdefault((x, norm(e[x])), i) != i: red.append((i, "same %s as %s" % (x, seen[(x, norm(e[x]))])))
        w = norm(e[x]).split()
        for q in range(len(w) - 9): runs.setdefault(" ".join(w[q:q + 10]), set()).add(i)
    r = f["readers"]; own_f = {w: r[w]["drew_front"] for w in W}; own_b = {w: r[w]["drew_back"] for w in W}
    for s in re.split(r"(?<=[.?!])\s+", e["story"]):
        P = []; two = re.search(r"\b[Bb]oth (?:blind )?readers\b|\b[Tt]he two readers\b", s); no = re.search(r"\b[Nn]either (?:blind )?(?:reader|of them|had)\b|no reader", s); who = [w for w in W if W[w] in s] or (["RS", "RF"] if two else [])
        cl = lambda w, x: x not in r[w]["closeness"]  # noqa: E731
        for ph, x in ((r"very close", "very close"), (r"\b(?:called|call|calls|judged) (?:the passage|the boundary|it|the edges|them|this) clear", "clear"), (r"\b(?:called|call|calls|judged) (?:the passage|the boundary|it|the edges|them|this) close\b", "close")):
            if re.search(ph, s) and not no: P += ["%s says %s" % (W[w], "/".join(r[w]["closeness"])) for w in who if cl(w, x)]
        if re.search(r"\bunsure\b", s): P += ["%s has nothing unsure here" % W[w] for w in who if not r[w]["unsure"]]
        if no and re.search(r"dr[ae]wn?|divided|cut", s) and (own_f["RS"] and own_b["RS"] or own_f["RF"] and own_b["RF"]): P.append("a reader did draw both edges")
        same = re.search(r"dr[ae]w\w* (?:the same|this|exactly this|both edges|the passage as)|divided (?:it |here )?(?:the same|exactly)|same (?:passage|edges|division)", s)
        if same and not no: P += ["%s first read %s" % (W[w], " | ".join(dict.fromkeys(r[w]["first"]))) for w in who if not (own_f[w] and own_b[w])]
        if re.search(r"\b(?:joined|ran|kept|read|divided|cut|split|broke|ended)\b.*\b(?:first|before)\b|\bfirst (?:read|had|took|ran|divided|ended|kept|joined|made|cut|split)|at first", s) and not same and not no: P += ["%s drew both edges at first" % W[w] for w in who if own_f[w] and own_b[w] and not f["moved"]]
        if re.search(r"\bthe judge\b", s, re.I) and not f["judged"]: P.append("no judge ruled here")
        if re.search(r"confirm reader", s, re.I) and not f["confirm"]: P.append("no confirm reader is named in the facts")
        if P: lst.append((i, sorted(set(P)), s, "front %s RS %s RF %s | next %s RS %s RF %s | unsure RS %s RF %s | first RS %s RF %s | %s / %s" % (a0, own_f["RS"], own_f["RF"], f["next"], own_b["RS"], own_b["RF"], r["RS"]["unsure"], r["RF"]["unsure"], r["RS"]["first"], r["RF"]["first"], r["RS"]["closeness"], r["RF"]["closeness"])))
rep = sorted(((len(v), k, sorted(v)) for k, v in runs.items() if len(v) > 3), reverse=True)
if rep: red.append(("*", "the same ten words stand in %d stories or reasons (%s): %r" % (rep[0][0], ", ".join(rep[0][2][:8]), rep[0][1])))
print("FORM", "RED" if red else "GREEN", "| written %d of %d | missing %s" % (len(set(D) & set(F)), len(F), sorted(set(F) - set(D))[:80])); [print("  RED", *x) for x in red[:60]]
print("LISTED for reading:", len(lst)); [print(" ", a, b, "\n     ", c, "\n     ", d) for a, b, c, d in lst[:80]]
sys.exit(1 if red or set(F) - set(D) else 0)
