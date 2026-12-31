"""Packets for the second judging of Romans parts 2, 4 and 5, and for the second whole-book judging. Prepared only; nothing is launched by this file.
Stage A  bare text of a window that is wider than the part, and the general rules; no place is named. The judge divides it and saves that.
Stage B  the final passages, their neighbours, edition marks, every finding with its notes, the plan's rules. The judge rules and saves that.
Stage C  the earlier ruling. The judge explains every difference.
Stages D and E, part 2 only: when its own part is finished, five findings on part 3 with their passages; then what was ruled on them earlier.
For the whole-book judge: stage B its material, stage C a table of words at one place (opened after its ruling is saved), stage D the earlier ruling.
Every file is small enough to be read in one call; every line is short enough not to be cut. usage: build_judge2_packets.py OUTDIR [--w2 F --w4 F --w5 F]
(the three options give the new rulings for the whole-book packet; without them the earlier rulings stand in, to measure the size)"""
import json, re, sys, hashlib
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rom"
H = lambda b: hashlib.sha256(b).hexdigest(); J = lambda p: json.loads((R / p).read_text(encoding="utf-8"))
tok = lambda s: sum(1 for c in s if ord(c) > 127) + sum(1 for c in s if ord(c) < 128) / 3.0        # cautious estimate of tokens
CAP = 10500; WIDTH = 1200          # the reading tool refuses more than 25000 of its own tokens a call and counted 1.7 to 1.9 for each of these (measured)
fin = [json.loads(l) for l in (R / "rows_v1_final.jsonl").read_text(encoding="utf-8").splitlines()]; ORDER = [r["decision_id"] for r in fin]
RP = dict(l.split("\t", 1) for l in (R / "Rom_rp.txt").read_text(encoding="utf-8").splitlines() if "\t" in l); SBL = dict(l.split("\t", 1) for l in (R / "Rom_sbl.txt").read_text(encoding="utf-8").splitlines() if "\t" in l); V = list(RP)
WEB = {}; ch = 0; cur = None
for l in (R / "Rom_web_clean.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"===== ROMANS (\d+)", l)
    if m: ch = int(m[1]); cur = None; continue
    if l.strip() == "\u00b6" or not l.strip(): continue
    m = re.match(r"\[v\] (\d+) ?(.*)", l)
    if m: cur = "Rom.%d.%s" % (ch, m[1]); WEB[cur] = m[2]
    elif cur: WEB[cur] += " " + l.strip()
sh = lambda v: v.replace("Rom.", "").replace(".", ":"); clean = lambda s: re.sub(r"[\u2e00-\u2e0d\u00b6]", "", s); web = lambda v: re.sub(r"\s+", " ", re.sub(r"\[fn\]|\u00b6", "", WEB.get(v, "(not in this edition)"))).strip()
def wrap(s, pre=""):
    out = []; s = s.replace("\r", "")
    for para in s.split("\n"):
        while len(para) > WIDTH:
            i = para.rfind(" ", 0, WIDTH); i = i if i > 200 else WIDTH; out.append(para[:i]); para = para[i:].lstrip(" ")
        out.append(para)
    return out
def render(o, key="", d=0):
    """every string, number and flag of a JSON value as plain lines; nothing is left out or shortened"""
    ind = "  " * d; lab = ("%s: " % key) if key else ""
    if isinstance(o, dict):
        L = [ind + "- " + key + ":"] if key else []
        for k, v in o.items(): L += render(v, k, d + (1 if key else 0))
        return L
    if isinstance(o, list):
        if not o: return [ind + lab + "(none)"]
        L = [ind + "- " + key + ":"] if key else []
        for i, v in enumerate(o, 1):
            if isinstance(v, (dict, list)): L += [ind + "  [%d]" % i] + render(v, "", d + 2)
            else: L += [ind + "  - " + x if n == 0 else ind + "    " + x for n, x in enumerate(wrap(str(v)))]
        return L
    return [ind + lab + x if n == 0 else ind + "  " + x for n, x in enumerate(wrap("null" if o is None else str(o)))]
def neutral(t):
    """no model is named to a judge (R51); one general word stands in, in the packet and in the source it is compared with"""
    return re.sub(r"\b(Fable|Opus|Sonnet)\b", "MODEL", re.sub(r"claude-(fable|opus|sonnet)-[\d-]*\d", "a-model", re.sub(r"for_fable_end_review", "for_end_review", t.replace("M8_fable", "M8"))))
def files(name, title, blocks):
    """blocks: lists of lines kept together where they fit; returns {file name: text}"""
    out = []; cur = []; size = 0
    for b in blocks:
        for part in ([b] if tok("\n".join(b)) <= CAP else [b[i:i + 40] for i in range(0, len(b), 40)]):
            t = tok("\n".join(part))
            if cur and size + t > CAP: out.append(cur); cur = []; size = 0
            cur += part + [""]; size += t
    if cur: out.append(cur)
    return {"%s_%02d.md" % (name, i): "# %s (%d of %d)\n\n" % (title, i, len(out)) + neutral("\n".join(c)).rstrip() + "\n" for i, c in enumerate(out, 1)}
RULES = """# How to divide this text

You get a stretch of running text, verse by verse, in two Greek editions and one English translation. Its first and last verse were chosen by counting verses, so they say nothing about where a passage begins or ends. Verse numbers were added to the text long after it was written; they are not evidence.

**What a passage is.** The smallest stretch that opens with a signal in the text and has, at its far side, a close or a change of speaker, of the people addressed, or of subject.

- A question stays with its answer. A quotation stays with the argument it serves, and with the words that introduce it. A run of quotations is not split from its introduction.
- Two to eight verses are usual in an argument. A longer or shorter passage is right when the text asks for it. One verse alone is only for a doxology, a benediction or a thesis sentence.
- Words that join (for, therefore, but, and) can tie a verse to what comes before. Weigh that against anything that opens a new step.
- The Greek decides. The first Greek text is the base; the second is named where it differs. Both are printed here in small letters throughout, because where an edition puts a capital is the editor's choice and not evidence. The English is there to help you read.
- Where Christians read a passage in different ways, take no side, and let no such reading decide a boundary.
- If two divisions are close, say so. A close call that is named is worth more than a sure one that is not true.

**For each passage, write:** first and last verse; what opens it, quoting the Greek; what closes it; the strongest other way to divide there, and why you did not take it; and one of `clear`, `leaning`, `very close`.

Divide the whole stretch, with no verse left out and none used twice. The first and the last passage may be cut off by the edge of the stretch: mark them `edge`.
"""
WINDOW = {"W2": ("Rom.2.5", "Rom.4.14"), "W4": ("Rom.6.3", "Rom.8.29"), "W5": ("Rom.8.6", "Rom.10.8")}
PART3 = ["L2-W3-002", "L2-W3-005", "L2-W3-006", "L2-W3-008", "L2-W3-009"]
def rowblock(r, head):
    return ["## %s %s, %s" % (head, r["decision_id"], sh(r["span"].split("-")[0]) + "-" + sh(r["span"].split("-")[1]))] + [x for k, v in r.items() for x in render(v, k)]
def marks(vs):
    p = J("pmarks_Rom.json"); L = ["## Marks in the editions, for these verses", "", "They are evidence about the editions, not about the author. A mark that only the English has can never carry a boundary."]
    L.append("- Paragraph starts in Robinson-Pierpont: " + (", ".join(sh(v) for v in vs if v in p["rp_paragraph_starts"] or sh(v) in p["rp_paragraph_starts"]) or "none")); L.append("- Paragraph starts in the World English Bible: " + (", ".join(sh(v) for v in vs if v in p["web_paragraph_starts"] or sh(v) in p["web_paragraph_starts"]) or "none"))
    d = [v for v in vs if v in p["rp_sbl_differences"] or sh(v) in p["rp_sbl_differences"]]; L.append("- Verses where the two Greek editions differ: " + (", ".join(map(sh, d)) or "none")); L.append(""); L.append("SBLGNT with its signs, for the verses that differ or carry a sign:")
    return [L] + [["%s SBLGNT %s" % (sh(v), SBL[v])] for v in vs if v in SBL and (v in d or SBL[v] != clean(SBL[v]))]
def cross():
    c = J("close/row_id_crosswalk.v1.json")["rows"]; m = {}
    for x in c:
        w = x["writer_decision_id"]; a = re.match(r"(W\d)-(\d+)$", w); m[a[1] + "-%03d" % int(a[2])] = x["part_id"]
    return m
def plan(w):
    b = (R / "review/BRIEF_PBB_A.md").read_text(encoding="utf-8"); s = (R / "book_strategy_Rom.md").read_text(encoding="utf-8"); sec = lambda n: re.search(r"(?ms)^## \u00a7%d .*?(?=^## )" % n, s)[0]
    return [[x for x in sum((wrap(l) for l in sec(n).split("\n")), [])] for n in (2, 5, 6, 7, 8)]
def lens(L, w):
    j = J("review/landed/lens_%s_%s.json" % (L, w)); lab = {"L1": "Reviewer 1", "L2": "Reviewer 2"}[L]; B = []
    B += [["## %s, finding %s" % (lab, f["id"])] + render(f) for f in j["findings"]]
    B += [["## %s, notes on the steps for %s" % (lab, x["row_id"])] + render(x) for x in j["rows_checked"]]
    for k in ("target_answers", "unresolved_uncertainty", "lexical_lines_cited", "tool_runs", "summary", "greek_collation"):
        if j.get(k): B.append(["## %s, %s" % (lab, k)] + render(j[k]))
    return B, [j[k] for k in ("findings", "rows_checked", "target_answers", "unresolved_uncertainty", "lexical_lines_cited", "tool_runs", "summary", "greek_collation") if j.get(k)]
def tb():
    t = J("review/landed/ruling_TB_BOOK.json"); S = [t["class_rulings"], t["tooling_rulings"], t["notes_for_part_bosses"]]; B = [["## Rulings for the whole book"]] + [render(x) for x in t["class_rulings"]] + [render(t["tooling_rulings"], "tooling"), render(t["notes_for_part_bosses"], "notes")]
    for n in ("N3", "NG2"):
        a = {k: v for k, v in J("review/landed/ruling_TB_BOOK_%s_amendment.json" % n).items() if k not in ("schema", "book", "lane", "model", "author", "tool_runs", "e19_selfreport", "tool_calls_used")}; S.append(a); B.append(["## Amendment %s" % n] + render(a))
    return B, S
def part(w):
    out = {}; src = {}; a, b = WINDOW[w]; vs = V[V.index(a):V.index(b) + 1]; mine = [r for r in fin if r["decision_id"].startswith(w + "-")]; i = ORDER.index(mine[0]["decision_id"]); k = ORDER.index(mine[-1]["decision_id"])
    out["A"] = {"%s_A_rules.md" % w: RULES}; out["A"].update(files(w + "_A_text", "The text", [["**%s**" % sh(v), "RP: " + RP[v].replace("\u00b6", "").strip().lower(), "SBLGNT: " + clean(SBL[v]).strip().lower() if v in SBL else "SBLGNT: (not in this edition)", "English: " + web(v)] for v in vs]))
    assert not any(c.isupper() and ord(c) > 879 for t in out["A"].values() for c in t), "a Greek capital in stage A"
    B = [["The passages of this part as they stand now, each with every field. The passage before and the passage after are given for the two outer edges; you do not rule on them."]] + [rowblock(fin[i - 1], "Neighbour before:")] + [rowblock(r, "Passage") for r in mine] + [rowblock(fin[k + 1], "Neighbour after:")]
    out["B"] = files(w + "_B1_passages", "The passages", B + marks(vs)); src["B"] = [fin[i - 1], *mine, fin[k + 1]]
    for L in ("L1", "L2"): b2, s2 = lens(L, w); out["B"].update(files("%s_B%d_reviewer%s" % (w, 1 + int(L[1]), L[1]), "Everything reviewer %s wrote on this part. It was written on an earlier wording; judge it against the wording above" % L[1], b2)); src["B"] += s2
    pl = plan(w); b2, s2 = tb(); out["B"].update(files(w + "_B4_rules", "The plan of the book, its rules, and the rulings that bind all nine parts", pl + b2)); src["B"] += s2
    P = J("review/landed/ruling_PB_%s.json" % w); C = [["The earlier ruling on this part, whole. Its author was shown only part of the passages and findings, and said so."]] + [["## " + k2] + (sum((render(x, "", 0) + [""] for x in v), []) if isinstance(v, list) and v and isinstance(v[0], dict) else render(v)) for k2, v in P.items()]; src["C"] = [P]
    bb = J("review/landed/ruling_BB_BOOK.json"); hit = [x for q in ("row_changes_requested", "seams_re_ruled", "for_fable_end_review") for x in bb[q] if re.search(w + r"-\d{3}", json.dumps(x)) or (q == "seams_re_ruled" and any(x.get("seam", "").endswith("/" + sh(r["span"].split("-")[0])) for r in mine))]; C += [["## From the earlier whole-book ruling, what names a passage of this part"] + render(hit)]; src["C"].append(hit)
    if w == "W2":
        cw = cross(); ids = {}; src["D"] = []; src["E"] = []; D = [["Five findings on part 3 that no judge has seen whole. The passages they name are given as they stand now; some numbers changed when passages were joined."]]
        for L in ("L2",):
            j = J("review/landed/lens_%s_W3.json" % L)
            for f in j["findings"]:
                if f["id"] in PART3: ids.setdefault(f["row_id"], []).append(f["id"]); D.append(["## Finding %s, on the passage that is now %s" % (f["id"], cw[f["row_id"]])] + render(f)); src["D"].append(f)
            for x in j["rows_checked"]:
                if x["row_id"] in ids: D.append(["## The same reviewer's notes on the steps for the passage that is now %s" % cw[x["row_id"]]] + render(x)); src["D"].append(x)
        rows3 = [r for r in fin if r["decision_id"] in {cw[x] for x in ids}]; D += [rowblock(r, "Passage") for r in rows3]; src["D"] += rows3; v3 = []
        for r in rows3: s, e = r["span"].split("-"); v3 += [v for v in V[V.index(s):V.index(e) + 1] if v not in v3]
        D += [["%s RP: %s" % (sh(v), RP[v]), "%s SBLGNT: %s" % (sh(v), SBL.get(v, "(not in this edition)")), "%s English: %s" % (sh(v), web(v))] for v in v3]; out["D"] = (files("W2_D_part3_findings", "Five findings on part 3", D)); E = [["What the two earlier judges of part 3 ruled on these five findings."]]
        for n in ("ruling_PB_W3", "ruling_PB2_W3"):
            p = J("review/landed/%s.json" % n); x = [y for k2 in ("rulings", "dismissed", "fixup_orders", "corrections_in_order", "for_fable_end_review") for y in p.get(k2) or [] if any(q in json.dumps(y) for q in PART3)]; E.append(["## " + {"ruling_PB_W3": "First judge", "ruling_PB2_W3": "Second judge"}[n]] + render(x)); src["E"].append(x)
        out["E"] = files("W2_E_part3_earlier_rulings", "What was ruled earlier on the five findings", E)
    out["C"] = files(w + "_C_earlier_ruling", "The earlier ruling", C); return out, src
BOUND = {"L1-W6-U4": "11:21/11:22 and 10:13/10:14 (should 11:16-24 be one passage?)", "L1-W7-U1": "12:19-21 (whose words are 12:20, and what does 12:21 close?)", "L1-W7-U2": "12:16/12:17 (should the two passages be one?)", "L1-W8-U3": "14:23/14:24 (is the grade of 14:24-26 too high?)", "L1-W8-U4": "14:15/14:16 (a possible break inside a passage that nobody weighed)", "L2-W6-U1": "11:22 (its person: does the address change there?)", "L2-W6-U4": "11:19 (how far the objector's words run)", "L2-W7-U1": "12:13/12:14", "L2-W8-U1": "14:23/14:24 and 14:26/15:1 (is the opening a doxology formula?)", "L2-W8-U5": "14:4/14:5 (the grades on both sides)", "L2-W9-U3": "15:29/15:30 and 16:16/16:17 (is there a close before it?)"}
DOUBT_PLACES = ["10:13", "10:14", "11:16", "11:21", "11:22", "12:13", "12:14", "12:16", "12:17", "12:20", "12:21", "14:4", "14:5", "14:15", "14:16", "14:23", "14:24", "15:1", "15:29", "15:30", "16:16", "16:17"]
def holding(place):
    v = V.index("Rom." + place.replace(":", ".")); return next(r["decision_id"] for r in fin if V.index(r["span"].split("-")[0]) <= v <= V.index(r["span"].split("-")[1]))
DOUBT_ROWS = {holding(x) for x in DOUBT_PLACES}
def word_table():
    """whole-book judge only, opened after its ruling is saved: where four families of words stand in 11:16-11:24, counted here from both editions, and the two passages there"""
    import unicodedata
    bare = lambda s: "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower().replace("\u03c2", "\u03c3")
    FAM = (("root", "\u03c1\u03b9\u03b6"), ("branch", "\u03ba\u03bb\u03b1\u03b4"), ("olive", "\u03b5\u03bb\u03b1\u03b9"), ("graft", "\u03ba\u03b5\u03bd\u03c4\u03c1")); VS = ["Rom.11.%d" % i for i in range(16, 25)]
    hit = lambda D, v, st: [w for w in re.findall(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f]+", clean(D[v])) if st in bare(w)]
    want = {"root": [16, 17, 18], "branch": [16, 17, 18, 19, 21], "olive": [17, 24], "graft": [17, 19, 23, 24]}
    for n, st in FAM:
        for D in (RP, SBL): assert [int(v.split(".")[2]) for v in VS if hit(D, v, st)] == want[n], (n, "the text and the agreed list differ")
    a = ["## Four families of words in 11:16-11:24", "", "Counted by script in both Greek editions, with every form of each word, accents left out. Both editions agree on every verse named here. The order is that of first appearance and carries no weight.", ""] + ["- %s: %s" % (n, "; ".join("%s %s" % (sh(v), ", ".join(hit(RP, v, st))) for v in VS if hit(RP, v, st))) for n, st in FAM]
    b = ["## The same, verse by verse", ""] + ["- %s: %s" % (sh(v), "; ".join("%s (%s)" % (n, ", ".join(hit(RP, v, st))) for n, st in FAM if hit(RP, v, st)) or "none of the four") for v in VS]
    c = ["## What the table does not say", "", "It says only where these words stand. A thing can also be meant without its word, by a pronoun or a verb, and the table does not count that. It does not say whether the stretch is one passage or two."]
    two = [r for r in fin if r["decision_id"] in ("W6-009", "W6-010")]; assert [r["span"] for r in two] == ["Rom.11.16-Rom.11.21", "Rom.11.22-Rom.11.24"]; q = "the graft stem stands in 11:23 and 11:24"; assert q in two[1]["boundary_rationale"]
    d = ["## Note on the passage W6-010, which follows", "", "It says: \"By this lane's sweep %s\". That list is incomplete. The full list stands in the table above, in the line for this word. The same short list stands in its field observed_substrate_signals." % q]
    return files("BB2_C_word_table", "Words at one place, and the two passages there", [a, b, c, rowblock(two[0], "Passage"), d, rowblock(two[1], "Passage")]), two
def book(new):
    names = ["PB_W1", "PB2_W1", "PB_W2", "PB_W3", "PB2_W3", "PB_W4", "PB_W5", "PB_W6", "PB_W7", "PB_W8", "PB_W9", "PB2_W9"]; out = {"B": {}}; src = {"B": []}; T = [["Each passage of Romans as it stands: number, verses, grade, kind."]] + [["%s %s-%s | %s | %s" % (r["decision_id"], *map(sh, r["span"].split("-")), r["confidence"], r["unit_type"])] for r in fin]
    U = [["Doubts that the two reviewers wrote down for parts 6 to 9. The first judge of these parts was shown none of them whole. Those that touch a boundary come first: answer each."]]; rest = []
    for w in (6, 7, 8, 9):
        for L, i, u in [(L, i, u) for L in ("L1", "L2") for i, u in enumerate(J("review/landed/lens_%s_W%d.json" % (L, w))["unresolved_uncertainty"], 1)]:
            n = "%s-W%d-U%d" % (L, w, i); src["B"].append(u); (U if n in BOUND else rest).append(["## %s%s" % (n, ", touches " + BOUND[n] if n in BOUND else "")] + render(u))
    out["B"].update(files("BB2_B1_table_and_doubts", "The book at a glance, and unread doubts", [sum(T, [])] + U + [["# The other doubts"]] + rest))
    ju = [i for i in range(1, len(fin)) if fin[i]["decision_id"][:2] != fin[i - 1]["decision_id"][:2]]; need = sorted({j for i in ju for j in (i - 1, i)} | {i for i, x in enumerate(ORDER) if x in DOUBT_ROWS}); D = [fin[i] for i in need]; src["B"] += D
    out["B"].update(files("BB2_B4_joins", "The passages on both sides of the eight part joins, and those that the doubts name, as they stand", [rowblock(x, "Passage") for x in D]))
    for n in names:
        w = n[-2:]; p = json.loads(Path(new[w]).read_text(encoding="utf-8")) if w in new and new[w] else J("review/landed/ruling_%s.json" % n); src["B"].append(p)
        out["B"].update(files("BB2_B2_%s" % n, "Part ruling %s, whole%s" % (n, " (EARLIER ruling standing in: replace by the new one)" if w in ("W2", "W4", "W5") and not new.get(w) else ""), [["## " + k] + (sum((render(x) + [""] for x in v), []) if isinstance(v, list) and v and isinstance(v[0], dict) else render(v)) for k, v in p.items()]))
    b2, s2 = tb(); out["B"].update(files("BB2_B3_rules", "Rulings that bind all nine parts", b2)); src["B"] += s2; bb = J("review/landed/ruling_BB_BOOK.json"); am = J("review/landed/ruling_BB_BOOK_BQ6_amendment.json"); out["C"], src["C"] = word_table(); out["D"] = files("BB2_D_earlier_ruling", "The earlier whole-book ruling", [["## " + k] + render(v) for k, v in bb.items()] + [["## Its amendment"] + render(am)]); src["D"] = [bb, am]; return out, src
if __name__ == "__main__":
    import collections; O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True); new = {k: sys.argv[sys.argv.index("--" + k.lower()) + 1] for k in ("W2", "W4", "W5") if "--" + k.lower() in sys.argv}; man = []; sys.path.insert(0, str(R / "review/coverage")); import read_coverage_rom as C
    for name, (out, src) in [(w, part(w)) for w in ("W2", "W4", "W5")] + [("BB2", book(new))]:
        tot = 0
        for st, F in out.items():
            seen = C.sq("\n".join(re.sub(r"(?m)^\s*(- |\[\d+\]$)", "", t) for t in F.values())); miss = [x for x in map(neutral, C.leaves(src.get(st, []))) if any(p not in seen for p in C.pieces(x))]; T = sum(map(len, F.values())); K = sum(map(tok, F.values())); tot += K
            print(name, st, len(F), "files", T, "chars, about", round(K / 1000), "thousand tokens; biggest", round(max(map(tok, F.values()))), "| source strings not whole in it:", len(miss), [m[:50] for m in miss[:3]])
            for f, t in F.items(): (O / f).write_bytes(t.encode()); man.append({"packet": name, "stage": st, "file": f, "bytes": len(t.encode()), "sha256": H(t.encode())})
        print(name, "all stages about", round(tot / 1000), "thousand tokens")
    for w in ("W2", "W4", "W5"):
        t = (O / ("%s_A_rules.md" % w)).read_text(encoding="utf-8"); print(w, "rules name a place:", re.findall(r"\d+:\d+|Rom\.\d|chapter", t))
    (O / "MANIFEST.v1.jsonl").write_bytes("".join(json.dumps(m) + "\n" for m in man).encode())
