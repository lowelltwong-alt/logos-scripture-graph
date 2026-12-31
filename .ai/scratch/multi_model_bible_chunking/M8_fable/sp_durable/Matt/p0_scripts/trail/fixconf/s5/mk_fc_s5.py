#!/usr/bin/env python3
"""Sitting 5 of Matthew's confirm lane FC: the two row fields whose confirm run (sitting 1) had also been shown the older words in another item of its papers
(093 strongest_rejected_alternative, 099 boundary_rationale; checks/r259/who_confirmed.v1.json, R259 point 2). A fresh reader gets the words in force and the same witness lines, and nothing else.
Item ids, words and witness lines are those of packets.v1. Checked here: the words are those of the rows in force, every witness line stands so in today's texts, and no older words are in the packet.
Run from sp_durable:  mk_fc_s5.py OUTDIR      (OUTDIR must not exist)"""
import json, os, re, sys
OUT = sys.argv[1]; PK = "Matt/decision_trail/readers/fixconf/packets.v1"; R = "Matt/review/r1/"
WANT = {"R003": ("M8-Matt-093", "strongest_rejected_alternative"), "R005": ("M8-Matt-099", "boundary_rationale")}
if os.path.exists(OUT): sys.exit("STOPPED: %s exists" % OUT)
rd = lambda p: open(p, encoding="utf-8").read()
rows = lambda n: {r["decision_id"]: r for r in map(json.loads, filter(str.strip, rd(R + n).split("\n")))}
now, was = rows("rows_fixed.b8.jsonl"), rows("rows_fixed.b6.jsonl")
sys.path.insert(0, "Matt/tools"); import matt_lib  # noqa: E402
W = matt_lib.load_witnesses(); KEY = {"RP": "rp", "SBLGNT": "sbl", "WEB": "web"}
words = lambda s: re.findall(r"\w+", s.lower()); grams = lambda s: {" ".join(words(s)[i:i + 5]) for i in range(len(words(s)) - 4)}
blocks = re.split(r"(?m)^(?=### )", rd(PK + "/sitting_1_part_1.md")); got = []; n = 0
for i, (d, f) in WANT.items():
    b = [x for x in blocks if x.startswith("### %s |" % i)]; assert len(b) == 1 and d[-3:] in b[0].split("\n")[0] and f in b[0].split("\n")[0], i
    t, w = b[0].split("\nNOW:\n", 1)[1].split("\nWITNESS:\n", 1); assert t.strip() == now[d][f].strip() != was[d][f].strip(), i + ": not the words in force"
    for l in w.strip().split("\n"):
        m = re.fullmatch(r"- (RP|SBLGNT|WEB) (\d+):(\d+): (.*)", l); assert m, (i, l[:80])
        v = W[KEY[m[1]]][(int(m[2]), int(m[3]))]; v = v if isinstance(v, str) else v["text"]; assert " ".join(v.split()) == " ".join(m[4].split()), (i, l[:60], v[:80]); n += 1
    old = grams(was[d][f]) - grams(now[d][f]); left = old & grams(b[0]); assert old and not left, (i, len(old), sorted(left)[:3]); got.append(b[0].rstrip("\n"))
it = json.loads(rd(PK + "/items.json")); L = it["items"] if isinstance(it, dict) else it; keep = [x for x in L if (x.get("id") or x.get("item")) in WANT]; assert len(keep) == 2, [list(L[0])]
for x in keep: x["sitting"] = 5; x["part"] = 1
os.makedirs(OUT)
open(OUT + "/sitting_5_part_1.md", "w", encoding="utf-8", newline="\n").write("\n\n".join(got) + "\n")
open(OUT + "/items.json", "w", encoding="utf-8", newline="\n").write(json.dumps({**{k: v for k, v in it.items() if k != "items"}, "items": keep} if isinstance(it, dict) else keep, ensure_ascii=False, indent=1) + "\n")
print("2 items, %d witness lines, all as in today's texts; no older words" % n)
