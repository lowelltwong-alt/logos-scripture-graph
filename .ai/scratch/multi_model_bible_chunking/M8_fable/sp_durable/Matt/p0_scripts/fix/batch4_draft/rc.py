import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); d["closures_as_rows"] += [{"from": "13:53", "to": "13:58"}, {"from": "19:1", "to": "19:2"}]; d["closures_as_rows"].sort(key=lambda x: tuple(map(int, x["from"].split(":")))); open(sys.argv[2], "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
