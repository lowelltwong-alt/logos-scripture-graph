# v7 (a position whose words were corrected since is printed in full instead of being refused, and the script lists it; a share list may leave out Q_last.md),
# made by port_v12.py from mk_record_packet_acts_v6.py sha256 b0aeb77e62643f8b20d0a507f0b93f91c8a273ecfdf1b5adf067397372581657
# v6 (--own-part may join passages with "+", and may name the next passage of the fixed sampling rule: one more ordinary passage is graded, and no part is
# renumbered), made by port_v10.py from mk_record_packet_acts_v5.py sha256 320fca0b8bfe542da73b0259d639be85960a4db2822c41ceeac22f23b90f24c3
# v5 (--move ID=PART puts a passage in another part, in row order; no part is renumbered), made by port_v7.py from mk_record_packet_acts_v4.py sha256 e9800be6d399f16c82793a5fd31fdfd08b940d0b2273745c59010ab3c0f8ec63
# v4 (shares given by hand with --shares, each a reader and its parts, L for Q_last.md: a two-part share fits a claude-sonnet-5-6 reader's context), made by
# port_v5.py from mk_record_packet_acts_v3.py sha256 f45ad6413cd3519d985fea5955ce6948c52104156e1df7d4eef7da680e1468b5
# v3 (R212: six shares; a passage without an entry prints its title and who held what; a row given with --own-part gets a part of its own after the others, so
# no part is renumbered; the share with Q_last.md is the last one and may carry --reserve characters for parts still to come), made by port_v4.py from
# mk_record_packet_acts_v2.py sha256 af36c43433ec2de4d7a26e7a679cc456741178336234b0761fc7acbbd01b5544
# v2 (R209), made by port_v2.py from mk_record_packet_acts.py sha256 26822eea38dafd2b2d354ad64190ab7a34a19c0b55002ce8ce6b7b2165dc269d
"""The packets of the readers who grade Acts' decision record (the record check, T10), in the form of Mark/decision_trail/mk_record_packet.py.
For each hard decision (every entry of Acts/disputes.json) and a fixed-rule tenth of the other rows: first the verses and the row's own reasons (Qnn_reasons.md), then
the owners' own words, taken from their own files (each reader's review row, its first marks, the confirm readers' rows, the judge's ruling), the filed entry and its story
(Qnn_records.md). Q_marks.md holds every first mark at every boundary; Q_last.md the passages not on the list and the Greek words the two editions parse differently.
Bare text (the blind-reader paper rule): both Greek texts stand in small letters and the WEB's repeated opening marks are left out, as Acts/review/mk_blind_texts.py does;
no pilcrow, chapter heading, plan or count of our rows is shown beyond what each passage needs. File names carry part numbers only. Writes into OUT, create-only.
usage (from SP): mk_record_packet_acts.py OUT --per N --readers K"""
import argparse, collections, glob, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "Acts/tools")
import acts_lib  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--per", type=int, required=True); ap.add_argument("--readers", type=int, default=1); ap.add_argument("--only-parts", required=True); ap.add_argument("--first-reader", type=int, default=1)
ap.add_argument("--reserve", type=int, default=0); ap.add_argument("--entries", type=int, default=137); ap.add_argument("--own-part", action="append", default=[]); ap.add_argument("--shares", default=""); ap.add_argument("--move", action="append", default=[]); a = ap.parse_args()
OWN = [x.split("+") for x in a.own_part]; a.own_part = [k for x in OWN for k in x]; assert len(set(a.own_part)) == len(a.own_part)
ONLY = {n for x in a.only_parts.split(",") for n in (range(int(x.split("-")[0]), int(x.split("-")[1]) + 1) if "-" in x else [int(x)])}
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); L = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").split("\n") if x.strip()]  # noqa: E731
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
DIS = "Acts/disputes.json"; D = J(DIS); FINAL = D["rows_file"]; assert sha(FINAL) == D["rows_sha256"]; R = L(FINAL); BY = {r["decision_id"]: r for r in R}; E = {e["decision_id"]: e for e in D["entries"]}
assert len(R) == 154 and len(E) == a.entries and all(k in BY for k in a.own_part), (len(R), len(E))
c = lambda q: tuple(map(int, q.split(".")[1:])); A = lambda r: c(r["span"].split("-")[0]); B = lambda r: c(r["span"].split("-")[-1]); t = lambda v: "%d:%d" % v  # noqa: E731
sv = lambda s: tuple(map(int, s.split("/")[1].split(":")))  # noqa: E731
# ---- the verse text, in the bare model of Acts/review/mk_blind_texts.py (copied, not imported: that script writes when run)
W = acts_lib.load_witnesses(); V = sorted(set(W["web"]) | set(W["rp"]) | set(W["sbl"])); ix = {v: i for i, v in enumerate(V)}
NOTE = {((19, 41), "sbl"): "(this edition prints these words at the end of the verse before)"}; UNCLOSED = {(10, 6)}


