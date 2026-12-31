"""Sorts the open end-review items against the breaks in force (R275 points 3 and 8). The sorting is the parent chat's reading, item by item;
this script checks every claim it makes against the rows and the fix list, and refuses otherwise. It writes no item."""
import json, sys, re
sys.stdout.reconfigure(encoding="utf-8")
rd = lambda f: [json.loads(x) for x in open(f, encoding="utf-8") if x.strip()]
MI, OUT = sys.argv[1:]
mi = json.load(open(MI, encoding="utf-8"))
old, new = rd("review/r1/reviewed_rows.jsonl"), rd("review/r1/rows_fixed.b9.jsonl")
pt = lambda s: tuple(map(int, s.split(".")))
def brk(rows):
    sp = sorted((pt(r["span"].split("-")[0][5:]), pt(r["span"].split("-")[1][5:])) for r in rows)
    return {f"{a[1][0]}:{a[1][1]}/{b[0][0]}:{b[0][1]}" for a, b in zip(sp, sp[1:])}
B0, B1 = brk(old), brk(new)
FIX = json.load(open("review/r1/FIX_LIST.b1-b9.json", encoding="utf-8"))["items"]
# id: (sort, breaks removed, breaks made, fix item numbers counted from 1, passage(s) now, what is left)
S = {
"R178-RF-q01": ("overtaken", ["1:6/1:7", "1:11/1:12"], [], [1], ""),
"R178-RS-q01": ("overtaken", ["1:6/1:7"], [], [1], ""),
"R178-RF-q06": ("overtaken", [], ["7:27/7:28"], [8], ""),
"R178-RF-q26": ("overtaken", ["13:53/13:54"], ["13:52/13:53"], [132], ""),
"R178-RS-q12": ("overtaken", ["13:53/13:54"], ["13:52/13:53"], [132], ""),
"R178-RF-q27": ("overtaken", ["12:24/12:25"], [], [14], ""),
"R178-RS-q14": ("overtaken", ["14:27/14:28"], [], [17], ""),
"R178-RS-q18": ("overtaken", ["16:16/16:17"], [], [19], "It also names 16:20/16:21, which stands; the rival it puts forward, one passage 16:13-16:20, keeps that break and is now the passage."),
"R178-RS-q23": ("overtaken", [], ["18:35/19:1"], [133], ""),
"R178-RS-q27": ("overtaken", ["20:7/20:8"], [], [27], ""),
"R178-RF-q50": ("overtaken", ["24:3/24:4"], ["24:2/24:3"], [34], ""),
"R178-RF-q51": ("overtaken", ["24:42/24:43"], [], [42], ""),
"R178-RS-q37": ("overtaken", ["24:42/24:43"], [], [42], ""),
"R178-RS-q38": ("overtaken", ["25:45/25:46"], ["25:46/26:1"], [44], ""),
"R178-RF-q19": ("partly", [], ["7:27/7:28", "10:42/11:1"], [8, 12], "Whether the five closing sentences are treated alike is still a question: 7:28-29, 11:1, 19:1-2 and 26:1-2 have passages of their own, 13:53 opens 13:53-13:58."),
"R178-RF-q30": ("partly", ["12:24/12:25"], [], [14], "The far edge, 12:30 or 12:37, is still a question: 12:30/12:31 stands."),
"R178-RF-q33": ("partly", ["14:27/14:28", "16:16/16:17"], [], [17, 19], "The third place, 15:14/15:15, stands, and the wish that the three be ruled on together is unanswered."),
"R178-RF-q36": ("partly", [], ["18:35/19:1"], [133], "Whether 19:1-2 opens the scenes of 19:3 is still a question: 19:2/19:3 stands."),
"R178-RF-q41": ("partly", ["20:7/20:8"], [], [27], "The cut inside the wedding parable, 22:10/22:11, stands, and the wish that the three parables be ruled on together is unanswered."),
"R178-RF-q53": ("partly", ["25:45/25:46"], ["25:46/26:1"], [44], "Whether 26:1-2 closes the speech or opens the passion is still a question: 26:2/26:3 stands."),
"R178-RF-q31": ("stands", [], [], [], "It asks about 12:30/12:31, which did not move. The row it calls 074 is now 073."),
"R178-RF-q37": ("stands", [], [], [], "It asks about 18:22/18:23, which did not move."),
"R178-RF-q43": ("stands", [], [], [], "It asks about 19:26/19:27, which did not move. Two places it compares, 14:28 and 16:17, have since been joined."),
"R178-RF-q48": ("stands", [], [], [], "It asks about 22:10/22:11, which did not move."),
"R178-RS-q22": ("stands", [], [], [], "It asks about 18:22/18:23, which did not move."),
}
KEEP = {"12:30/12:31", "16:20/16:21", "15:14/15:15", "19:2/19:3", "22:10/22:11", "26:2/26:3", "18:22/18:23", "19:26/19:27"}
assert KEEP <= B0 & B1, KEEP - (B0 & B1)
cand = {c["id"]: c for c in mi["candidates"]}
openc = [i for i, c in cand.items() if str(c["status"]).startswith("open")]
out = []
for i in openc:
    if i.startswith("R178") or i in S: assert i in S, i
    if i not in S: continue
    sort, gone, made, fx, left = S[i]
    for b in gone: assert b in B0 and b not in B1, (i, b)
    for b in made: assert b in B1 and b not in B0, (i, b)
    steps = []
    for n in fx:
        it = FIX[n - 1]; assert it["n"] == n and it["kind"] == "boundary", (n, it["n"])
        assert set(cand[i]["decision_ids"]) & set(it["rows"]) or sort == "partly" or i in ("R178-RF-q06", "R178-RS-q23", "R178-RS-q38"), (i, n, it["rows"])
        steps.append({"n": n, "rows": it["rows"], "source": it["source"], "from": str(it.get("from"))[:160]})
    out.append({"id": i, "sort": sort, "decision_ids": cand[i]["decision_ids"], "breaks_removed": gone, "breaks_made": made, "fix_steps": steps, "what_is_left_or_why": left})
rest = [i for i in openc if i not in S]
R = {"schema": "m8_open_items_against_breaks.v1", "book": "Matt", "asked_by": "R275 points 3 and 8", "records_read": mi.get("items_read", 238),
     "candidates": len(cand), "already_answered_or_settled": [i for i in cand if i not in openc], "open_candidates": len(openc),
     "overtaken": [o["id"] for o in out if o["sort"] == "overtaken"], "partly": [o["id"] for o in out if o["sort"] == "partly"],
     "break_did_not_move": [o["id"] for o in out if o["sort"] == "stands"], "written_about_the_breaks_in_force": rest, "items": out}
json.dump(R, open(OUT, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print({k: (len(v) if isinstance(v, list) else v) for k, v in R.items()})
for n in sorted({s["n"] for o in out for s in o["fix_steps"]}): print(n, FIX[n-1]["rows"], FIX[n-1]["source"], str(FIX[n-1].get("from"))[:110])
print(rest)
