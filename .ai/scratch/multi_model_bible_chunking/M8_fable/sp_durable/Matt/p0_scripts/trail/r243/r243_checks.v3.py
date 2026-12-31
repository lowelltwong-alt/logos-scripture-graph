"""The two script checks that R243 asks for (points 1 and 3).
A: for each of the 39 story values that name WEBHEAD-01 (17 decisions, sort270.v1.json, class R without a reader): the sentence added since the read has one fixed
   form (only the verse differs), the verse is an edge of the passage, WEBHEAD-01 is open and names the decision, and nothing else in the value changed.
C: each of the 3 digests under records/stories equals the digest of the story file it names, on LF bytes.
usage: r243_checks.v1.py MATT OUT.json (create-only); exit 1 when a value fails"""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
M, out = Path(sys.argv[1]), Path(sys.argv[2]); sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
load = lambda p: json.loads((M / p).read_text(encoding="utf-8"))  # noqa: E731
READ, NOW = "disputes.json.pre_8d5d8b89d923", "disputes.json"; a, b = load(READ), load(NOW)
A, B = ({x["decision_id"]: x for x in d["entries"]} for d in (a, b))
FORM = re.compile(r"Our side sent on to the end review, with the other chapter seams that cite it, whether the paragraph of the English translation at (\d+:1), the mark that follows every chapter heading there, counts as evidence at this edge\.")
item = [json.loads(l) for l in (M / "fable_end_review/routed_items.addendum_4.jsonl").read_text(encoding="utf-8").split("\n") if l.strip()]
item = [x for x in item if (x.get("id") or x.get("item_id")) == "WEBHEAD-01"]; assert len(item) == 1; item = item[0]
want = {}
for v in load("decision_trail/checks/r214/sort270.v1.json")["values"]:
    if v["class"] == "R" and any(c in json.dumps(B[v["path"].split("/")[0]]["sources"].get("still_open")) for c in ("WEBHEAD-01",)) and "/still_open" in v["path"]: want.setdefault(v["path"].split("/")[0], []).append(v["path"])
# the verse after a verse, from the verse list of the book's own text (WEB)
VL, chap = [], None
for m in re.finditer(r"===== MATTHEW (\d+) =====|\[v\] (\d+) ", (M / "Matt_web_clean.txt").read_text(encoding="utf-8")):
    if m.group(1): chap = int(m.group(1))
    else: VL.append((chap, int(m.group(2))))
assert len(VL) == len(set(VL)) and VL[0] == (1, 1) and VL[-1] == (28, 20), VL[:2]
NEXT = lambda x: next(("%d:%d" % VL[i + 1] for i, v in enumerate(VL[:-1]) if "%d:%d" % v == x), None)  # noqa: E731
res = []
for d, paths in sorted(want.items()):
    was, now = A[d]["still_open"], B[d]["still_open"]; s0, s1 = A[d]["sources"].get("still_open") or [], B[d]["sources"]["still_open"]; bad = []
    m = FORM.search(now); rest = (now[:m.start()] + now[m.end():]).strip() if m else now
    if not m or len(FORM.findall(now)) != 1: bad.append("not the fixed form")
    if rest != ("" if was == "Nothing is open." else was): bad.append("something else in still_open changed")
    if item["status"] != "open" if "status" in item else False: bad.append("WEBHEAD-01 is not open")
    if d not in (item.get("decision_ids") or []): bad.append("WEBHEAD-01 does not name the decision")
    e = ["%s:%s" % x for x in re.findall(r"Matt\.(\d+)\.(\d+)", " ".join(B[d]["spans"]))]; ch = m and int(m.group(1).split(":")[0])
    if m and not (m.group(1) == e[0] or NEXT(e[-1]) == m.group(1)): bad.append("the verse is not an edge of %s" % B[d]["spans"])
    if len(s1) != len(s0) + 1 or "WEBHEAD-01" not in s1[-1][0] or len(s1[-1]) != 1: bad.append("the sources gained more than the item's own line")
    known = {d + "/still_open", d + "/sources/still_open", "%s/sources/still_open/%d/0" % (d, len(s0))}
    if not set(paths) <= known: bad.append("other values: %s" % sorted(set(paths) - known))
    res.append({"decision_id": d, "spans": B[d]["spans"], "verse": m and m.group(1), "at": m and ("start" if m.group(1) == e[0] else "end"), "values": sorted(paths), "other_items_named_in_the_source": sorted(set(re.findall(r"\b[A-Z]+-\d+\b", s1[-1][0])) - {"WEBHEAD-01"}), "problems": bad})
dig = []
for n in ("b01", "b02", "b03"):
    v = b["records"]["stories"]; k = [x for x in v if x.endswith(n + ".json")] if isinstance(v, dict) else []
    val = v[k[0]] if k else None; f = next((M / p for p in ("decision_trail/stories/third_writing/%s.json" % n,) if (M / p).is_file()), None); got = f and sha(f.read_bytes().replace(b"\r\n", b"\n"))
    dig.append({"path": "records/stories/%s.json" % n, "key": k, "value": val, "file": f and f.relative_to(M).as_posix(), "recomputed": got, "equal": bool(got) and got == (val.get("sha256") if isinstance(val, dict) else val)})
doc = {"schema": "m8_r243_checks.v1", "ruling": "R243 points 1 and 3", "read_version_sha256": sha((M / READ).read_bytes()), "disputes_sha256": sha((M / NOW).read_bytes()), "script_sha256": sha(Path(__file__).read_bytes()),
       "fixed_form": FORM.pattern.replace("\\", ""), "webhead_values": sum(len(r["values"]) for r in res), "webhead_decisions": len(res), "webhead": res, "verses_in_the_text": len(VL), "file_digests": dig,
       "all_hold": len(res) == 17 and sum(len(r["values"]) for r in res) == 39 and not any(r["problems"] for r in res) and all(x["equal"] for x in dig)}
out.open("x", encoding="utf-8", newline="\n").write(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
print(doc["webhead_values"], doc["webhead_decisions"], "problems", [(r["decision_id"], r["problems"]) for r in res if r["problems"]], "digests", [(x["path"], x["key"], x["equal"], str(x["value"])[:14]) for x in dig], "ALL HOLD" if doc["all_hold"] else "FAILS")
print([(r["decision_id"][-3:], r["verse"], r["at"], r["other_items_named_in_the_source"]) for r in res])
sys.exit(0 if doc["all_hold"] else 1)
