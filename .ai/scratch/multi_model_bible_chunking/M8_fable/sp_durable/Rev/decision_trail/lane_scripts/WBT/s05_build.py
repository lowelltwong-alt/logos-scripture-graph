import hashlib, json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUTD = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBT"
W = OUTD + "\\work"
ATT = "rev_review_wbt_a1"; EXE = "rev_review_wbt_a1#e1"
PACKETS = ["T_1", "T_2", "T_3", "T_4", "T_5"]
EXPECT = [("T01", "1:4-1:6"), ("T02", "1:7-1:7"), ("T03", "1:8-1:8"), ("T04", "2:18-2:23"), ("T05", "2:24-2:29"), ("T06", "3:14-3:22"), ("T07", "8:6-8:6 and 8:7-8:7"), ("T08", "8:8-8:9"), ("T09", "8:10-8:11"), ("T10", "8:12-8:12"), ("T11", "8:13-8:13"), ("T12", "9:1-9:12"), ("T13", "9:13-9:21"), ("T14", "10:1-10:7"), ("T15", "10:8-10:11"), ("T16", "11:1-11:2"), ("T17", "11:3-11:6"), ("T18", "11:7-11:13"), ("T19", "11:14-11:14"), ("T20", "12:7-12:12"), ("T21", "14:1-14:5"), ("T22", "16:8-16:9"), ("T23", "16:17-16:21"), ("T24", "18:1-18:3"), ("T25", "21:5-21:8"), ("T26", "22:1-22:5"), ("T27", "22:16-22:17")]

def rb(p):
    with open(p, "rb") as f:
        return f.read()
def load(name):
    d = {}
    for ln in rb(SP + "\\Rev\\" + name).decode("utf-8").split("\n"):
        if "\t" in ln:
            k, t = ln.split("\t", 1)
            m = re.search(r"(\d+)\.(\d+)", k)
            d[m.group(1) + ":" + m.group(2)] = t.rstrip("\r")
    return d
WIT = {"rp": load("Rev_rp.txt"), "sbl": load("Rev_sbl.txt")}
PUNCT = ".,;\u00b7\u0387:"
resolved = {}
def slice_(w, v, a, b):
    line = WIT[w][v]
    spans = [(m.start(), m.end()) for m in re.finditer(r"\S+", line)]
    s = line[spans[a][0]:spans[b][1]].rstrip(PUNCT)
    assert s and s in line, (w, v, a, b)
    return s
PH = re.compile(r"\[\[(rp|sbl) (\d+:\d+) (\d+)-(\d+)\]\]")
def resolve(o):
    if isinstance(o, str):
        def rep(m):
            w, v, a, b = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
            s = slice_(w, v, a, b)
            resolved[(w, v, a, b)] = s
            return "%s (%s:Rev.%s)" % (s, w, v.replace(":", "."))
        return PH.sub(rep, o)
    if isinstance(o, list):
        return [resolve(x) for x in o]
    if isinstance(o, dict):
        return {k: resolve(v) for k, v in o.items()}
    return o

KEYS = ["id", "verses", "the_decision_rests_on", "what_would_change_it", "kind", "how_close", "what_the_rival_would_need", "evidence"]
KINDS = {"a fact of the text", "a rule", "a judgement of weight"}
answers = []; saved_ids = []
open(W + "\\items.jsonl", "wb").close()
for i, pk in enumerate(PACKETS):
    raw = rb(W + "\\src_%s.json" % pk)
    src = json.loads(raw.decode("utf-8"))
    pk_sha = hashlib.sha256(rb(SP + "\\Rev\\review\\coverage\\WBT\\%s.md" % pk)).hexdigest()
    lines = []
    for a in src["answers"]:
        a = resolve(a)
        assert list(a.keys()) == KEYS, (a.get("id"), list(a.keys()))
        assert set(a["kind"]) <= KINDS and a["kind"], a["id"]
        assert a["how_close"] in ("close", "fairly clear", "clear"), a["id"]
        assert "[[" not in json.dumps(a, ensure_ascii=False), a["id"]
        answers.append(a); saved_ids.append(a["id"])
        lines.append(json.dumps({"schema": "m8_review_unit", "attempt_id": ATT, "execution_id": EXE, "reviewer_id": "lane_WBT", "packet": pk, "packet_sha256": pk_sha, "accepted": False, "unit": a}, ensure_ascii=False))
    with open(W + "\\items.jsonl", "ab") as f:
        f.write(("\n".join(lines) + "\n").encode("utf-8"))
    nxt = PACKETS[i + 1] if i + 1 < len(PACKETS) else "DONE"
    with open(W + "\\cursor.json", "wb") as f:
        f.write(json.dumps({"next": nxt, "saved": len(saved_ids)}).encode("utf-8") + b"\n")
    print("saved packet", pk, "units", len(lines), "cursor next", nxt, "saved", len(saved_ids))
assert [(a["id"], a["verses"]) for a in answers] == EXPECT, "id/verse list differs from the brief"

