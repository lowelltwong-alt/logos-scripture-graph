"""Applies the record readers' findings to a STAGED copy of Acts/disputes.json, word for word, and writes the answer to each finding.
Every finding must end as followed, already in the record, or not followed with a reason; anything else stops the run and nothing is written.
usage (from sp_durable): apply_findings.py FINDINGS.json PLAN.json OUT_DISPUTES.json OUT_ANSWERS.json"""
import collections, copy, glob, hashlib, json, sys
from pathlib import Path
import hashlib as _h, os as _o  # the record all findings are applied to is version 547a80cc4373: its saved copy once the corrected record is in force
BASE = next(p for p in ("Acts/disputes.json.pre_547a80cc4373", "Acts/disputes.json") if _o.path.exists(p)); assert _h.sha256(open(BASE, "rb").read()).hexdigest()[:12] == "547a80cc4373", BASE
SRC = Path(BASE); raw = SRC.read_bytes(); d = json.loads(raw.decode("utf-8")); before = copy.deepcopy(d)
F = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); P = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
for p in P["new_entries"]:
    e = json.loads(Path(p).read_text(encoding="utf-8")); assert e["decision_id"] not in {x["decision_id"] for x in d["entries"]}, e["decision_id"]
    d["entries"].append(e)
d["entries"].sort(key=lambda e: e["decision_id"]); E = {e["decision_id"]: e for e in d["entries"]}
ORDER = ["K1", "P1", "K2", "K3", "K4", "K5", "K6", "K8"] + ["K%d" % i for i in range(17, 60)]; LAST, MODEL = {}, {}
for f in sorted(glob.glob("Acts/decision_trail/readers/*/record_check_*.json")):
    r = json.loads(Path(f).read_text(encoding="utf-8")); MODEL[r["reader"]] = r["reviewer_model"]
    for g in r["grades"]: LAST[g["decision_id"]] = max(LAST.get(g["decision_id"], r["reader"]), r["reader"], key=ORDER.index)
F.sort(key=lambda x: (LAST[x["decision_id"]] != x["reader"], ORDER.index(x["reader"]), x["id"]))
bad, edits, answers, why_by = [], [], [], collections.defaultdict(list)


def leafs(o, p=()):
    if isinstance(o, str): return [(p, o)]
    it = o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()
    return [q for k, v in it for q in leafs(v, p + (k,))]


def put(e, path, new, x, how):
    o = e
    for k in path[:-1]: o = o[k]
    edits.append({"n": len(edits) + 1, "id": e["decision_id"][8:], "field": "/".join(map(str, path)), "old": o[path[-1]], "new": new, "because": x["id"]}); o[path[-1]] = new
    if path[:2] == ("ruling", "reason"): why_by[e["decision_id"]].append((x, how))
    return len(edits)


def field(where): return ("ruling", "reason") if where in ("reasons", "ruling/reason") else tuple(where.split("/"))


def tail(text, new):
    assert text.rstrip()[-1] in ".?!\"”’)", text[-40:]
    return text.rstrip() + " " + new.strip()


def who(e, name):
    i = [i for i, p in enumerate(e["positions"]) if p["who"].startswith(name)]; assert len(i) == 1, (e["decision_id"], name, i)
    return ("positions", i[0])


