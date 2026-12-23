"""Build the papers of confirm lane KC1 (the one blind confirm run that the coordinating session ordered on 2026-12-21 for the corrected record): three packets that give the parts whole with their neighbours, the records, the search script, the map, the brief and the launch message; then run the launch check. It launches nothing. The papers name no earlier finding and do not say what changed.
usage: mk_KC1.py HEB_FOLDER HEB_TREE LANE_FOLDER"""
import hashlib, importlib.util, json, re, shutil, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); H, T, L = (Path(x).resolve() for x in sys.argv[1:4]); SP = H.parent; M8 = SP.parent; HERE = Path(__file__).resolve().parent; MODEL = "claude-sonnet-5-5"; sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
def die(m): raise SystemExit("mk_KC1: REFUSED: " + m)
I, O = L / "in", L / "out"; O.mkdir(parents=True, exist_ok=True); I.mkdir(parents=True, exist_ok=True)
if any(O.iterdir()): die("the out folder is not empty")
for p in I.glob("P*.md"): p.unlink()
J = lambda p: json.loads(Path(p).read_bytes()); g = J(T / "decision_trail/greek_disagreements.v7.json"); D = J(T / "disputes.json"); md = (T / "DISPUTES_Heb.md").read_text(encoding="utf-8").split("\n"); rows = [json.loads(l) for l in (T / "review/Heb_rows.v3.jsonl").read_text(encoding="utf-8").split("\n") if l]
BAN = re.compile(r"\bK3\b|v6 said|v6 had|v7_change|corrected 2026-12-21|four labels|changes of wording in 12\b")  # K3 and what was fixed after it; the earlier record checks K1 and K2 are part of the record
items = g["pairs"][25:28]; assert [p["verse"] for p in items] == ["Heb.13.15", "Heb.13.17", "Heb.13.22"] or len(items) == 3
p1 = ["# P01: three words the two Greek editions parse differently", "", "Below are items 26, 27 and 28 of the word list `greek_disagreements.v7.json`, each whole as it is saved. The list holds every word that the Robinson-Pierpont Byzantine text and SBLGNT spell the same or nearly so but parse differently.", "",
      "TO CHECK: every statement in all three items: the verse, each edition's word, code and reading, the row and span named, the answer in `boundary_rests_on_it`, every line of `rests_said_by`, and every entry of `word_search_v7` (a quote must stand in the record named, at the place named, in those words; a Strong's number must be the one the word layer gives for that word at that verse).", ""]
for n, p in zip((26, 27, 28), items): p1 += ["## Item %d" % n, "", "```json", json.dumps(p, ensure_ascii=False, indent=1), "```", ""]
end = next(i for i, l in enumerate(md) if l.startswith("## ")); p2 = ["# P02: the opening of DISPUTES_Heb.md", "", "Below are the lines of `DISPUTES_Heb.md` from its first line to the first numbered section, as they are saved.", "", "TO CHECK: every statement in the paragraph that begins \"This is the record of every dispute\". Read the paragraphs after it too: they stand next to it, and a statement there may bear on it.", "", "````markdown"] + md[:end] + ["````", ""]
def span(d):
    r = next(r for r in rows if d in json.dumps(r)); return next(v for v in r.values() if isinstance(v, str) and re.fullmatch(r"Heb\.\d+\.\d+-Heb\.\d+\.\d+", v))
cv = lambda s: re.sub(r"Heb\.(\d+)\.(\d+)", r"\1:\2", s)
p3 = ["# P03: three entries of the disputes record, with their sections", "", "Below are the entries of `disputes.json` for M8-Heb-041, M8-Heb-042 and M8-Heb-043, each whole as it is saved, and the section of `DISPUTES_Heb.md` for each, whole.", "", "TO CHECK: every statement in the entry and in the section of M8-Heb-042. The entries and sections of M8-Heb-041 and M8-Heb-043 stand next to it: check every statement in them too.", ""]
for d in ("M8-Heb-041", "M8-Heb-042", "M8-Heb-043"):
    e = next(x for x in D["entries"] if x["decision_id"] == d); h = "### " + cv(span(d)); a = [i for i, l in enumerate(md) if l.strip() == h]
    if not a: die("no section headed " + h)
    p3 += ["## %s (%s)" % (d, cv(span(d))), "", "### The entry in disputes.json", "", "```json", json.dumps(e, ensure_ascii=False, indent=1), "```", ""]
    for k, i in enumerate(a, 1):
        part = next(l for l in reversed(md[:i]) if l.startswith("## ")); z = next((j for j in range(i + 1, len(md)) if md[j].startswith(("### ", "## "))), len(md))
        p3 += ["### Its section %d of %d in DISPUTES_Heb.md, under \"%s\"" % (k, len(a), part[3:]), "", "````markdown"] + md[i:z] + ["````", ""]
P = {"P01.md": (p1, ["word 26", "word 27", "word 28"]), "P02.md": (p2, ["the opening"]), "P03.md": (p3, ["M8-Heb-041", "M8-Heb-042", "M8-Heb-043"])}
for n, (t, _) in P.items():
    s = "\n".join(t); bad = BAN.findall(s)
    if bad: die("%s names an earlier finding or a change: %s" % (n, sorted(set(bad))[:5]))
    (I / n).write_bytes(s.encode("utf-8"))
