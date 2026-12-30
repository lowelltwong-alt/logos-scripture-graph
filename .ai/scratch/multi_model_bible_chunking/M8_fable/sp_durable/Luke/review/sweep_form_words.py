"""Class sweep after the judge's finding at 21:19 (a command called a promise, from the WEB's wording). For each sentence of the rows that calls named verses a promise, command, order, wish, question or blessing-to-come,
print the moods and tenses of the RP verbs in those verses when they do not fit the word. A person reads each hit. usage: sweep_form_words.py ROWS WORDS OUT"""
import collections, json, re, sys
V = collections.defaultdict(list)
for l in open(sys.argv[2], encoding="utf-8"):
    w = json.loads(l); k = {a: str(b) for a, b in w.items()}; s = json.dumps(w, ensure_ascii=False); m = re.search(r"\bV-(\w+)-(\w+)", s); r = re.search(r"\b(\d+)[.:](\d+)\b", str(w.get("ref") or w.get("verse") or s))
    if m and r and ("rp" in s[:400].lower()): V[(int(r[1]), int(r[2]))].append(m[1])
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]; H = []; n = 0
imp = lambda t: bool(re.search(r"M$", t)); fut = lambda t: t.lstrip("2").startswith("F"); sub = lambda t: t.endswith("S")  # noqa: E731
for r in rows:
    for k, v in r.items():
        for s in ([v] if isinstance(v, str) else v if isinstance(v, list) else []):
            for q in re.split(r"(?<=[.;])\s+(?=[A-ZΑ-Ω\"0-9])", str(s)):
                x = re.sub(r"“[^”]*”", "", q)
                for word, ok in (("promise", lambda T: any(fut(t) or sub(t) for t in T)), ("command", lambda T: any(imp(t) or sub(t) or fut(t) for t in T)), (r"\border(?:s|ed)?\b(?! of)", lambda T: any(imp(t) or sub(t) for t in T))):
                    if not re.search(word, x): continue
                    C = sorted({(int(a), int(b)) for a, b in re.findall(r"\b(\d+)[:.](\d+)\b", x)}); n += 1; bad = [c for c in C if c in V and not ok(V[c])]
                    if C and bad: H.append((r["decision_id"][-3:], k, word, ["%d:%d %s" % (*c, ",".join(V[c])) for c in bad], q))
open(sys.argv[3], "w", encoding="utf-8", newline="\n").write("\n".join("%s %s %s %s | %s" % h for h in H) + "\n"); print("verses with verbs:", len(V), "sentences:", n, "hits:", len(H))
for h in H: print(h[0], h[1][:12], h[2][:8], "; ".join(h[3])[:90], "|", h[4][:200])
