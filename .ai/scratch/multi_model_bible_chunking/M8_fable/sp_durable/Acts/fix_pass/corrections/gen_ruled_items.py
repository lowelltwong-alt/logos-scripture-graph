"""The end-review items ordered by the coordinating session's ruling R253, points 2, 4 and 5: one for each of the 16 passages whose row holds a statement a record reader
called false, three for the writer's own questions that no item carried (022, 045, 100), one for the two readers' objection to where Acts-DISPUTES-I142 is listed.
Every quoted word is copied by script from the row or from the reader's own report; nothing is retyped. No row and no break changes.
usage (sp_durable): gen_ruled_items.py OUT.jsonl OUT_LEFT.json   (both create-only)"""
import collections, hashlib, json, re, sys, unicodedata
from pathlib import Path
sys.path.insert(0, "Acts/tools")
from acts_lib import load_witnesses
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
ROWS = "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl"; R = {r["decision_id"]: r for r in map(json.loads, Path(ROWS).read_text(encoding="utf-8").splitlines())}; order = list(R)
STAT = json.loads(Path("Acts/fix_pass/row_statements_called_false.v1.json").read_text(encoding="utf-8")); S = STAT["items"]; assert len(S) == 21 and STAT["rows_sha256"] == sha(ROWS)
LIVE = {}
for f in sorted(Path("Acts/fable_end_review").glob("routed_items*.jsonl")):
    if ".pre_" not in f.name:
        for l in f.read_text(encoding="utf-8").splitlines(): LIVE.setdefault(json.loads(l)["id"], []).append(json.loads(l))
NAMES = {"boundary_rationale": "its reason for the break", "strongest_rejected_alternative": "its words on the rival it refused"}
cv = lambda x: ".".join(x.split(".")[1:]).replace(".", ":")
rep = {}
def report(k):
    p = "Acts/decision_trail/readers/%s/record_check_%s.json" % (k, k)
    if k not in rep: rep[k] = (json.loads(Path(p).read_text(encoding="utf-8")), {"file": "sp_durable/" + p, "sha256": sha(p)})
    return rep[k]
out = []
by = collections.OrderedDict()
for x in S: by.setdefault(x["decision_id"], []).append(x)
assert len(by) == 16
for u in sorted(by):
    L = by[u]; n = u[8:]; words, said = [], []
    for x in L:
        d, src = report(x["reader"]); t = [i for i, z in enumerate(d["row_statements_false"]) if z["decision_id"] == u and z["text"] == x["statement"] and z["why"] == x["why_the_reader_calls_it_false"]]
        assert len(t) == 1 and d["rows_sha256"] == STAT["rows_sha256"], (u, x["reader"], len(t)); assert R[u][x["row_field"]].count(x["statement"]) == 1, (u, x["statement"])
        words.append({"reader": x["reader"], "reader_model": d["reviewer_model"], "field": x["row_field"], "sentence": x["statement"], "verse": cv(x["verse"]), "reason": x["why_the_reader_calls_it_false"], "source": {**src, "path": "/row_statements_false/%d" % t[0]}})
    seen = []
    for w in words:
        if (w["field"], w["sentence"]) not in seen: seen.append((w["field"], w["sentence"]))
    for f, s in seen:
        said.append("In %s the writer says: “%s”." % (NAMES[f], s) + "".join(" Record reader %s (%s) calls this false, at %s: “%s”" % (w["reader"], w["reader_model"], w["verse"], w["reason"]) for w in words if (w["field"], w["sentence"]) == (f, s)))
    fixed = any(x["set_right_in_the_drafted_entry_by"] for x in L)
    what = "A point of wording in the passage's own reasons, not a question about its edges. " + " ".join(said) + " The row is closed: its words stay as they are and no break changes. " + (
        "The passage's entry carries the correction in a record reader's words." if fixed else "The passage's entry quotes the statement as the writer's own words, and this item, shown in that entry, sets it right.")
    vs = []
    for w in words:
        if w["verse"] not in vs: vs.append(w["verse"])
    o = {"id": "Acts-ROWS-" + n, "book": "Acts", "kind": "wording", "decision_ids": [u], "verse": "; ".join(vs), "field": "; ".join(dict.fromkeys(f for f, _ in seen)), "what": what, "reader_words": words, "set_right_in_the_entry_by": sorted({f for x in L for f in x["set_right_in_the_drafted_entry_by"] or []}) or ["this item"]}
    if n == "139":
        W, bare = load_witnesses(), lambda s: "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()
        a, b = [tuple(map(int, z.split(".")[1:])) for z in R[u]["span"].split("-")]; hit = {}
        for v in range(a[1], b[1] + 1):
            for ed in ("rp", "sbl"):
                t = W[ed][(a[0], v)]; t = t if isinstance(t, str) else " ".join(map(str, t)); f = [q for q in re.findall(r"[^\W\d_]+", unicodedata.normalize("NFC", t)) if re.match(r"(ε|κατε|κατα)?διωκ|(κατ)?εδιω[κξχ]", bare(q))]
                if f: hit.setdefault("%d:%d" % (a[0], v), {})[ed] = f
        assert list(hit) == ["26:11", "26:14", "26:15"] and all(set(h) == {"rp", "sbl"} for h in hit.values()), hit
        o["check"] = {"what": "forms of the verb for persecute, G1377, in 26:9-18, by edition", "tier": "MEASURED", "verses": hit, "verses_read": b[1] - a[1] + 1, "script": "sp_durable/Acts/fix_pass/tools/gen_ruled_items.py"}
        o["what"] += " A script read the ten verses in both Greek editions and found the verb at " + ", ".join("%s (%s)" % (v, h["rp"][0]) for v, h in list(hit.items())[:-1]) + " and %s (%s), and in no other verse, so the reader is right about the count." % (list(hit)[-1], hit["26:15"]["rp"][0])
        assert all(h["rp"] == h["sbl"] for h in hit.values())
    o["note"] = "The coordinating session's ruling R253, point 2: the row stays as it is, and the reader's words and verse go to the end review. It came after the last fix round (OW-40)."
    o["routed_by"] = "R253 (the coordinating session, 2026-12-29)"; out.append(o)
