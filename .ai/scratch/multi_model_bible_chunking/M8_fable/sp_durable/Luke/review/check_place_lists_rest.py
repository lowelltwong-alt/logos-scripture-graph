"""R55, second net: place lists that check_place_lists.py's wording filter does not catch, and the claims that a mark does NOT stand somewhere. usage: check_place_lists_rest.py LUKE_DIR PLACES.json MARKS_OUT.json"""
import collections, json, re, sys
from pathlib import Path
L = Path(sys.argv[1]); P = {(e["id"], e["says"]) for e in json.load(open(sys.argv[2], encoding="utf-8"))["statements"]}
occ = {"rp": collections.defaultdict(set), "sbl": collections.defaultdict(set)}
for l in open(L / "lexical/luke_words.v1.jsonl", encoding="utf-8"):
    r = json.loads(l)
    for g in r.get("lexeme_keys") or []: occ[r["witness"]][g].add(tuple(map(int, r["ref"].split(".")[1:])))
REF = re.compile(r"(?<![\d:.])(\d{1,2})[:.](\d{1,3})(?:-(?:(\d{1,2}):)?(\d{1,3}))?(?![\d:])"); nG = ok = 0; W = []; M = []
for r in (json.loads(l) for l in (L / "close/rows_final.v1.jsonl").read_text(encoding="utf-8").split("\n") if l):
    for f, x in r.items():
        if f.startswith("writer") or f in ("decision_id", "span", "boundary_evidence_refs", "strong_or_hebrew_tags_used"): continue
        for s in ([str(y) for y in x] if isinstance(x, list) else re.split(r"(?<=[.)])\s+(?=[A-Z\d“])", x) if isinstance(x, str) else []):
            if re.search(r"pilcrow|paragraph|\bsigns?\b", s) and re.search(r"\bno\b|\bnone\b|\bnot\b|neither|nothing|without|silent|next|first|last|only", s): M.append((r["decision_id"][-3:], f[:5], s))
            if (r["decision_id"], s) in P: continue
            G = re.findall(r"\bG\d{4}[A-Z]?", s); rs = [(int(m[1]), int(m[2])) for m in REF.finditer(s) if not m[4]]
            if G and rs:
                nG += 1; miss = [v for v in rs if not any(v in occ["rp"][g] or v in occ["sbl"][g] for g in G)]
                if miss: print("G", r["decision_id"][-3:], f[:5], [("%d:%d" % v) for v in miss], "|", s[:230])
                else: ok += 1
            elif len(rs) >= 2 and re.search(r"\b(?:word|verb|noun|names?|term|phrase|formula|title|command|pronoun|particle|address|vocative|greeting|refrain|question)\b", s): W.append((r["decision_id"][-3:], f[:5], s))
print(nG, "more with a number,", ok, "hold;", len(W), "more in English;", len(M), "mark claims of absence")
Path(sys.argv[3]).write_text(json.dumps(M, ensure_ascii=False), encoding="utf-8")
for i, f, s in W: print(i, f, "|", re.sub(r"\s?\[?(?:rp|sbl|web):Luke\.(\d+)\.(\d+)\]?", r" {\1:\2}", s)[:200])
