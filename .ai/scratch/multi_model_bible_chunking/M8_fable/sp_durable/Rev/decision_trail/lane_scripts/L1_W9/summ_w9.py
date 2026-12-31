"""Summarise tool outputs in OUT work (reads only files in work)."""
import json, collections, re

W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W9\work"


def walk(o, path, out):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, path + "." + k, out)
    elif isinstance(o, list):
        out.append((path, len(o), o[:3]))
        for i, v in enumerate(o[:0]):
            walk(v, path, out)


rep = json.load(open(W + r"\W9_rows.jsonl.validator_report.json", encoding="utf-8"))
print("REPORT top keys:", list(rep.keys()))
print("SUMMARY", json.dumps(rep.get("summary"), ensure_ascii=False)[:600])
for name in ("web_quotes", "universals", "register"):
    m = rep[name]
    print("== MEMBER", name, "keys:", list(m.keys()) if isinstance(m, dict) else type(m).__name__)
    if isinstance(m, dict):
        for k, v in m.items():
            if isinstance(v, list):
                kinds = collections.Counter()
                for it in v:
                    if isinstance(it, dict):
                        kinds[str(it.get("rule") or it.get("kind") or it.get("check") or it.get("type") or it.get("flag") or sorted(it.keys())[:3])] += 1
                    else:
                        kinds[str(it)[:90]] += 1
                print("   ", k, "len", len(v), "kinds:", kinds.most_common(8))
                for it in v[:2]:
                    print("      e.g.", json.dumps(it, ensure_ascii=False)[:420])
            elif isinstance(v, dict):
                print("   ", k, json.dumps(v, ensure_ascii=False)[:500])
            else:
                print("   ", k, str(v)[:300])
raise SystemExit(0)
print("SUMMARY", json.dumps(rep.get("summary"), ensure_ascii=False)[:600])
for name in ("web_quotes", "universals", "register"):
    m = rep[name]
    print("== MEMBER", name, "keys:", list(m.keys()) if isinstance(m, dict) else type(m).__name__)
    if isinstance(m, dict):
        for k, v in m.items():
            if isinstance(v, list):
                kinds = collections.Counter()
                for it in v:
                    if isinstance(it, dict):
                        kinds[str(it.get("rule") or it.get("kind") or it.get("check") or it.get("type") or it.get("flag") or sorted(it.keys())[:3])] += 1
                    else:
                        kinds[str(it)[:90]] += 1
                print("   ", k, "len", len(v), "kinds:", kinds.most_common(8))
                for it in v[:2]:
                    print("      e.g.", json.dumps(it, ensure_ascii=False)[:420])
            elif isinstance(v, dict):
                print("   ", k, json.dumps(v, ensure_ascii=False)[:500])
            else:
                print("   ", k, str(v)[:300])
raise SystemExit(0)
members = rep.get("members") or rep.get("checks") or {}
print("member keys:", list(members.keys()) if isinstance(members, dict) else type(members))
tf = rep.get("triage_flags")
if isinstance(tf, list):
    c = collections.Counter()
    samples = collections.defaultdict(list)
    for f in tf:
        s = json.dumps(f, ensure_ascii=False)
        key = (f.get("member") or f.get("check") or "?") if isinstance(f, dict) else "?"
        rule = (f.get("rule") or f.get("kind") or f.get("code") or f.get("type") or "") if isinstance(f, dict) else ""
        c[(key, rule)] += 1
        if len(samples[(key, rule)]) < 2:
            samples[(key, rule)].append(s[:330])
    for k, n in c.most_common():
        print("TRIAGE", k, n)
        for s in samples[k]:
            print("    ", s)
else:
    print("triage_flags type:", type(tf).__name__, str(tf)[:300])
for name in ("web_quotes", "universals", "register"):
    m = members.get(name) if isinstance(members, dict) else None
    if m is not None:
        print("MEMBER", name, json.dumps(m, ensure_ascii=False)[:900])

txt = open(W + r"\citsweep_out.txt", encoding="utf-8", errors="replace").read()
try:
    cs = json.loads(txt[txt.index("{"):])
    print("CITSWEEP keys:", list(cs.keys()))
    for k, v in cs.items():
        if isinstance(v, list):
            print("  ", k, len(v), json.dumps(v[:2], ensure_ascii=False)[:300])
        elif not isinstance(v, dict):
            print("  ", k, v)
        else:
            print("  ", k, json.dumps(v, ensure_ascii=False)[:300])
except Exception as e:
    print("citsweep parse error", e, txt[:400])
sw = open(W + r"\sweep_out.txt", encoding="utf-8", errors="replace").read()
print("SWEEP lines:", len(sw.splitlines()))
for ln in sw.splitlines():
    if re.search(r"20[.:]3|byte|accent|skeleton|total|hits", ln, re.I):
        print("  ", ln[:200])