(I / "records").mkdir(exist_ok=True); [p.unlink() for p in (I / "records").iterdir()]
RECS = ["review/Heb_rows.v3.jsonl", "decision_trail/readers/RF/review_RF.json", "decision_trail/readers/RS/review_RS.json", "decision_trail/readers/C1/confirm_C1.json", "decision_trail/readers/C2/confirm_C2.json", "decision_trail/readers/C3/confirm_C3.json", "decision_trail/readers/B1/division_B1.json", "decision_trail/readers/B1/verse_numbers_B1.v1.json", "decision_trail/request_origin.v3.json", "fable_end_review/label_corrections.v2.json", "disputes.json", "DISPUTES_Heb.md", "NOTES.md", "Heb_rp.txt", "Heb_sbl.txt", "Heb_web_clean.txt"]
for r in RECS:
    src = T / r if (T / r).exists() else H / r; b = src.read_bytes()
    if b"\r" in b: die("CR bytes in " + r)
    if BAN.search(b.decode("utf-8")) and r.endswith(("disputes.json", "DISPUTES_Heb.md", "NOTES.md")): die("a record names an earlier finding: " + r)
    (I / "records" / Path(r).name).write_bytes(b)
vs = {p["verse"] for p in items}; wl = [l for l in (H / "lexical/heb_words.v1.jsonl").read_text(encoding="utf-8").split("\n") if l and json.loads(l)["ref"] in vs]; (I / "records/words_layer_extract.jsonl").write_bytes(("\n".join(wl) + "\n").encode("utf-8")); RECS.append("words_layer_extract.jsonl")
shutil.copyfile(HERE / "search.py", I / "search.py")
C = SP / "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md"; files = {n: {"sha256": sha(I / n), "bytes": (I / n).stat().st_size, "lines": len(t), "decisions": dd} for n, (t, dd) in P.items()}
M = {"schema": "m8_heb_kc1_map.v1", "lane": "KC1", "rows_sha256": sha(T / "review/Heb_rows.v3.jsonl"), "disputes_sha256": sha(T / "disputes.json"), "words_sha256": sha(T / "decision_trail/greek_disagreements.v7.json"), "readable_sha256": sha(T / "DISPUTES_Heb.md"), "decisions": [d for _, dd in P.values() for d in dd], "files": files}
(L / "map_KC1.v1.json").write_bytes((json.dumps(M, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
pins = ["| `IN\\%s` | `%s` |" % (n, files[n]["sha256"]) for n in P] + ["| `IN\\search.py` | `%s` |" % sha(I / "search.py")] + ["| `IN\\records\\%s` | `%s` |" % (Path(r).name, sha(I / "records" / Path(r).name)) for r in RECS] + ["| `SP\\campaign\\%s` | `%s` |" % (C.name, sha(C))]
t = (HERE / "BRIEF_KC1.template.md").read_text(encoding="utf-8")
for k, v in {"MODEL": MODEL, "OUT": str(O), "IN": str(I), "CONTRACT": str(C), "CONTRACT_SHA": sha(C), "PINS": "\n".join(pins) + "\n\n`SP` stands for `%s`. The contract is the only file there that you may open." % SP, "DISPUTES_SHA": M["disputes_sha256"], "ROWS_SHA": M["rows_sha256"]}.items(): t = t.replace("{{%s}}" % k, v)
if "{{" in t or BAN.search(t): die("a placeholder is left, or the brief names an earlier finding")
(I / "BRIEF_KC1.md").write_bytes(t.encode("utf-8"))
s = importlib.util.spec_from_file_location("lcl", H / "p0_scripts/launch_check_lean.py"); lcl = importlib.util.module_from_spec(s); s.loader.exec_module(lcl); lmc = lcl.load()
m = (H / "writer_lanes/launch_message_W8.txt").read_bytes().decode("utf-8"); wb = re.search(r"^BRIEF: (\S.*?) sha256 ([0-9a-f]{64})$", m, re.M); wo = re.search(r"^EFFICIENCY-OUT: (.+?)\r?$", m, re.M)
for a, b in [("dividing the book into candidate reading units (chunk rows) with byte-cited boundary evidence", "checking the saved record of why each candidate reading unit of the book was divided as it was"), ("Every role runs on claude-opus-5-5, as a recorded grader_fallback (OW-25).", lmc.lane_sentence("Heb", lcl.ROLE, MODEL, M8)), (wb.group(0), "BRIEF: %s sha256 %s" % (I / "BRIEF_KC1.md", sha(I / "BRIEF_KC1.md"))), (wo.group(0), "EFFICIENCY-OUT: %s" % O)]:
    if m.count(a) != 1: die("%d matches for %r" % (m.count(a), a[:50]))
    m = m.replace(a, b)
(I / "launch_message_KC1.txt").write_bytes(m.encode("utf-8")); p = subprocess.run([sys.executable, "-B", str(H / "p0_scripts/launch_check_lean.py"), "--book", "Heb", "--message", str(I / "launch_message_KC1.txt"), "--lane-model", MODEL], capture_output=True, text=True, encoding="utf-8")
r = json.loads(p.stdout); print(json.dumps({"packets": {n: f["bytes"] for n, f in files.items()}, "records": len(RECS), "brief_sha256": sha(I / "BRIEF_KC1.md"), "message_sha256": sha(I / "launch_message_KC1.txt"), "check": r["verdict"], "gaps": r["gaps"]}, indent=1)); sys.exit(p.returncode)
