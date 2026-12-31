"""Does a description tied to a verse fit that verse? Read-only. For every text field of every row, two forms are tested:
  AFTER   "C:V, <clause>" or "C:V (<clause>)" or "at C:V <clause>": the clause up to the next . ; : ) or 80 characters;
  BEFORE  "the <words> of C:V" / "the <words> at C:V" / "the <words> in C:V": up to 40 characters before the verse.
The clause's content words (4 letters or more, no process words) are cut to 5-letter stems; it fits if one stem stands in the WEB text of that verse (WEB, as the rows'
English is drawn from it) or among the glosses of a word of that verse in the lemma layer. A clause with no content word is skipped. A hit is a candidate to read:
paraphrase gives false alarms. A sentence with Greek in «» right after the verse is skipped (the quotation itself shows the place). Prints counts and the first hits; writes all.
usage: check_scene_words.py ROWS.jsonl ACTS_DIR OUT.json"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); rows = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n") if l]; A = Path(sys.argv[2])
sys.path.insert(0, str(A / "tools")); import acts_lib  # noqa: E402
W = acts_lib.load_witnesses(); web = W["web"]
GL = {}
for l in open(A / "lexical/acts_lemmas.v1.jsonl", encoding="utf-8"):
    k = re.sub(r"^G0*", "G", json.loads(l).get("key", "")); GL[k] = " ".join(re.findall(r'"gloss":\s*"([^"]*)"', l)).lower()
vg = collections.defaultdict(str)
for l in open(A / "lexical/acts_words.v1.jsonl", encoding="utf-8"):
    w = json.loads(l); v = tuple(int(x) for x in w["ref"].split(".")[1:])
    for g in (w.get("strongs") or {}).get("value") or []: vg[v] += " " + GL.get(re.sub(r"^G0*", "G", g), "")
STOP = set("""that this with from which where when then than they them their there these those were been being have here into upon over under after before about would could
should while again also only both each other such some more most very same just even still never ever once whom whose what said says tells told shows names named makes made
verse verses seam seams unit units edition editions text texts row rows sign signs mark marks pilcrow paragraph paragraphs reading readings word words phrase clause sentence
both side sides edge edges rival break breaks passage passages chapter chapters book scene scenes speech speeches account frame narrator narrative line lines start starts
first last next later earlier opens closes begins ends opening closing measured reported inferred assumed extracted transcribed unavailable","""
.replace(",", " ").split())
REF = re.compile(r"(?<![\d:.G])(\d{1,2}):(\d{1,2})(?![\d:])")
def stems(t): return {w[:5].lower() for w in re.findall(r"[A-Za-z]{4,}", t) if w.lower() not in STOP and not w.isupper()}
def texts(x, path=""):
    if isinstance(x, str): yield path, x
    elif isinstance(x, list):
        for i, y in enumerate(x): yield from texts(y, "%s[%d]" % (path, i))
    elif isinstance(x, dict):
        for k, y in x.items(): yield from texts(y, "%s.%s" % (path, k) if path else k)
hits, tested = [], 0
for r in rows:
    for f, t in texts({k: v for k, v in r.items() if k not in ("decision_id", "span", "provenance", "strong_or_hebrew_tags_used", "boundary_evidence_refs")}):
        for m in REF.finditer(t):
            v = (int(m[1]), int(m[2]))
            if v not in web: continue
            rest = t[m.end():m.end() + 100]
            if re.match(r"\s*[,(]?\s*«|\s*\(rp:|\s*\(sbl:|\s*[-–/]", rest): continue
            a = re.match(r"(?:,\s*|\s*\(|\s+)([^.;:)«]{0,80})", rest); after = a[1] if a else ""
            b = re.search(r"\bthe ([^.;:,()«»]{3,40}) (?:of|at|in) $", t[max(0, m.start() - 48):m.start()]); before = b[1] if b else ""
            for form, clause in (("AFTER", after), ("BEFORE", before)):
                st = stems(re.sub(r"\b(?:in|on|at|of|to|by|and|the|a|an|as|for|is|are|was|his|her|its)\b", " ", clause))
                if not st: continue
                tested += 1; hay = (web[v] + " " + vg[v]).lower()
                if not any(s in hay for s in st): hits.append({"row": r["decision_id"], "field": f, "verse": "%d:%d" % v, "form": form, "clause": clause.strip()[:90], "web": web[v][:140], "context": t[max(0, m.start() - 60):m.end() + 90]})
Path(sys.argv[3]).write_text(json.dumps({"tested": tested, "hits": hits}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"descriptions_tested": tested, "not_fitting_the_verse": len(hits), "rows_with_a_hit": len({h["row"] for h in hits})}))
for h in [h for h in hits if h["row"] in ("M8-Acts-112", "M8-Acts-013", "M8-Acts-019", "M8-Acts-007")]: print("KNOWN", h["row"][-3:], h["verse"], h["form"], "|", h["clause"][:80])
for h in hits[:20]: print(h["row"][-3:], h["verse"], h["form"], "|", h["clause"][:70], "| WEB:", h["web"][:70])
