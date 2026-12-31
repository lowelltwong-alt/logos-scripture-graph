import json, collections
WK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W1\work"
rep = json.load(open(WK + r"\W1_rows.jsonl.validator_report.json", encoding="utf-8"))
for sec in ("universals", "register"):
    s = rep.get(sec)
    print("==", sec, "keys:", list(s.keys()) if isinstance(s, dict) else type(s).__name__)
    if not isinstance(s, dict):
        continue
    for k, v in s.items():
        if isinstance(v, list):
            print(" list", k, len(v))
            if v and isinstance(v[0], dict):
                keys = list(v[0].keys())
                print("   item keys:", keys)
                ctr = collections.Counter()
                for e in v:
                    code = e.get("code") or e.get("check") or e.get("kind") or e.get("rule") or e.get("flag") or "?"
                    ctr[(str(code), str(e.get("row") or e.get("decision_id") or e.get("id")))] += 1
                for (c, r), n in sorted(ctr.items()):
                    print("    ", c, r, n)
                ex = collections.OrderedDict()
                for e in v:
                    code = str(e.get("code") or e.get("check") or e.get("kind") or e.get("rule") or e.get("flag") or "?")
                    if code not in ex:
                        ex[code] = e
                for c, e in ex.items():
                    print("   EX", c, json.dumps(e, ensure_ascii=False)[:400])
            else:
                print("   ", json.dumps(v, ensure_ascii=False)[:300])
        elif isinstance(v, dict):
            print(" dict", k, json.dumps(v, ensure_ascii=False)[:400])
        else:
            print(" val", k, str(v)[:200])
