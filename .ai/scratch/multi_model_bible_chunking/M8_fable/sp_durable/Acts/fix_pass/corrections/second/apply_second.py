"""The second round of corrections: applies the findings of record reader K34 and of the prose readers V1 to V4 to a STAGED copy of the corrected record, word for word,
then the one change ruling R268 point 1 asks for, and writes the answer to each finding.
Every finding must end as followed or not followed with a reason; anything else stops the run and nothing is written.
usage (from sp_durable): apply_second.py FINDINGS.json PLAN2.json OUT_DISPUTES.json OUT_ANSWERS.json"""
import collections, copy, hashlib, json, os, sys
from pathlib import Path
sys.path.insert(0, "campaign/decision_index"); import check_minimum_trail as C  # noqa: E402
BASE = next(p for p in ("Acts/disputes.json.pre_86eb0397d3a8", "Acts/disputes.json") if os.path.exists(p)); raw = Path(BASE).read_bytes(); assert hashlib.sha256(raw).hexdigest()[:12] == "86eb0397d3a8", BASE
d = json.loads(raw.decode("utf-8")); before = copy.deepcopy(d); E = {e["decision_id"]: e for e in d["entries"]}
F = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); P = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
bad, edits, answers, why_by, used = [], [], [], collections.defaultdict(list), set()
role = lambda x: ("prose reader " if x["reader"][0] == "V" else "record reader ") + x["reader"]  # noqa: E731


def leafs(o, p=()):
    if isinstance(o, str): return [(p, o)]
    it = o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else ()
    return [q for k, v in it for q in leafs(v, p + (k,))]


def get(o, p):
    for k in p: o = o[k]
    return o


def put(e, p, new, because, **more):
    o = get(e, p[:-1]); edits.append({"n": len(edits) + 1, "id": e["decision_id"][8:], "field": "/".join(map(str, p)), "old": o[p[-1]], "new": new, "because": because, **more}); o[p[-1]] = new
    return len(edits)


for x in F:
    i, e = x["id"], E[x["decision_id"]]; ns, how = [], "in its words"
    a = {"id": i, "reader": x["reader"], "decision_id": x["decision_id"], "where": x["where"], "kind": x["kind"], "reader_said": {k: x.get(k) for k in ("text", "record", "why", "fixes")}}
    if i in P["not_followed"]: used.add(i); answers.append({**a, "answer": "not followed", "why_not": P["not_followed"][i]}); continue
    pre = ("ruling", "reason") if x["where"] == "reasons" else tuple(x["where"].split("/"))
    for n, fx in enumerate(x["fixes"]):
        old, new, pl = fx["old"], fx["new"], (P["place"].get(i) or {}).get(str(n))
        if pl: used.add(i); old, new, how = pl.get("old", old), pl.get("new", new), pl["how"]
        if not old.strip():
            v = get(e, pre); assert v.rstrip()[-1] in ".?!\"”’)", v[-40:]
            t, kind, p = v.rstrip() + " " + new.strip(), "added", pre
        else:
            at = [(p, v) for p, v in leafs(e) if p[:len(pre)] == pre and old in v and p[-1] not in ("source", "sha256", "file", "item")]
            if len(at) != 1 or at[0][1].count(old) != 1: bad.append((i, x["decision_id"], x["where"], "%d places" % len(at), old[:80])); continue
            (p, v), kind = at[0], "corrected"
            if len(new) > 9 and new in v.replace(old, ""): bad.append((i, "the new words stand already", new[:80])); continue
            t = v.replace(old, new) if new else " ".join(v.replace(old, "\0").replace(" \0", "\0").replace("\0 ", "\0").replace("\0", " ").split(" ")).strip()
        ns.append(put(e, p, t, i))
        if p[:2] == ("ruling", "reason") and (x, kind) not in why_by[e["decision_id"]]: why_by[e["decision_id"]].append((x, kind))
    answers.append({**a, "answer": "followed", "how": how, "edits": ns})
joined = 0
for n, J in P["joins"].items():
    for q in J:
        e = E["M8-Acts-" + n]; o = e["story"]; s = q["left"] + " " + q["right"]; assert o.count(s) == 1 and q["left"].endswith("."), (n, o.count(s), q["left"])
        new = o.replace(s, q["left"][:-1] + "; " + (q["right"] if q.get("keep_capital") else q["right"][0].lower() + q["right"][1:]))
        assert new.replace("; ", " ").replace(".", "").lower() == o.replace("; ", " ").replace(".", "").lower()
        put(e, ("story",), new, q["because"], note="two neighbouring sentences joined by a semicolon, because a story may have at most 8 sentences; no word changed"); joined += 1
