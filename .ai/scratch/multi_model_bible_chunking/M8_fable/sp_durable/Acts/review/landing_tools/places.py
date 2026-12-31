"""For the parent: each place the two readers raise, with the editions' marks beside it, and the capital counts. Reads only; rules on nothing.
usage: places.py SP COMPARISON.json REVIEW_S REVIEW_F OUT.json OUT.md"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); SP = Path(sys.argv[1]); C = json.load(open(sys.argv[2], encoding="utf-8")); RS, RF = (json.load(open(x, encoding="utf-8")) for x in sys.argv[3:5])
P = json.loads((SP / "Acts/pmarks_Acts.json").read_text(encoding="utf-8")); K = json.loads((SP / "Acts/review/r1/capitals_at_verse_starts.v1.json").read_text(encoding="utf-8"))
T = json.loads((SP / "Acts/review/r1/texts/texts.json").read_text(encoding="utf-8"))
v2 = lambda r: r.replace("Acts.", "").replace(".", ":"); key = lambda v: tuple(map(int, v.split(":")))
rpp = {v2(x) for x in P["rp_paragraph_starts"]}; rpm = {v2(x) for x in P["rp_paragraph_midverse"]}; webp = {v2(x) for x in P["web_paragraph_starts"]}; webm = {v2(x if isinstance(x, str) else x.get("ref", "")) for x in P["web_paragraph_midverse"]}
dif = {v2(x if isinstance(x, str) else x.get("ref", "")) for x in P["rp_sbl_differences"]}
scap = set(K["SBL"]["breaks_at_a_capital"]) | set(K["SBL"]["capitals_where_we_have_no_break"]); rcap = set(K["RP"]["breaks_at_a_capital"]) | set(K["RP"]["capitals_where_we_have_no_break"]); rep = set(K["web_marks_repeated_inside_a_speech"]["places"])
ours = set(C["own_divisions"]["neither_cut"]) | {v for v in [*C["own_divisions"]["only_sonnet_did_not_cut"], *C["own_divisions"]["only_fable_did_not_cut"]]}
def own(rv):
    cut, uns = set(), set()
    for f in sorted((SP / "Acts/decision_trail/readers" / rv).glob("*/S[0-9][0-9].json")):
        j = json.loads(f.read_text(encoding="utf-8")); cut |= {re.sub(r"[ab]$", "", z.split("/")[1]) for z in j["seams"]}; uns |= {re.sub(r"[ab]$", "", z.split("/")[1]) for z in j["unsure"]}
    return cut, uns
(sc, su), (fc, fu) = own("RS"), own("RF")
rows = [json.loads(l) for l in (SP / "Acts/review/r1/reviewed_rows.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]; our = {v2(r["span"].split("-")[0]) for r in rows[1:]}
prev = lambda v: next((w for w in sorted(set(map(v2, [r for r in P.get("all_refs", [])])) or []) if False), None)
def marks(v):
    m = []
    if v in rpp: m.append("RP ¶")
    if v in rpm: m.append("RP ¶ inside the verse")
    if v in webp: m.append("WEB ¶")
    if v in webm: m.append("WEB ¶ inside the verse")
    if v in scap: m.append("SBLGNT capital")
    if v in rcap: m.append("RP capital")
    if v in dif: m.append("RP and SBLGNT differ in this verse")
    if v in rep: m.append("a repeated WEB opening mark was removed here")
    return m or ["no mark"]
who = lambda v, c, u: "cut" if v in c else "unsure" if v in u else "-"
edges = sorted({e for t in T.get("files", T if isinstance(T, list) else []) for e in ([t.get("first"), t.get("last")] if isinstance(t, dict) else [])} - {None})
def line(v): return {"at": v, "our_break": v in our, "sonnet": who(v, sc, su), "fable": who(v, fc, fu), "marks": marks(v)}
o = {"schema": "acts_reader_places_for_the_parent.v1", "rule": "counts and marks only; nothing is ruled here",
     "verdicts": {"both_readers_change": [], "one_reader_changes": []},
     "first_divisions": {"breaks_neither_drew": [line(v) for v in C["own_divisions"]["neither_cut"]], "breaks_both_drew_that_we_lack": [line(v) for v in C["own_divisions"]["breaks_both_drew_and_we_lack"]],
                         "our_breaks_only_fable_drew": [line(v) for v in C["own_divisions"]["only_sonnet_did_not_cut"]], "our_breaks_only_sonnet_drew": [line(v) for v in C["own_divisions"]["only_fable_did_not_cut"]],
                         "breaks_only_sonnet_drew_that_we_lack": [line(v) for v in C["own_divisions"]["cuts_we_do_not_have"]["sonnet"] if v not in fc], "breaks_only_fable_drew_that_we_lack": [line(v) for v in C["own_divisions"]["cuts_we_do_not_have"]["fable"] if v not in sc]}}
X, Y = ({r["decision_id"]: r for r in j["rows"]} for j in (RS, RF))
for i in X:
    a, b = X[i], Y[i]
    if a["verdict"] == "keep" and b["verdict"] == "keep": continue
    e = {"id": i, "span": v2(a["span"]), "sonnet": a["verdict"] + ("/" + a.get("kind", "") if a["verdict"] != "keep" else ""), "fable": b["verdict"] + ("/" + b.get("kind", "") if b["verdict"] != "keep" else ""),
         "sonnet_note": (a.get("note") or "")[:300], "fable_note": (b.get("note") or "")[:300], "proposed": {"sonnet": a.get("proposed"), "fable": b.get("proposed")}}
    o["verdicts"]["both_readers_change" if a["verdict"] != "keep" and b["verdict"] != "keep" else "one_reader_changes"].append(e)
def rate(vs):
    vs = [v for v in vs if v != "1:1"]; n = len(vs) or 1
    return {"places": len(vs), "sonnet_cut": sum(v in sc for v in vs), "fable_cut": sum(v in fc for v in vs), "both_cut": sum(v in sc and v in fc for v in vs), "both_cut_share": round(sum(v in sc and v in fc for v in vs) / n, 3)}
o["capitals"] = {"note": "Acts' readers saw both Greek texts in small letters and the WEB without its repeated opening marks; Luke's and Matthew's readers saw the capitals. A cut is what the reader drew blind, before it saw the rows.",
                 "SBLGNT_our_breaks_at_a_capital": rate(K["SBL"]["breaks_at_a_capital"]), "SBLGNT_our_breaks_without_one": rate(K["SBL"]["breaks_without_one"]), "SBLGNT_capitals_where_we_have_no_break": rate(K["SBL"]["capitals_where_we_have_no_break"]),
                 "RP_our_breaks_at_a_capital": rate(K["RP"]["breaks_at_a_capital"]), "RP_capitals_where_we_have_no_break": rate(K["RP"]["capitals_where_we_have_no_break"]),
                 "our_passages_that_begin_at_a_removed_WEB_mark": rate(K["web_marks_repeated_inside_a_speech"]["passages_of_ours_that_begin_at_one"]), "all_our_breaks": rate(sorted(our, key=key))}
Path(sys.argv[5]).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
md = ["# Acts: the two blind readers against our rows (counts and marks only; nothing ruled)", ""]
for k, x in o["verdicts"].items():
    md.append("## " + k.replace("_", " ")); md += ["- %s %s: Sonnet %s, Fable %s; proposed S %s F %s" % (e["id"], e["span"], e["sonnet"], e["fable"], e["proposed"]["sonnet"], e["proposed"]["fable"]) for e in x]; md.append("")
for k, x in o["first_divisions"].items():
    md.append("## %s (%d)" % (k.replace("_", " "), len(x))); md += ["- %s: Sonnet %s, Fable %s; %s" % (e["at"], e["sonnet"], e["fable"], ", ".join(e["marks"])) for e in x]; md.append("")
md.append("## capitals"); md += ["- %s: %s" % (k, json.dumps(v)) for k, v in o["capitals"].items() if k != "note"]
Path(sys.argv[6]).write_bytes(("\n".join(md) + "\n").encode("utf-8")); print(json.dumps({k: len(v) for k, v in o["first_divisions"].items()}), json.dumps({k: len(v) for k, v in o["verdicts"].items()}))
# the text files' edges: the break of ours just before each file's first and last verse (named; not counted as independent agreement)
TX = []
for t in sorted((SP / "Acts/review/r1/texts").glob("T[0-9][0-9].md")):
    h = re.search(r"Acts (\d+:\d+)-(\d+:\d+)", t.read_text(encoding="utf-8").split("\n")[0])
    for v in (h[1], h[2]):
        b = [o for o in sorted(our, key=key) if key(o) <= key(v)]
        if b and b[-1] != "1:1": TX.append(b[-1])
TX = sorted(set(TX), key=key); rest = [v for v in sorted(our, key=key) if v not in TX]
o["text_file_edges"] = {"why": "each reader file begins 3-5 verses after one of our breaks and ends 2-4 verses after another, so a reader that guessed the pattern could find these breaks; they are named here and not counted as independent agreement", "places": TX,
                        "rate_at_these": rate(TX), "rate_at_our_other_breaks": rate(rest), "a_reader_cut_at_a_files_first_verse": False}
Path(sys.argv[5]).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
with open(sys.argv[6], "ab") as f: f.write(("\n## text-file edges (named; not counted as independent agreement)\n- places: %s\n- rate at these: %s\n- rate at our other breaks: %s\n- no reader cut at a file's first verse\n" % (", ".join(TX), json.dumps(rate(TX)), json.dumps(rate(rest)))).encode("utf-8"))
print("edges", len(TX), rate(TX), rate(rest))