ASK = {"022": (r"For the end review: ([^\[]+) \[INFERRED\]\?", "5:15", []), "045": (r"one question for the end review: ([^\[]+) \[INFERRED\]\.", "9:19", ["M8-Acts-046"]), "100": (r"Question for the end review: ([^\[]+) \[INFERRED\]\?", "19:1", ["M8-Acts-099"])}
for n, (rx, v, across) in ASK.items():
    u = "M8-Acts-" + n; m = list(re.finditer(rx, R[u]["device_notes"])); assert len(m) == 1, (u, len(m)); assert not any(j.startswith("Acts-WRITER-" + n) for j in LIVE)
    full = R[u]["device_notes"][m[0].start():m[0].end()]
    if n == "045": k = R[u]["device_notes"].rfind(". ", 0, m[0].start()); full = R[u]["device_notes"][k + 2 if k >= 0 else 0:m[0].end()]
    o = {"id": "Acts-WRITER-" + n, "book": "Acts", "kind": "writer_end_review_question", "decision_ids": sorted([u] + across), "verse": v, "field": "device_notes", "what": "The writer's own question, word for word: " + full,
         "source": "sp_durable/%s sha256 %s %s device_notes" % (ROWS, STAT["rows_sha256"], u), "why_added": "The writer left this question for the end review in the notes of %s, and no item carried it. The coordinating session's ruling R253, point 4, sends it on." % u}
    if across: o["note"] = "The question bears on the edge between %s and %s, so it is listed under both (R209, point 3)." % tuple(o["decision_ids"])
    o["routed_by"] = "R253 (the coordinating session, 2026-12-29)"; out.append(o)
obj = []
for k, fid in (("K5", "K5-10"), ("K30", "K30-02")):
    d, src = report(k); z = [(i, f) for i, f in enumerate(d["findings"]) if f["id"] == fid]; assert len(z) == 1 and z[0][1]["decision_id"] == "M8-Acts-143", fid
    obj.append({"reader": k, "reader_model": d["reviewer_model"], "finding": fid, "reason": z[0][1]["why"], "source": {**src, "path": "/findings/%d/why" % z[0][0]}})
