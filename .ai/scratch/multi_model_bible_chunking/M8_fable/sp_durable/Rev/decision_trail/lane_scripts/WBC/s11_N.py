"""Class N: build dec_N.json from the measured position of the verse each near/far sentence speaks of, and sweep every other near/far use."""
import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = os.path.dirname(os.path.abspath(__file__))
rows = {}
for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().splitlines():
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = r
ci = json.load(open(os.path.join(WORK, "class_ids.v1.json"), encoding="utf-8"))
order = [l.split("\t", 1)[0] for l in open(os.path.join(SP, "Rev", "Rev_rp.txt"), encoding="utf-8").read().splitlines() if "\t" in l]
idx = {v: i for i, v in enumerate(order)}
def vi(cv):
    c, v = cv.split(":"); return idx.get("Rev.%s.%s" % (c, v))
def span(r):
    a, b = r["span"].split("-"); return idx[a], idx[b]
# 1. tags: is every onset:near ref the row's first verse and onset:far the verse before? close likewise
tag_bad = 0; tag_n = 0
for d, r in rows.items():
    ia, ib = span(r)
    for e in r["boundary_evidence_refs"]:
        m = re.match(r"^(?:rp|sbl|web):(Rev\.\d+\.\d+)\S* \[WARRANT-(onset|close):(near|far)\]", e)
        if not m or m.group(1) not in idx: continue
        tag_n += 1; p = idx[m.group(1)]
        inside = ia <= p <= ib
        if (m.group(3) == "near") != inside: tag_bad += 1
print("onset/close near/far tags checked", tag_n, "| tags where near is not inside the row or far is not outside it:", tag_bad)
# 2. the listed sentences
swap = {}; agree = 0; undecided = []
for i, c in ci.items():
    if i[0] != "N": continue
    s = c["sentence"]; r = rows[c["row_id"]]; ia, ib = span(r)
    m = re.search(r"(near|far) side", s)
    if not m: undecided.append(i); continue
    side = m.group(1)
    rest = s[m.end():]
    seam = re.match(r" of (\d+:\d+)/(\d+:\d+)", rest)
    refs = re.findall(r"rp:Rev\.(\d+)\.(\d+)", rest)
    plain = re.findall(r"(?<![\d:/])(\d+:\d+)(?![\d/])", rest[seam.end():] if seam else rest)
    cand = plain[0] if plain else (refs[0][0] + ":" + refs[0][1] if refs else None)
    if "no far side" in s.lower() or cand is None or vi(cand) is None: undecided.append(i); continue
    inside = ia <= vi(cand) <= ib
    if (side == "near") == inside: agree += 1
    else:
        other = "far" if side == "near" else "near"
        old = s[max(0, m.start() - 0):m.end()]
        # widen old leftwards to the sentence head so it is exact and unique
        head = s[:m.end()]
        swap[i] = {"ops": [[head, head[:m.start()] + other + " side"]], "verse": cand}
print("class N sentences", sum(1 for i in ci if i[0] == "N"), "| agree with the tags", agree, "| reversed", len(swap), "| not decidable by script", undecided)
print("reversed ids:", " ".join("%s(%s)" % (i, rows[ci[i]["row_id"]]["writer_part"]) for i in swap))
# 3. every other near/far use in the free text, outside the listed sentences
listed = {(c["row_id"], c["sentence"]) for i, c in ci.items() if i[0] == "N"}
other_uses = 0; odd = []
for d, r in rows.items():
    ia, ib = span(r)
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for s in re.split(r"(?<=[.)])\s+(?=[A-Z0-9\u201c])|\n", r[f]):
            if (d, s.strip()) in listed: continue
            for m in re.finditer(r"(near|far) (side|face)", s):
                other_uses += 1
                rest = s[m.end():]
                seam = re.match(r" of (\d+:\d+)/(\d+:\d+)", rest)
                plain = re.findall(r"(?<![\d:/])(\d+:\d+)(?![\d/])", rest[seam.end():] if seam else rest)
                if not plain or vi(plain[0]) is None: continue
                inside = ia <= vi(plain[0]) <= ib
                if (m.group(1) == "near") != inside: odd.append((d, f[:2], m.group(0), plain[0], re.sub(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f]+", "~", s)[:110]))
print("other near/far uses", other_uses, "| where the next verse named is on the other side:", len(odd))
for o in odd[:14]: print("  ", o)
dec = {"class": "N",
 "rule": "Near side means the row's own side of a seam, its first verse at the onset and its last verse at the close; far side means the neighbouring row's side, the verse before the onset and the verse after the close. The prose uses the two words as the evidence tags do, so a sentence that uses them the other way round has the two words swapped.",
 "why": "The evidence tags fix the meaning: measured over all 95 rows, every onset or close tag marked near sits on a verse inside its row and every one marked far on a verse outside it. Most of the prose follows the tags. The eleven rows of 6:1-8:5 write their two onset sentences the other way, calling the verse before the row the near side and the row's own first verse the far side (they count from the earlier text), while their close sentences follow the tags; three rows in chapters 18 and 19 do the same once each. A reader who lays the prose beside the tags in those rows finds the same verse called near in one place and far in the other. A trail note alone would leave that contradiction inside the rows, and the swap changes one word per sentence, so the prose is changed and the note records the meaning.",
 "tested_on": ["N001", "N004", "N016", "N034", "N037", "N038", "N059", "N090", "N091", "N120"],
 "what_would_change_it": "Nothing in the bytes: the tags are uniform. If a later strategy defined near and far by text order (earlier and later side of a seam), the tags of every row's onset would have to change instead, which is the larger change.",
 "swap_edits": {i: {"ops": v["ops"]} for i, v in swap.items()}}
open(os.path.join(WORK, "dec_N.json"), "w", encoding="utf-8", newline="\n").write(json.dumps(dec, ensure_ascii=False, indent=1))
print("sample op:", [(v["ops"][0][0][:60], v["ops"][0][1][:60]) for i, v in list(swap.items())[:2] + list(swap.items())[-1:]])
