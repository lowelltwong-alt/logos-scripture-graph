import json, sys
sys.stdout.reconfigure(encoding="utf-8"); d = json.load(open(sys.argv[1], encoding="utf-8"))
def walk(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items():
            if any(t in str(k) for t in ("WAY_NOTICE", "CITATION", "SON_OF_MAN", "SEQUENCE_PALIN", "IMMEDIACY")): print(p + "/" + k, json.dumps(v, ensure_ascii=False)[:900])
            else: walk(v, p + "/" + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            if isinstance(v, dict) and any(t in json.dumps(v)[:200] for t in ("WAY_NOTICE", "CITATION", "SON_OF_MAN", "SEQUENCE_PALIN", "IMMEDIACY")): print(p, i, json.dumps(v, ensure_ascii=False)[:900])
print(list(d)[:20]); walk(d)