WC = P["wording_check"]; wr = Path(WC["file"]).read_bytes(); assert hashlib.sha256(wr).hexdigest() == WC["sha256"], "wording check"; WF = {str(x["n"]): x for x in json.loads(wr)["faults"]}; assert set(WF) == set(WC["follows"]), "every fault needs an answer"
for n, i in WC["follows"].items():
    x = WF[n]; e = E[x["decision_id"]]; at = [(p, v) for p, v in leafs(e) if x["old"] in v]; assert len(at) == 1 and at[0][1].count(x["old"]) == 1 and any(q["because"] == i and q["id"] == e["decision_id"][8:] and q["field"] == "/".join(map(str, at[0][0])) for q in edits), (n, i, len(at))
    put(e, at[0][0], at[0][1].replace(x["old"], x["new"]), i, note="the wording set right after %s, in the words of the outside wording check E1 (claude-sonnet-5-6), its text %s: %s" % (i, n, x["why"]), wording_check={"text": x["n"], "old": x["old"], "new": x["new"]})
    a = next(a for a in answers if a["id"] == i); a["edits"].append(len(edits)); a["how"] += "; after that the outside wording check E1 found its text %s hard to read, and its words were put in: \u201c%s\u201d became \u201c%s\u201d" % (n, x["old"], x["new"])
for u, L in sorted(why_by.items()):
    e, o = E[u], E[u]["ruling"]["reason_written_by"]; assert not o.startswith("the judge"), u
    put(e, ("ruling", "reason_written_by"), o + "; then " + ", and ".join("%s in the words of %s (%s, finding %s)" % ("a sentence was added at the end" if k == "added" else "words were corrected", role(x), x["model"], x["id"]) for x, k in L), L[0][0]["id"])
ruled, line = [], "A question about it was sent on to the end review"; assert sum(line in e["listed_because"] for e in before["entries"]) >= 100
for n in P["listed"]:
    e = E["M8-Acts-" + n]; assert e.get("end_review_items") and line not in e["listed_because"], n
    old = list(e["listed_because"]); e["listed_because"] = old + [line]; ruled.append({"n": len(ruled) + 1, "id": n, "field": "listed_because", "old": old, "new": e["listed_because"], "ruling": "R268 point 1"})
unused = sorted(set(P["place"]) | set(P["not_followed"])); unused = [k for k in unused if k not in used]
ch = [u for u in E if E[u] != next(b for b in before["entries"] if b["decision_id"] == u)]; over = {u[8:]: C.sentence_count(E[u]["story"]) for u in E if not 1 <= C.sentence_count(E[u]["story"]) <= 8}
print("findings", len(F), "answers", len(answers), "not followed", sum(a["answer"] == "not followed" for a in answers), "edits", len(edits), "joined", joined, "wording check", len(WC["follows"]), "ruled", len(ruled), "bad", len(bad), "plan ids unused", unused, "entries changed", len(ch), "stories over 8 sentences", over)
for b in bad: print("  BAD", *b)
if over: Path(sys.argv[4] + ".over.json").write_text(json.dumps({n: E["M8-Acts-" + n]["story"] for n in over}, ensure_ascii=False), encoding="utf-8")
if bad or unused or over: sys.exit(1)
assert all(before[k] == d[k] for k in before if k != "entries") and set(ch) == {"M8-Acts-" + q["id"] for q in edits + ruled}
nl = "\n" if raw.endswith(b"\n") else ""; ind = 1 if raw.startswith(b'{\n "') else 2; dump = lambda o: (json.dumps(o, ensure_ascii=False, indent=ind) + nl).encode("utf-8")  # noqa: E731
assert dump(before) == raw, "the file's own layout isn't reproduced"
out = dump(d); Path(sys.argv[3]).write_bytes(out)
doc = {"schema": "m8_record_answers.v1", "book": "Acts", "disputes_read_sha256": hashlib.sha256(raw).hexdigest(), "disputes_corrected_sha256": hashlib.sha256(out).hexdigest(), "answered_by": "claude-opus-5-6, the orchestrating session", "note": P["note"], "findings": answers, "edits": edits, "ruled_changes": ruled}
Path(sys.argv[4]).write_bytes((json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("written", hashlib.sha256(out).hexdigest()[:12])
