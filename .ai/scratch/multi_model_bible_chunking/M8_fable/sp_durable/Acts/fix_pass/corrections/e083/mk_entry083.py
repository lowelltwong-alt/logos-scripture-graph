"""The entry for M8-Acts-083 (R285, R35): a question about it was sent on to the end review, so it is a hard decision and needs an entry.
The facts come from the record's own generator (a copy with only its count of 137 set to 1), the words from WORDS.json, the reader CR5's position from its file.
usage (SP): mk_entry083.py TRAIL.out WORDS.json ITEM.jsonl DAY.txt WORKDIR OUT_ENTRY.json OUT_DISPUTES.json   (the last two are create-only)"""
import collections, hashlib, json, os, re, subprocess, sys
from pathlib import Path
tr, wp, ip, dp, wd, oe, od = sys.argv[1:8]; ME = "claude-opus-5-6"; U = "M8-Acts-083"
for p in (oe, od): assert not os.path.exists(p), p
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))  # noqa: E731
assert sha("Acts/disputes.json").startswith("6f02bc4ee5d0")
g = Path("Acts/decision_trail/gen_disputes_acts.py").read_text(encoding="utf-8"); a = "assert len(E) == len(W) == 137"; assert g.count(a) == 1
Path(wd, "gen1.py").write_text(g.replace(a, "assert len(E) == len(W) == 1"), encoding="utf-8", newline="\n"); f = str(Path(wd, "facts083.json"))
r = subprocess.run([sys.executable, "-B", str(Path(wd, "gen1.py")), "facts", tr, f], capture_output=True, text=True, encoding="utf-8"); print(r.stdout.strip(), r.stderr[-600:]); assert r.returncode == 0
F, W, D = J(f), J(wp), J("Acts/disputes.json"); assert F["rows_sha256"] == D["rows_sha256"]; [e] = F["entries"]; assert e["decision_id"] == U and U not in {x["decision_id"] for x in D["entries"]}
like = next(x for x in D["entries"] if x["decision_id"] == "M8-Acts-048"); it = json.loads(Path(ip).read_text(encoding="utf-8"))
C = "Acts/fix_pass/confirm/v5_neighbours/CR5/confirm_CR5.json"; I = "Acts/fix_pass/confirm/v5_neighbours/items_CR5.json"; c = J(C); mine = {x["n"] for x in J(I)["items"] if x["row"] == U}
st = [x for x in c["statements"] if x["n"] in mine]; [ed] = [x for x in c["edges"] if x["row"] == U]; n = collections.Counter(x["verdict"] for x in st); [no] = [x for x in st if x["verdict"] != "TRUE"]
assert no["verdict"] == "UNSURE" and no["reason"] == it["reader_words"][0]["reason"]
e["positions"].append({"who": "the confirm reader CR5 (%s), who checked every statement of the row after the fix round, because a neighbour had changed" % c["reviewer_model"],
    "view": "Its verdicts as written: " + ", ".join("%s %d" % q for q in sorted(n.items())) + ". Edges: begins %s, ends %s; the rival: %s." % (ed["begins"], ed["ends"], str(ed["rival"]).rstrip(".")),
    "evidence": "On the statement it could not decide, “%s”: %s" % (it["reader_words"][0]["sentence"], no["reason"]), "source": C + " " + U})
e["ruling"].update(reason=W["reason"], reason_written_by="the story writer (%s), in plain words, from the records on file" % ME)
for k in ("still_open", "would_change_it", "story"): e[k] = W[k]
e["story_by"], e["story_date"] = ME, Path(dp).read_text().strip(); assert re.fullmatch(r"\d{4}-\d\d-\d\d", e["story_date"])
e["end_review_items"] = [{"item": it["id"], "words": it["what"], "file": "sp_durable/Acts/fable_end_review/routed_items.confirm_cr5.v1.jsonl", "sha256": sha(ip)}]
assert set(e) == set(like), set(e) ^ set(like); assert list(e["ruling"]) == list(like["ruling"]); e = {k: e[k] for k in like}
Path(oe).write_text(json.dumps(e, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
old = Path("Acts/disputes.json").read_text(encoding="utf-8"); assert json.dumps(D, ensure_ascii=False, indent=1) + "\n" == old, "form"
at = next(i for i, x in enumerate(D["entries"]) if x["decision_id"] > U); D["entries"].insert(at, e); new = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
B = json.loads(new); assert [x for x in B["entries"] if x["decision_id"] != U] == json.loads(old)["entries"] and {k: v for k, v in B.items() if k != "entries"} == {k: v for k, v in json.loads(old).items() if k != "entries"}
Path(od).write_text(new, encoding="utf-8", newline="\n"); print("entries", len(D["entries"]), "at", at, D["entries"][at - 1]["decision_id"], D["entries"][at + 1]["decision_id"], "| entry", sha(oe)[:12], "| record", sha(od)[:12]); print("story sentences", len(re.findall(r"[.!?](?:\s|$)", W["story"])))