for x in F:
    i, u = x["id"], x["decision_id"]; e = E.get(u); pl = P["place"].get(i) or {}; op = pl.get("op"); ns, how = [], "in its words"
    said = {k: x.get(k) for k in ("text", "record", "why", "fixes")}; a = {"id": i, "reader": x["reader"], "decision_id": u, "where": x["where"], "kind": x["kind"], "reader_said": said}
    if i in P["not_followed"]:
        n = P["not_followed"][i]; later = n.get("later")
        w = n.get("why") or "%s, which %s wrote on a later reading of the same passage, says the same and was followed in its own words; both sets of words would say it twice." % (later, later.split("-")[0])
        assert not later or any(y["id"] == later and y["decision_id"] == u for y in F), (i, later); answers.append({**a, "answer": "not followed", "why_not": w}); continue
    if i in P["already"]:
        ids = P["already"][i]["items"]; have = " ".join(str(z.get("item")) for z in e.get("end_review_items") or []); miss = [z for z in ids if z not in have]
        if miss: bad.append((i, u, "not in the record after all", miss)); continue
        answers.append({**a, "answer": "followed", "how": P["already"][i]["how"], "edits": []}); continue
    if e is None: bad.append((i, u, "no entry")); continue
    if op == "item":
        z = P["place"][i]["item"]; cur = e.get("end_review_items") or []; assert z["item"] not in [q["item"] for q in cur]
        assert hashlib.sha256(Path(pl["staged"]).read_bytes()).hexdigest() == z["sha256"], "routed file digest"
        edits.append({"n": len(edits) + 1, "id": u[8:], "field": "end_review_items", "old": copy.deepcopy(e.get("end_review_items")), "new": cur + [z], "because": i}); e["end_review_items"] = cur + [z]; ns.append(len(edits)); how = pl["how"]
    elif op == "drop_item":
        cur = e["end_review_items"]; new = [q for q in cur if q["item"] != pl["id"]] or None; assert len(new or []) == len(cur) - 1, i
        edits.append({"n": len(edits) + 1, "id": u[8:], "field": "end_review_items", "old": cur, "new": new, "because": i})
        if new: e["end_review_items"] = new
        else: del e["end_review_items"]
        ns.append(len(edits)); how = pl["how"]
    elif op == "list_add":
        cur = e["listed_because"]; t = x["fixes"][0]["new"].strip(); assert t not in cur
        edits.append({"n": len(edits) + 1, "id": u[8:], "field": "listed_because", "old": list(cur), "new": cur + [t], "because": i}); e["listed_because"] = cur + [t]; ns.append(len(edits))
    elif op == "position":
        p = (*who(e, pl["who"]), "evidence"); o = e[p[0]][p[1]]["evidence"]; t = pl.get("text") or x["fixes"][0]["new"].strip(); assert t[:60] in x["fixes"][0]["new"] or pl.get("how"), i
        ns.append(put(e, p, t if pl.get("instead") else tail(o, t), x, "")); how = pl.get("how") or how
    elif op == "replace":
        p = field(x["where"]); o = e
        for k in p: o = o[k]
        assert o.count(pl["old"]) == 1, (i, o.count(pl["old"])); ns.append(put(e, p, o.replace(pl["old"], pl["new"]), x, "corrected")); how = pl["how"]
    elif op == "append":
        p = field(x["where"]); o = e
        for k in p: o = o[k]
        t = pl.get("text") or x["fixes"][0]["new"].strip(); ns.append(put(e, p, tail(o, t), x, "added")); how = pl.get("how") or how
    else:
        pre = field(x["where"])
        for fx in x["fixes"]:
            old, new = fx["old"], fx["new"]
            if not old.strip():
                p = pre; o = e
                for k in p: o = o[k]
                if not isinstance(o, str): bad.append((i, u, "empty old, not a text field", x["where"])); continue
                ns.append(put(e, p, tail(o, new), x, "added")); continue
            at = [(p, v) for p, v in leafs(e) if p[:len(pre)] == pre and old in v and p[-1] not in ("source", "sha256", "file")]; n = pl.get("all") or 1
            if len(at) != n or any(v.count(old) != 1 for _, v in at): bad.append((i, u, x["where"], "%d places" % len(at), old[:80])); continue
            for p, v in at:
                if new and new in v.replace(old, ""): bad.append((i, u, "new words stand already", new[:80])); continue
                t = v.replace(old, new); ns.append(put(e, p, t, x, "corrected"))
    answers.append({**a, "answer": "followed", "how": how, "edits": ns})
joined = 0
for n, J in P.get("joins", {}).items():  # a story may have at most 8 sentences: two neighbours are joined by a semicolon; no word changes
    u = "M8-Acts-" + n; e = E[u]; src = [q["because"] for q in edits if q["id"] == n and q["field"] == "story"]; assert src, u
    for l, r in J:
        o = e["story"]; s = l + " " + r; assert o.count(s) == 1 and l.endswith("."), (u, o.count(s), l); new = o.replace(s, l[:-1] + "; " + r[0].lower() + r[1:])
        assert new.replace("; ", " ").replace(".", "").lower() == o.replace("; ", " ").replace(".", "").lower()
        edits.append({"n": len(edits) + 1, "id": n, "field": "story", "old": o, "new": new, "because": src[-1], "note": "two neighbouring sentences joined by a semicolon, because a story may have at most 8 sentences; no word changed"}); e["story"] = new; joined += 1