assert len(LIVE["Acts-DISPUTES-I142"]) == 2
out.append({"id": "Acts-LISTING-I142", "book": "Acts", "kind": "record_disagreement", "decision_ids": ["M8-Acts-142", "M8-Acts-143"], "verse": "27:8", "field": "end_review_items",
    "what": "Two record readers object to listing the item Acts-DISPUTES-I142 under M8-Acts-143, because its words are about M8-Acts-142. " + " ".join("Record reader %s (%s): “%s”" % (q["reader"], q["reader_model"], q["reason"]) for q in obj) + " It stays listed under both passages for now, because an item on a verse at an edge stands under both passages of that edge (R212, point 2).",
    "reader_words": obj, "note": "The coordinating session's ruling R253, point 5: no move now; the objection goes to the end review.", "routed_by": "R253 (the coordinating session, 2026-12-29)"})
# two-row rule (R206, item 5): an item whose words name the edge between two passages stands under both
SEAM = {}
for a, b in zip(order, order[1:]): SEAM["%s/%s" % (cv(R[a]["span"].split("-")[1]), cv(R[b]["span"].split("-")[0]))] = (a, b)
for o in out:
    n = set(re.findall(r"M8-Acts-\d{3}", o["what"]))
    for s in re.findall(r"\d+:\d+/\d+:\d+", o["what"]): n |= set(SEAM.get(s, ()))
    for m in re.finditer(r"\brows?\b.{0,24}?(\d{3})\b", o["what"]): n.add("M8-Acts-" + m.group(1))
    assert n <= set(order), n; more = n - set(o["decision_ids"])
    if more:
        assert len(n | set(o["decision_ids"])) == 2, (o["id"], n); o["decision_ids"] = sorted(n | set(o["decision_ids"])); o["note"] += " Its words name the edge between these two passages, so it is listed under both (R206, item 5)."
# an item whose verse is the first or last of a passage and which asks nothing about that edge is left as it is, with the reason (the form of R209's two)
def holder(v):  # the passage a verse stands in
    k = tuple(map(int, v.split(":"))); L = [u for u in order if tuple(map(int, cv(R[u]["span"].split("-")[0]).split(":"))) <= k <= tuple(map(int, cv(R[u]["span"].split("-")[1]).split(":")))]; assert len(L) == 1, (v, L); return L[0]
left = json.loads(Path("Acts/fix_pass/applied/two_row/edge_left.v1.json").read_text(encoding="utf-8")); edge = {}
for a, b in zip(order, order[1:]): edge.setdefault(cv(R[a]["span"].split("-")[1]), set()).add(b); edge.setdefault(cv(R[b]["span"].split("-")[0]), set()).add(a)
new_left = []
for o in out:
    for v in o["verse"].split("; "):
        miss = (edge.get(v, set()) | {holder(v)} if v in edge else set()) - set(o["decision_ids"])
        if miss:
            assert o["kind"] == "wording", o["id"]; new_left.append({"item": o["id"], "verse": v, "listed": o["decision_ids"], "reason": "A point of wording in %s's own reasons at %s, sent on as one item for that passage; it doesn't ask for the edge there, between %s, to be moved." % (o["decision_ids"][0], v, " and ".join(sorted(edge[v] | {holder(v)})))})
left = {**left, "schema": "acts_edge_items_left.v2", "follows": {"file": "sp_durable/Acts/fix_pass/applied/two_row/edge_left.v1.json", "sha256": sha("Acts/fix_pass/applied/two_row/edge_left.v1.json")},
    "added_under": "R253, point 2 (one end-review item for each of the 16 passages); added by Acts' orchestrating session in the form of R209's two and reported to the coordinating session", "left": left["left"] + new_left}
assert len(out) == 20 and len({o["id"] for o in out}) == 20 and not {o["id"] for o in out} & set(LIVE)
for o in out:
    assert not {"status", "ruling", "rule", "rp_parse", "sbl_parse"} & set(o), o["id"]
    assert set(re.findall(r"M8-Acts-\d{3}", o["what"] + " " + o.get("note", ""))) <= set(o["decision_ids"]), o["id"]
with open(sys.argv[1], "x", encoding="utf-8", newline="\n") as fh:
    for o in out: fh.write(json.dumps(o, ensure_ascii=False) + "\n")
with open(sys.argv[2], "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(left, ensure_ascii=False, indent=1) + "\n")
print(len(out), "items;", {k: sum(o["kind"] == k for o in out) for k in {o["kind"] for o in out}}, "; listed twice:", [(o["id"], [d[8:] for d in o["decision_ids"]]) for o in out if len(o["decision_ids"]) > 1], "; left:", [(x["item"], x["verse"]) for x in new_left])
