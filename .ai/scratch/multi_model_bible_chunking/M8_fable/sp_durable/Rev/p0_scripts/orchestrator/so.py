import json, sys
for o in json.load(open(sys.argv[1], encoding="utf-8"))["fixup_orders"][:1]: print(o["row_id"], o["fields"], "\n", o["order"][:1800])
