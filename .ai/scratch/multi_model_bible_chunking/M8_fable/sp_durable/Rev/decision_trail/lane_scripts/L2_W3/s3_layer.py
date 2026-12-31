# -*- coding: utf-8 -*-
"""Print the layer rows each step-8 claim concerns; plus a few byte measures. Writes nothing."""
import json, os, re, collections
from common import *
from claims import C

def brief(w):
    pd = w["parse_decoded"]; v = pd.get("value") or {}
    extra = {k: pd[k] for k in pd if k not in ("value", "tier", "src", "key", "summary", "line")}
    s = "%s|%s|%s|%s|dec[%s %s]|lem=%s[%s %s]|str=%s[%s]" % (w["id"], w["token"], w["parse_code"].get("value"), ",".join("%s=%s" % kv for kv in v.items()), pd.get("tier"), pd.get("src"), w["lemma"].get("value"), w["lemma"].get("tier"), w["lemma"].get("src"), w["strongs"].get("value"), w["strongs"].get("tier"))
    if extra: s += "|EXTRA " + json.dumps(extra, ensure_ascii=False)[:200]
    s += "|keys=%s" % w.get("lexeme_keys")
    if w.get("contested_keys"): s += "|contested=%s" % w["contested_keys"]
    return s
seen = set(); bad = 0
for cid, row, field, a, b, toks in C:
    try: t = claim_text(row, field, a, b)
    except KeyError as e: print("!! TEXT", cid, e); bad += 1; continue
    print("== %s %s %s :: %s" % (cid, row, field, t[:150]))
    for spec in toks:
        try: w = find_tok(spec)
        except KeyError as e: print("   !! TOK", e); bad += 1; continue
        if w["id"] in seen: print("   (seen) " + w["id"]); continue
        seen.add(w["id"])
        print("   " + brief(w))
        tw = (w.get("twin") or {}).get("value")
        if tw and tw in words:
            x = words[tw]; print("      twin " + brief(x))
        else: print("      twin none")
        for k in w.get("lexeme_keys") or []:
            print("      gloss %s %s" % (k, json.dumps(tbesg_gloss(k), ensure_ascii=False)[:230]))
print("bad", bad, "tokens", len(seen))

print("#### measures")
for wit in ("rp", "sbl"):
    for ref in ("4.9", "4.10", "5.7"):
        ws = [w for i, w in words.items() if i.startswith("%s:Rev.%s:" % (wit, ref))]
        print(wit, ref, "words", len(ws), "with key G3004:", [w["token"] for w in ws if "G3004" in (w.get("lexeme_keys") or [])], "with key G0975:", [w["token"] for w in ws if "G0975" in (w.get("lexeme_keys") or [])])
print("refs covered by extract:", sorted({w["ref"] for w in words.values()}, key=lambda r: tuple(map(int, r.split(".")[1:])))[0], "...", len({w["ref"] for w in words.values()}), "has 6.1:", any(w["ref"] == "Rev.6.1" for w in words.values()), "has 3.22:", any(w["ref"] == "Rev.3.22" for w in words.values()))
# verse-initial word of each verse in window: connective census
for (c, v) in [(4, 1), (4, 2), (4, 9), (4, 10), (5, 1), (5, 2), (5, 6), (5, 11), (5, 14)]:
    w0 = words.get("rp:Rev.%d.%d:0" % (c, v)); w1 = words.get("rp:Rev.%d.%d:1" % (c, v))
    print("head %d:%d %s[%s] %s[%s]" % (c, v, w0["token"], w0["parse_code"]["value"], w1["token"], w1["parse_code"]["value"]))
rep = json.load(open(os.path.join(WORK, "W3_rows.jsonl.validator_report.json"), encoding="utf-8"))
print("report keys:", list(rep.keys()))
def summarize(o, depth=0, name=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, (dict, list)) and depth < 2: print("  " * depth + str(k), type(v).__name__, len(v)); summarize(v, depth + 1, k)
            else: print("  " * depth + str(k), repr(v)[:160])
    elif isinstance(o, list):
        for e in o[:3]: print("  " * depth + "- " + json.dumps(e, ensure_ascii=False)[:300])
summarize(rep.get("checks", rep).get("register", {}) if isinstance(rep.get("checks", rep), dict) else {})
print("#### citation sweep output")
print(open(os.path.join(WORK, "t_cit.txt"), encoding="utf-8").read()[:500])
print("#### strategy seam grade lines")
n = 0
for i, l in enumerate(open(os.path.join(SP, r"Rev\book_strategy_Rev.md"), encoding="utf-8").read().split("\n"), 1):
    if re.match(r"\| P1[123] ", l) or re.search(r"voice of 1:10|three to nine|over-split", l):
        n += 1
        if n <= 9: print("  S%d %s" % (i, l[:520]))
