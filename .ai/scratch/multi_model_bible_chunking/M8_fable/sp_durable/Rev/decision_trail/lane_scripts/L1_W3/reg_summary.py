import json, collections
W = "C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\436798171448\\scratchpad\\rev_r\\lane_L1_W3\\work\\"
d = json.load(open(W + "W3_rows.jsonl.validator_report.json", encoding="utf-8"))
print("top keys:", list(d.keys()))
def find(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "register":
                yield path + "/" + k, v
            yield from find(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from find(v, path + "[%d]" % i)
for f in d["register"]["flags"]:
    if f["class"] in ("launch_assignment_staged_actor", "mark_as_agent", "schema_vocabulary"):
        print("RARE", f["decision_id"], f["field"], f["class"], repr(f["match"]), "::", f["context"][:220])
raise SystemExit(0)
for f in d["register"]["flags"]:
    if f["class"] in ("launch_assignment_staged_actor", "mark_as_agent", "schema_vocabulary"):
        print("RARE", f["decision_id"], f["field"], f["class"], repr(f["match"]), "::", f["context"][:220])
raise SystemExit(0)
for p, v in find(d):
    s = json.dumps(v, ensure_ascii=False)
    print("PATH", p, "len", len(s))
    if isinstance(v, dict):
        print(" keys", list(v.keys())[:20])
        for kk, vv in v.items():
            if isinstance(vv, list) and vv:
                c = collections.Counter()
                for it in vv:
                    if isinstance(it, dict):
                        c[str(it.get("rule") or it.get("kind") or it.get("type") or it.get("check") or sorted(it.keys()))] += 1
                    else:
                        c[str(it)[:60]] += 1
                print(" list", kk, len(vv), c.most_common(12))
                print("  sample", json.dumps(vv[0], ensure_ascii=False)[:400])
            elif not isinstance(vv, (list, dict)):
                print(" ", kk, str(vv)[:200])
            elif isinstance(vv, dict):
                print(" dict", kk, json.dumps(vv, ensure_ascii=False)[:600])