def once(web):
    out, stack = {}, []
    for v in sorted(web):
        tx, r = " ".join(web[v].split()), []
        for i, ch in enumerate(tx):
            if ch == "“" and stack and stack[-1] == "“": continue
            if ch in "“‘": stack.append(ch)
            elif ch == "”" and "“" in stack:
                while stack.pop() != "“": pass
            elif ch == "’" and stack and stack[-1] == "‘" and i and not tx[i - 1].isalpha(): stack.pop()
            r.append(ch)
        out[v] = "".join(r)
        if v in UNCLOSED: stack.clear()
    return out


W["web"] = once(W["web"]); small = lambda k, s: s if k == "web" else s.lower()  # noqa: E731


def verse(v):
    o = ["**%s**" % t(v)]
    for k, n in (("rp", "RP"), ("sbl", "SBL"), ("web", "WEB")): o.append("%s: %s" % (n, small(k, " ".join(W[k][v].split())) if v in W[k] else NOTE.get((v, k), "(this edition does not print the verse)")))
    return o + [""]


# ---- the owners' own files, loaded as Acts/decision_trail/gen_disputes_acts.py loads them
RDF = {"F": "Acts/decision_trail/readers/RF/review_fable.json", "S": "Acts/decision_trail/readers/RS/review_sonnet.json"}; RD = {k: {x["decision_id"]: x for x in J(f)["rows"]} for k, f in RDF.items()}
MF = {k: [f for f in sorted(glob.glob("Acts/decision_trail/readers/R%s/%s*/D*.json" % (k, k))) if re.fullmatch(r"D\d+\.json", Path(f).name)] for k in "FS"}
CUT = {k: {s for f in MF[k] for s in J(f)["seams"]} for k in "FS"}; UNS = {k: {s for f in MF[k] for s in J(f)["unsure"]} for k in "FS"}
CF = {f.replace("\\", "/"): J(f) for f in sorted(glob.glob("Acts/decision_trail/readers/CR/confirm_*.json"))}; RUL = "Acts/decision_trail/ruling/ruling.json"; RU = J(RUL)
GK = "Acts/decision_trail/acts_greek_parse_disagreements.v2.json"; G = J(GK); assert G["rows_sha256"] == D["rows_sha256"]
NM = {"F": "The Fable reader", "S": "The Sonnet reader"}; SKIP = ("decision_id", "span")
rest = [r["decision_id"] for r in R if r["decision_id"] not in E]; n_s = -(-len(rest) // 10); sample = sorted(rest, key=lambda k: hashlib.sha256((D["rows_sha256"] + k).encode()).hexdigest())
more = [k for k in a.own_part if k not in E]; assert more == sample[n_s:n_s + len(more)], ("an own part without an entry must be the next passage of the fixed rule", more, sample[n_s:n_s + 2]); sample = sample[:n_s + len(more)]
todo = [r["decision_id"] for r in R if (r["decision_id"] in E or r["decision_id"] in sample) and r["decision_id"] not in a.own_part]; CH = [todo[j:j + a.per] for j in range(0, len(todo), a.per)] + [list(x) for x in OWN]; idx = {r["decision_id"]: i for i, r in enumerate(R)}
[c_.sort(key=idx.get) for c_ in CH[len(CH) - len(OWN):]]
for mv in a.move:     # the passage leaves its part and joins the other one, in row order
    k, n = mv.split("="); n = int(n); was = [c for c in CH if k in c]; assert len(was) == 1 and len(was[0]) > 1 and 1 <= n <= len(CH) and k not in CH[n - 1], mv
    was[0].remove(k); CH[n - 1].append(k); CH[n - 1].sort(key=idx.get)
out = Path(a.out); out.mkdir(parents=True, exist_ok=False); files = {}


def put(n, x):
    assert "\r" not in x and "\ufeff" not in x; (out / n).write_bytes(x.encode("utf-8")); files[n] = hashlib.sha256(x.encode("utf-8")).hexdigest(); return n


def marks(k):
    r, i = BY[k], idx[k]; lo, hi = A(r), B(r)
    ed = ([t(B(R[i - 1])) + "/" + t(lo)] if i else []) + ([t(hi) + "/" + t(A(R[i + 1]))] if i + 1 < len(R) else []); inn = sorted({s for q in "FS" for s in CUT[q] | UNS[q] if lo < sv(s) <= hi}, key=sv)
    cell = lambda s, q: ("drew a break, and unsure" if s in UNS[q] else "drew a break") if s in CUT[q] else "unsure" if s in UNS[q] else "no mark"  # noqa: E731
    return ["| place | the Fable reader | the Sonnet reader |", "|---|---|---|"] + ["| %s%s | %s | %s |" % (s, "" if s in ed else " (inside)", cell(s, "F"), cell(s, "S")) for s in ed + inn]


def own_row(q, k):
    x = RD[q][k]; return "%s, its own review row: %s" % (NM[q], json.dumps({p: v for p, v in x.items() if p not in SKIP}, ensure_ascii=False))


def confirm_rows(k):
    o = []
    for f, d in CF.items():
        for y in d["rows"]:
            if y["decision_id"] == k: o.append("- The confirm reader (%s%s), on %s: %s" % (Path(f).name, ", the follow-up sitting" if f.endswith("_e2.json") else "", y.get("field"), json.dumps({p: v for p, v in y.items() if p not in ("decision_id", "span", "field")}, ensure_ascii=False)))
    return o


def judge(k):
    if k not in ("M8-Acts-120", "M8-Acts-121"): return []
    rl = RU["ruling_before_the_rows"]["rulings"][0]; return ["The judge (its own ruling, before it saw the rows): %s" % json.dumps(rl, ensure_ascii=False), "", "The judge, after it saw the rows: %s" % json.dumps(RU["after_the_rows"], ensure_ascii=False), ""]


OLD = {x["decision_id"]: x for x in L("Acts/review/r1/reviewed_rows.jsonl")}; DUP = collections.Counter(); FULL = []
sp_ = lambda s: (c(s.split("-")[0]), c(s.split("-")[-1]))  # noqa: E731
plain = lambda s: (lambda a_, b_: t(a_) + ("-" + (str(b_[1]) if a_[0] == b_[0] else t(b_)) if a_ != b_ else ""))(*sp_(s))  # noqa: E731


def position(k, p):
    """A position as the entry gives it. Where its words are word for word the owner's own words printed above (checked here), they are named, not printed twice."""
    who = p["who"]; q = "F" if who.startswith("the Fable reader") else "S" if who.startswith("the Sonnet reader") else None
    if q and p["evidence"] != (RD[q][k]["note"] or "Its strongest rival: " + RD[q][k]["strongest_rival"]): FULL.append((k, who)); q = None
    if q:
        x = RD[q][k]; DUP["reader evidence"] += 1
        return "  - %s | view: %s | evidence: word for word its %s, in its own review row above (checked by script) | source: %s" % (who, p["view"], "note" if x["note"] else "strongest rival", p["source"])
    if who.startswith("the writer"):
        w = OLD[k]
        if not (p["view"] == "%s, confidence %s: %s" % (plain(w["span"]), w["confidence"], w["boundary_rationale"]) and p["evidence"] == "The best rival, as the writer put it: " + w["strongest_rejected_alternative"]):
            FULL.append((k, who)); return "  - %s | view: %s | evidence: %s | source: %s" % (who, p["view"], p["evidence"], p["source"])
        r = BY[k]
        if (w["span"], w["confidence"], w["boundary_rationale"], w["strongest_rejected_alternative"]) == (r["span"], r["confidence"], r["boundary_rationale"], r["strongest_rejected_alternative"]):
            DUP["writer same as final"] += 1; return "  - %s | view: %s, confidence %s, and then the reason word for word as \"The reason\" in this part's reasons file | evidence: \"The best rival, as the writer put it: \" and then word for word \"The best rival, and why it lost\" in the reasons file (both checked by script) | source: %s" % (who, plain(w["span"]), w["confidence"], p["source"])
        DUP["writer changed since"] += 1
    return "  - %s | view: %s | evidence: %s | source: %s" % (who, p["view"], p["evidence"], p["source"])


parts = []
for n, ks in enumerate(CH, 1):
    want = set()
    for k in ks: i, z = ix[A(BY[k])], ix[B(BY[k])]; want |= set(V[max(0, i - 1):z + 2])
    o = ["# Record check, part %d: the verses and the reasons" % n, "", "RP = Robinson-Pierpont; SBL = SBLGNT; WEB = World English Bible. Both Greek texts stand in small letters.", ""]
    for v in sorted(want): o += verse(v)
    for k in ks: r = BY[k]; o += ["## %s, Acts %s-%s, confidence %s" % (k, t(A(r)), t(B(r)), r["confidence"]), "", "**The reason.** " + r["boundary_rationale"], "", "**The best rival, and why it lost.** " + r["strongest_rejected_alternative"], ""]
    f1 = put("Q%02d_reasons.md" % n, "\n".join(o)); o = ["# Record check, part %d: the records, the entries and the stories" % n, ""]
    for k in ks:
        if k not in E:   # R212: its title and who held what, for information (it has step 1 only)
            r = BY[k]; o += ["## %s, Acts %s-%s (not on the list of hard decisions: no entry, no story)" % (k, t(A(r)), t(B(r))), "", "- About: %s" % r["literature_type_guess"], "- Main rival: \"The best rival, and why it lost\" in this part's reasons file", "", "First marks, each made before the reader was shown our rows:", ""] + marks(k) + ["", own_row("F", k), "", own_row("S", k), ""]; continue
        e = E[k]; o += ["## %s, Acts %s" % (k, e["passage"]), "", "### What the records say", "", "First marks, each made before the reader was shown our rows:", ""] + marks(k) + [""]
        o += [own_row("F", k), "", own_row("S", k), ""]
        o += confirm_rows(k) + ([""] if confirm_rows(k) else []) + judge(k)
        rl = e["ruling"]; o += ["### The entry", "", "- About: %s" % e.get("about"), "- Listed because: %s" % "; ".join(e["listed_because"]), "- Positions, as the entry gives them:"]
        o += [position(k, p) for p in e["positions"]]
        o += ["- Escalation: %s" % e["escalation"], "- Ruling by: %s" % rl["by"], "- Decision: %s" % rl["decision"], "- Reason: %s" % rl["reason"], "- Reason written by: %s" % rl.get("reason_written_by"), "- Before and after: %s" % json.dumps(e["before_after"], ensure_ascii=False)]
        o += ["- Outcome: %s" % e["outcome"], "- Still open: %s" % e["still_open"], "- What would change it: %s" % e["would_change_it"]]
        o += ["- Sent to the end review: %s" % ("; ".join("%s: %s" % (x["item"], x["words"]) for x in e.get("end_review_items") or []) or "nothing"), "", "### The story", "", e["story"], ""]
    f2 = put("Q%02d_records.md" % n, "\n".join(o)); parts.append({"part": n, "files": [f1, f2], "ids": ks, "no_entry": [k for k in ks if k not in E]})
mk = ["# Record check: every first mark in the book", "", "What each of the two full readers marked before it was shown our rows. \"no mark\" = it marked nothing there.", "", "| boundary | Fable reader | Sonnet reader |", "|---|---|---|"]
ALL = {t(B(x)) + "/" + t(A(y)) for x, y in zip(R, R[1:])}
for x, y in zip(R, R[1:]): s = t(B(x)) + "/" + t(A(y)); mk.append("| %s | %s |" % (s, " | ".join("drew, unsure" if s in CUT[q] & UNS[q] else "drew" if s in CUT[q] else "unsure" if s in UNS[q] else "no mark" for q in "FS")))
lst = lambda z: ", ".join(sorted(z, key=sv)) or "none"  # noqa: E731
mk += [""] + ["Breaks that our rows don't have, drawn by %s: %s." % (n_, lst(CUT[q] - ALL)) for n_, q in (("the Fable reader", "F"), ("the Sonnet reader", "S"))] + ["", "Places inside our passages held unsure (not drawn) by:", ""] + ["- %s: %s." % (n_, lst(UNS[q] - ALL - CUT[q])) for n_, q in (("the Fable reader", "F"), ("the Sonnet reader", "S"))] + [""]
put("Q_marks.md", "\n".join(mk))
KINDS = collections.Counter(re.sub(r"Acts\.\d+\.\d+", "Acts.C.V", re.sub(r"\b\d+:\d+\b", "C:V", re.split(r"[(;]", x)[0])).strip().rstrip(".:,") for e in D["entries"] for x in e["listed_because"])
last = ["# Record check, the last part", "", "## 1. The %d passages that are not on the list of hard decisions" % len(rest), "",
        "The rule, as the entries give it: every entry says why it is listed. These are the kinds of reason the %d entries give, with how many entries give each (verse numbers written C:V):" % len(E), ""] + ["- %s (%d)" % (k, n) for k, n in KINDS.most_common()] + ["", "Does any passage below meet one of them?", ""]
for k in rest: r = BY[k]; last += ["### %s, Acts %s-%s, confidence %s" % (k, t(A(r)), t(B(r)), r["confidence"]), ""] + marks(k) + [""] + [own_row(q, k) for q in "FS"] + [""]
last += ["## 2. The %d Greek words that the two editions parse differently" % len(G["pairs"]), "", "For each: does the boundary rest on it?", ""]
for i, x in enumerate(G["pairs"], 1): last += ["%d. %s" % (i, json.dumps(x, ensure_ascii=False)), ""]
put("Q_last.md", "\n".join(last)); size = {f: len((out / f).read_text(encoding="utf-8")) for f in files}
# readers: consecutive parts, balanced by characters; Q_marks.md goes to every reader, Q_last.md to the last
assert ONLY <= {p["part"] for p in parts}, sorted(ONLY - {p["part"] for p in parts}); parts = [p for p in parts if p["part"] in ONLY]
tot = sum(size[f] for p in parts for f in p["files"]); lanes, cur, acc = [], [], 0
# R209: shares of about equal size. Parts need not be consecutive (each share reads its parts in order); every share counts Q_marks.md, and
# Q_last.md is one more item (0). Largest first onto the lightest share, then moves and swaps that lower the heaviest share, until none does.
R = a.readers; items = [(sum(size[f] for f in p["files"]), p["part"]) for p in parts] + [(size["Q_last.md"] + a.reserve, 0)]; bins = [[] for _ in range(R)]; load = [size["Q_marks.md"]] * R
for s, k in sorted(items, key=lambda t: (-t[0], t[1])):
    j = min(range(R), key=lambda b: (load[b], b)); bins[j].append((s, k)); load[j] += s
def better():
    hi = max(range(R), key=lambda b: (load[b], -b))
    for x in sorted(bins[hi]):
        for b in range(R):
            for y in ([None] + sorted(bins[b])) if b != hi else []:
                d = x[0] - (y[0] if y else 0)
                if d > 0 and load[b] + d < load[hi]:
                    bins[hi].remove(x); bins[b].append(x); load[hi] -= d; load[b] += d
                    if y: bins[b].remove(y); bins[hi].append(y)
                    return True
    return False
while better(): pass
byp = {p["part"]: p for p in parts}; ob = sorted(range(R), key=lambda b: (any(k == 0 for _, k in bins[b]), min(k or 999 for _, k in bins[b])))
lanes = [[byp[k] for _, k in sorted(bins[b], key=lambda t: t[1]) if k] for b in ob]; lastq = [any(k == 0 for _, k in bins[b]) for b in ob]
NAMES = ["K%d" % (i + a.first_reader) for i in range(R)]
if a.shares:     # --shares "K7=14+26;K16=35+L": every part of --only-parts once, Q_last.md (L) once
    sh = [(x.split("=")[0], x.split("=")[1].split("+")) for x in a.shares.split(";")]; NAMES = [k for k, _ in sh]; every = [y for _, v in sh for y in v]
    assert len(set(NAMES)) == len(NAMES) and all(re.fullmatch(r"K\d+", k) for k in NAMES) and every.count("L") <= 1 and sorted(int(y) for y in every if y != "L") == sorted(byp), (NAMES, sorted(every), sorted(byp))
    lanes = [[byp[n] for n in sorted(int(y) for y in v if y != "L")] for _, v in sh]; lastq = ["L" in v for _, v in sh]; assert all(lanes)
base = {"book": "Acts", "rows_sha256": D["rows_sha256"], "disputes_sha256": sha(DIS), "greek_sha256": sha(GK), "words": len(G["pairs"]), "not_listed": rest}
for i, pp in enumerate(lanes, 1):
    end = lastq[i - 1]; ff = ["Q_marks.md"] + [f for p in pp for f in p["files"]] + (["Q_last.md"] if end else [])
    d = {**base, "reader": NAMES[i - 1], "readers": len(lanes), "parts": pp, "last_part": end, "ids": [k for p in pp for k in p["ids"]], "sample": [k for p in pp for k in p["no_entry"]], "files": {f: files[f] for f in ff}, "characters": sum(size[f] for f in ff)}
    put("todo_%s.json" % NAMES[i - 1], json.dumps(d, ensure_ascii=False, indent=1) + "\n"); print(NAMES[i - 1], "parts %s" % ",".join("%02d" % p["part"] for p in pp), "decisions", len(d["ids"]), "sample", d["sample"], "characters", d["characters"])
print("positions named, not printed twice:", dict(DUP)); print("positions printed in full, since their words differ from the owner's own row (corrected on a reader's finding, or shortened):", len(FULL), sorted({k[-3:] for k, _ in FULL}))
print("decisions", sum(map(len, CH)), "entries", len(E), "not listed", len(rest), "sample", sample, "parts", len(parts), "marks", size["Q_marks.md"], "last", size["Q_last.md"], "total", sum(size.values()))