print("sentences joined", joined)
for u, L in sorted(why_by.items()):
    e, by = E[u], []
    for x, h in L: by.append(P["place"].get(x["id"], {}).get("by") or "%s in the words of record reader %s (%s, finding %s)" % ("a sentence was added at the end" if h == "added" else "words were corrected", x["reader"], MODEL[x["reader"]], x["id"]))
    o = e["ruling"]["reason_written_by"]; new = o + "; later " + ", and ".join(by); judge = o.startswith("the judge")
    if judge: new += "; that sentence is not the judge's"
    edits.append({"n": len(edits) + 1, "id": u[8:], "field": "ruling/reason_written_by", "old": o, "new": new, "because": L[0][0]["id"]}); e["ruling"]["reason_written_by"] = new
ruled = []  # changes that a ruling of the coordinating session asks for; no finding stands behind them
for c in P.get("ruled", []):
    e, f = E[c["decision_id"]], c["field"]; old = copy.deepcopy(e.get(f))
    if c["op"] in ("add", "add_if_missing"):
        assert old is None and f == "end_review_items" or isinstance(old, list), (c["decision_id"], f)
        if c["new"] in (old or []):
            if c["op"] == "add_if_missing": continue
            sys.exit("REFUSED: %s %s holds this already: %s" % (c["decision_id"], f, str(c["new"])[:80]))
        e[f] = (old or []) + [c["new"]]
    elif c["op"] == "replace":
        if old.count(c["old"]) != 1 or c["new"] in old: sys.exit("REFUSED: %s %s doesn't hold the old words once: %s" % (c["decision_id"], f, c["old"][:80]))
        e[f] = old.replace(c["old"], c["new"])
    else: sys.exit("REFUSED: unknown op " + c["op"])
    ruled.append({"n": len(ruled) + 1, "id": c["decision_id"][8:], "field": f, "old": old, "new": e[f], "ruling": c["ruling"], **({"why": c["why"]} if "why" in c else {})})
print("ruled changes", len(ruled), "of", len(P.get("ruled", [])), "in", len({q["id"] for q in ruled}), "entries")
got = {a["id"] for a in answers}; unused = [k for s in ("place", "not_followed", "already") for k in P[s] if k not in {x["id"] for x in F}]
print("findings", len(F), "answers", len(answers), "edits", len(edits), "bad", len(bad), "plan ids not among the findings", unused)
for b in bad: print("  BAD", *b)
c = collections.Counter((a["answer"], a.get("how", "")[:60]) for a in answers); print(json.dumps([[*k, v] for k, v in c.items()], ensure_ascii=False))
ch = [u for u in E if E[u] != next((b for b in before["entries"] if b["decision_id"] == u), None)]; print("entries changed", len(ch), "of", len(E), "; top-level fields unchanged:", all(before[k] == d[k] for k in before if k != "entries"))
same = [u for u in ch if u[8:] not in {q["id"] for q in edits + ruled} and u not in {json.loads(Path(p).read_text(encoding="utf-8"))["decision_id"] for p in P["new_entries"]}]; assert not same, same
if bad or len(answers) != len(F): sys.exit(1)
tail_nl = "\n" if raw.endswith(b"\n") else ""; ind = 1 if raw.startswith(b'{\n "') else 2 if raw.startswith(b'{\n  "') else None
assert (json.dumps(before, ensure_ascii=False, indent=ind) + tail_nl).encode("utf-8") == raw, "the file's own layout isn't reproduced"
out = (json.dumps(d, ensure_ascii=False, indent=ind) + tail_nl).encode("utf-8"); Path(sys.argv[3]).write_bytes(out); h = hashlib.sha256(out).hexdigest()
doc = {"schema": "m8_record_answers.v1", "book": "Acts", "disputes_read_sha256": hashlib.sha256(raw).hexdigest(), "disputes_corrected_sha256": h, "answered_by": "claude-opus-5-6, the orchestrating session", "note": P["note"], "findings": answers, "edits": edits, "ruled_changes": ruled}
Path(sys.argv[4]).write_bytes((json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("written", h[:12])
