"""Part 3 of the old-and-new file: every statement a record reader called false, in its own words, with the orchestrating session's check.
For each: is the sentence still in the old record word for word, and in the new one; for a story point, how the second writing answered it; for any story,
which fields the third writing changed. usage: part3.py OLD NEW WORKLISTS(comma) POINTS2(comma) CHANGED3(comma) EXTRA.json OUT.md (create-only)
EXTRA.json: [{"id","reader","part","text","why","check"}] for words and row statements, checked by hand."""
import json, re, sys
old, new = (json.load(open(f, encoding="utf-8")) for f in sys.argv[1:3]); WL = sum((json.load(open(f, encoding="utf-8")) for f in sys.argv[3].split(",")), [])
P2 = {}; [P2.update({k[-3:]: v}) for f in sys.argv[4].split(",") for k, v in json.load(open(f, encoding="utf-8")).items()]
C3 = {}; [C3.update({k[-3:]: v}) for f in sys.argv[5].split(",") for k, v in json.load(open(f, encoding="utf-8")).items()]
EX = json.load(open(sys.argv[6], encoding="utf-8"))
SF = ("story", "would_change_it", "still_open", "outcome")
ent = lambda D: {e["decision_id"][-3:]: e for e in D["entries"]}  # noqa: E731
O, Nn = ent(old), ent(new); norm = lambda s: re.sub(r"\s+", " ", str(s)).strip().lower()  # noqa: E731
def body(e, part): return norm(" ".join(str(e.get(k, "")) for k in SF) if part == "story" else json.dumps({k: v for k, v in e.items() if k not in SF + ("sources",)}, ensure_ascii=False))
LAB = {"P1-entry": "kind E1 (a question beside or inside the passage was missed), fixed in the generator for all entries", "P1-story": "kind E1 in the story, fixed by the second writing", "P2": "kind E2 (a settled item given as sent on), fixed in the generator and the second writing", "P3": "kind E3 (the 'kept the question' template on a cut item), fixed in the generator", "hand": "checked by hand against the records it cites"}
pos = {}; out = ["## 3. Every statement called false, in the readers' own words, with my check", ""]; n = 0
for o in WL:
    if o["part"] == "story": pos[o["id"]] = pos.get(o["id"], 0) + 1
    if o["kind"] != "false": continue
    n += 1; d = o["id"]; t = norm(o["text"]); w_old = bool(t) and t in body(O[d], o["part"]); w_new = bool(t) and t in body(Nn[d], o["part"])
    out += ["### %s, %s, %s" % (d, o["lane"], "the entry" if o["part"] == "entry" else "the story"), "", "- They said false: %s" % (o["text"].strip() or "(no sentence named)"), "- Their reason: %s (they cite: %s)" % (o["why"].strip(), o["record"]), "- My check: %s." % LAB.get(o["cat"], o["cat"])]
    out.append("- Word for word: %s in the old record; %s in the new." % ("found" if w_old else "not found (their words are a paraphrase or a part)", "still found" if w_new else "not found"))
    if o["part"] == "story":
        a = (P2.get(d) or [])[pos[d] - 1] if len(P2.get(d) or []) >= pos[d] else None
        out.append("- Second writing: %s" % ("point %d answered '%s': %s" % (pos[d], a["answer"], a["record"]) if a else "this decision was not rewritten there"))
    c = C3.get(d); out += ["- Third writing: %s" % ("changed %s, because %s" % (", ".join(c["fields"]), c["why"]) if c else "no field changed"), ""]
for x in EX: n += 1; out += ["### %s, %s, %s" % (x["id"], x["reader"], x["part"]), "", "- They said false: %s" % x["text"], "- Their reason: %s" % x["why"], "- My check: %s" % x["check"], ""]
open(sys.argv[7], "x", encoding="utf-8", newline="\n").write("\n".join(out) + "\n"); print("false statements", n)
