"""Sort the SCENE sign notes into cases for the rewrite. usage: sign_cases.py CONTEXTS.json LIST.jsonl"""
import collections, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
C = [x for x in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")) if x["kind"] == "SCENE"]
L = [json.loads(l) for l in Path(sys.argv[2]).read_text(encoding="utf-8").split("\n") if l]
per = collections.Counter((e["row"], e["field"], e["verse"]) for e in L)  # all kinds: how many descriptions name this verse in this field
cases = collections.Counter()
for x in C:
    k = int(x["signed"].split("||")[0].strip()); same = per[(x["row"], x["field"], x["verse"])]
    cases[("found " + x["found"], "one sign" if k == 1 else "%s signs" % ("2" if k == 2 else "3+"), "alone in field" if same == 1 else "verse named %d times in field" % same)] += 1
for k, v in sorted(cases.items(), key=lambda kv: -kv[1]): print(v, " / ".join(k))
