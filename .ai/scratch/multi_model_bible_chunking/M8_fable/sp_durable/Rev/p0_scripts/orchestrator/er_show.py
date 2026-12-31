import json, sys
for e in json.loads(open(sys.argv[1], encoding="utf-8").read())["end_review"]: print(e["rule"], e["row_id"], e["tokens"][:3], e["what"][:170])
