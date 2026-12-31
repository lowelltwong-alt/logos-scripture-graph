import json, re, sys
M = {k[-3:]: v for k, v in json.load(open(sys.argv[1], encoding="utf-8")).items()}; F = json.load(open(sys.argv[2], encoding="utf-8")); F = {e["decision_id"][-3:]: e for e in (F["entries"] if isinstance(F, dict) else F)}
SPL = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]
for d in sys.argv[3].split():
    fx = F[d]["facts"]; c = {k: v["text"] for k, v in fx.items() if k.startswith("C")}
    for f in ("story", "still_open"):
        for s, q in zip(SPL(M[d][f]), M[d]["sources"][f]):
            if "confirm reader" in s:
                vs = re.findall(r"\d+:\d+", s); hit = {k: [m.group(0) for v in [t] for m in re.finditer(r"[^;.]{0,50}(?:%s)[^;.]{0,30}" % "|".join(map(re.escape, vs or ["xx"])), t)][:2] for k, t in c.items()}
                print("##", d, f, q, "|", s[:160]); print("   C facts:", {k: len(t) for k, t in c.items()}, json.dumps(hit, ensure_ascii=False)[:400])