tail = json.loads(rb(W + "\\src_tail.json").decode("utf-8"))
rows = {}
for l in rb(W + "\\draft_book.copy.jsonl").decode("utf-8").splitlines():
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = json.dumps(r, ensure_ascii=False)
fer = []
for it in tail["for_end_review"]:
    c = it.pop("cond", None)
    keep = True
    if c:
        t = rows[c["row"]]
        if "absent" in c:
            hits = {n: t.count(n) for n in c["absent"]}
            keep = not any(hits.values())
            print("COND", c["row"], "needles", hits, "keep" if keep else "drop")
        if "absent_slice" in c:
            w, v, ab = c["absent_slice"].split(); a, b = ab.split("-")
            s = slice_(w, v, int(a), int(b))
            n = t.count(s); n2 = t.count("sbl:Rev." + v.replace(":", "."))
            keep = n == 0
            print("COND", c["row"], "slice hits", n, "sbl token hits", n2, "keep" if keep else "drop")
    if keep:
        fer.append(resolve(it))
draft_sha = hashlib.sha256(rb(SP + "\\Rev\\review\\coverage\\WBT\\draft_book.jsonl")).hexdigest()
assert draft_sha == hashlib.sha256(rb(W + "\\draft_book.copy.jsonl")).hexdigest()
D = {"attempt_id": ATT, "execution_id": EXE, "book": "Rev", "lane": "WBT",
     "rows_files": [{"path": "Rev/review/coverage/WBT/draft_book.jsonl", "sha256": draft_sha}],
     "answers": answers, "boundary_changes": [], "for_end_review": fer,
     "greek_collation": None, "summary": tail["summary"], "unresolved_uncertainty": tail["unresolved_uncertainty"],
     "e19_selfreport": tail["e19_selfreport"],
     "limit": "one BOSS statement of what would change settled decisions; candidate-only, non-authorizing research"}
# Greek collation over the finished text
G = "\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f\u0300-\u036f\u2019\u02bc"
RUN = re.compile("[%s][%s ,.;\u00b7]*" % (G, G))
CITE = re.compile(r"^ \((rp|sbl):Rev\.(\d+)\.(\d+)\)")
def collate(text):
    n = 0; bad = []
    for m in RUN.finditer(text):
        run = m.group(0).rstrip(" ,.;\u00b7")
        c = CITE.match(text[m.start() + len(run):])
        if not c:
            bad.append(("no citation", run)); continue
        line = WIT[c.group(1)][c.group(2) + ":" + c.group(3)]
        if run not in line:
            bad.append(("not in " + c.group(0), run)); continue
        n += 1
    return n, bad
body = json.dumps(D, ensure_ascii=False)
n, bad = collate(body)
if bad:
    print("COLLATION FAILED", len(bad))
    for b in bad[:10]:
        print("  ", b[0], b[1].encode("ascii", "backslashreplace").decode())
    sys.exit(2)
D["greek_collation"] = {"strings_checked": n, "all_found": True, "method": "work/s05_build.py: every Greek string was sliced by word positions out of the verse line of Rev_rp.txt or Rev_sbl.txt and never typed; after the deliverable was assembled, every run of Greek script in it was found again by script and tested as an exact substring of the verse line named by the citation that follows it; a run with no citation or with no match stops the build. Trailing punctuation is left out of a slice; nothing inside a slice is altered."}
LEX = ["recapitulat", "flashback", "sequel", "parallel account", "cycle", "preterist", "futurist", "historicist", "idealist", "millennial", "see above", "TODO", "TBD"]
out = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
print("lexicon hits:", {w: out.lower().count(w.lower()) for w in LEX if out.lower().count(w.lower())})
assert "\r" not in out and "[[" not in out
with open(OUTD + "\\ruling_WBT.json", "wb") as f:
    f.write(out.encode("utf-8"))
chk = rb(OUTD + "\\ruling_WBT.json")
json.loads(chk.decode("utf-8"))
hc = {}
for a in answers:
    hc[a["how_close"]] = hc.get(a["how_close"], 0) + 1
print("answers", len(answers), "how_close", hc, "close ids", [a["id"] for a in answers if a["how_close"] == "close"])
print("for_end_review kept", len(fer), "greek strings checked", n, "distinct slices", len(resolved))
print("deliverable bytes", len(chk), "CR", chk.count(b"\r"), "sha256", hashlib.sha256(chk).hexdigest())
print("items.jsonl sha256", hashlib.sha256(rb(W + "\\items.jsonl")).hexdigest(), "cursor", rb(W + "\\cursor.json").decode().strip())
with open(W + "\\resolved.txt", "wb") as f:
    f.write("\n".join("%s %s %d-%d\t%s" % (k + (v,)) for k, v in sorted(resolved.items())).encode("utf-8") + b"\n")
for k, v in sorted(resolved.items()):
    print("%s %s %d-%d | %s" % (k + (v,)))
