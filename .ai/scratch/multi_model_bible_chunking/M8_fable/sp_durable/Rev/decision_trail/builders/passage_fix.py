"""passage_fix.py DISPUTES CANDS OUT OLDNEW.md: where 'the passage' is the one that says or argues and means our division, write 'our division'
(the coordinator's ruling of 2026-12-22, Matthew's wording; the form check bans 'row' in stories). Never inside a quotation or a routed item's text.
Only the candidates in INCLUDE are changed, plus one the pattern missed (15:2); every change is listed old and new."""
import json, re, sys
D = json.load(open(sys.argv[1], encoding="utf-8")); C = json.load(open(sys.argv[2], encoding="utf-8"))
INCLUDE = set(range(2, 33))                    # 1 is excluded: 'The reasons of this passage now call 5:14 ...' (the reasons are already the subject)
EXTRA = [("W7-005 W7-006", "story", "whether the passage on 15:2 should also weigh")]
SPECIAL = {"One sentence in the passage says": "One sentence of our division says", "no sentence of the passage says": "no sentence of our division says"}
R = {json.loads(l)["decision_id"]: json.loads(l)["span"] for l in open("fr/rows_v1_final.jsonl", encoding="utf-8")}
vv = lambda s: (lambda a, b: a if a == b else a + "-" + b)(*[x.replace(".", ":") for x in s.replace("Rev.", "").partition("-")[::2]])
E = {e["decision_id"]: e for e in D["entries"]}
todo = {}
for c in C:
    if c["n"] in INCLUDE: todo.setdefault((c["decision_id"], c["field"]), []).append(c["at"])
for k, f, ph in EXTRA:
    s = E[k][f]; assert s.count(ph) == 1, (k, ph); todo.setdefault((k, f), []).append(s.index(ph) + len("whether "))
lines, n = ["# Revelation: 'the passage' where our division is meant, old and new", "", "Coordinator's ruling (2026-12-22, answer 4): by script, with Matthew's wording, never inside a quotation; 10:1-10:7's quoted judge's words left alone. Record before: Rev/disputes.json 0265ab294afb.", ""], 0
for (k, f), ats in sorted(todo.items()):
    s = old = E[k][f]
    for at in sorted(ats, reverse=True):
        w = s[at:at + 11]; assert w.lower() == "the passage", (k, f, at, w)
        s = s[:at] + ("Our division" if w[0] == "T" else "our division") + s[at + 11:]
    for a, b in SPECIAL.items(): s = s.replace(a.replace("the passage", "our division"), b)
    E[k][f] = s; n += len(ats)
    sents_old = [x for x in re.split(r"(?<=[.;])\s+", old) if re.search(r"\b[Tt]he passage\b", x)]
    sents_new = [x for x in re.split(r"(?<=[.;])\s+", s) if "our division" in x.lower()]
    lines += ["## %s, %s" % (" with ".join(vv(R[u]) for u in k.split()), f), ""] + ["- old: " + x for x in sents_old] + ["- new: " + x for x in sents_new] + [""]
json.dump(D, open(sys.argv[3], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
open(sys.argv[4], "w", encoding="utf-8", newline="\n").write("\n".join(lines + ["Changes: %d in %d fields of %d entries." % (n, len(todo), len({k for k, _ in todo}))]) + "\n")
print("changes", n, "| fields", len(todo), "| entries", len({k for k, _ in todo}))
