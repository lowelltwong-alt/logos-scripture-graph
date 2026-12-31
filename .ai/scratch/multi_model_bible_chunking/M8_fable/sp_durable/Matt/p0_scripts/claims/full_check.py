"""R55, fourth pass: a list that reads as complete ("stands at 21:1, 26:30 in RP Matthew") although it never says ONLY. For each "stands / occurs / recurs / appears / found / comes / is named at LIST": the Strong's number or the
quoted phrase nearest before the verb, all its places by dictionary word, and which are not in the list. usage: full_check.py SP_MATT ROWS.jsonl OUT.jsonl"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); av = sys.argv; sys.argv = av[:2]; sys.path.insert(0, str(Path(__file__).parent)); import edition_check as e, occ_check as o, phrase_check as p
V = re.compile(r"\b(?:stands?|standing|occurs?|recurs?|appears?|found|comes?|named|returns?|used|places(?: are)?|occurrences?,|is|are|it has|counts?) (?:\w+ ){0,5}?(?:at |in |, )?" + e.L); HEDGE = re.compile(r"among|also|again|includ|with |of its|of the \w+ times|out of|in chapter|in the chapter|within|in this|here|such as|as at|first|earlier|later|for example", re.I)
out = []; n = 0; srt = lambda S: sorted(S, key=lambda v: e.idx[v])
for r in map(json.loads, filter(None, Path(av[2]).read_text(encoding="utf-8").split("\n"))):
    a, b = [x.replace("Matt.", "").replace(".", ":") for x in r["span"].split("-")]; inside = set(e.order[e.idx[a]:e.idx[b] + 1])
    for f, s in o.leaves(r):
        if f == "strong_or_hebrew_tags_used": continue
        for t in re.split(r"(?<=[.;])\s+(?=[A-Zα-ωΑ-Ω\"“])", s):
            u = re.sub(r"\((?:rp|sbl|web):[^)]*\)", "", re.sub(r"\((?:REPORTED|INFERRED|UNAVAILABLE|MEASURED|EXTRACTED)[^)]*\)", "", t)); u = re.sub(r"(?:rp|sbl|web):Matt\.\d+\.\d+ ?(?=[\"“(,.;]|G\d|$)", "", u); u = re.sub(r"(?:rp|sbl|web):Matt\.(\d+)\.(\d+)", r"\1:\2", u)
            for m in V.finditer(u):
                said = set(e.refs(m.group(1))); left = u[:m.start()]; g = re.findall(r"\bG\d{1,4}\b", left); q = re.findall(r"[\"“]([^\"”]*[Ͱ-Ͽἀ-῿][^\"”]*)[\"”]", left); g = g or re.findall(r"\bG\d{1,4}\b", u); q = q or re.findall(r"[\"“]([^\"”]*[Ͱ-Ͽἀ-῿][^\"”]*)[\"”]", u)
                if not said or not (g or q): continue
                n += 1; best = None
                for k in ([g[-1]] if g else []) + ([q[-1]] if q else []) + ([q[0]] if len(q) > 1 else []):
                    if k[0] == "G": G = "G%04d" % int(k[1:]); S_ = set(o.occ["rp"][G])
                    else:
                        w = e.key(re.sub("[%s]" % e.SIG, "", k)); w = w[1:] if len(w) > 2 and w[0] in ("εισ", "εν", "εκ", "επι", "προσ", "απο", "δια", "και", "τοτε") else w; A, B = p.find(" ".join(w)); S_ = set(A["rp"]) | set(B["rp"])
                    if said <= S_ and (best is None or len(S_) < len(best[1])): best = (k, S_)
                if best and best[1] - said - inside: out.append({"id": r["decision_id"], "field": f, "q": best[0], "said": srt(said), "also": srt(best[1] - said), "hedge": bool(HEDGE.search(u)), "s": t})
                elif not best: out.append({"id": r["decision_id"], "field": f, "q": None, "said": srt(said), "also": [], "hedge": True, "s": t, "unmatched": True})
Path(av[3]).write_bytes(("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n").encode("utf-8")); A = [x for x in out if not x.get("unmatched")]; print("lists", n, "with other places", len(A), "of them without a hedge", sum(not x["hedge"] for x in A), "not matched", len(out) - len(A)); seen = set()
for x in sorted(A, key=lambda x: x["hedge"]):
    k = (x["id"], x["q"], str(x["said"]))
    if k not in seen: seen.add(k); print("~" if x["hedge"] else "!", x["id"][-3:], x["q"][:36], x["said"][:7], "ALSO", x["also"][:8], "||", re.sub(r"\s*\((?:MEASURED|EXTRACTED)[^)]*\)", "", re.sub(r"(rp|sbl|web):Matt\.(\d+)\.(\d+)", r"\1:\2:\3", x["s"]))[:230])
