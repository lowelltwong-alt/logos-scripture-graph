"""Small measured queries on the pinned files. Each argv item is one query.
 head            formats of the witness files and top keys of the json files
 v:RP|SBL|WEB:C.V[-C.V]   print verse lines
 f:RP|SBL|WEB:C.V[-C.V]:needle   count needle (bytes as given) per verse in the range
 m:C.V           every json path in pmarks_Rev.json holding that verse
 d:C.V           every json path in rev_device_inventory.json holding that verse
 w:C.V           same for rev_web_departures.v1.json
 p:TEXT          every json path in strategy_plan_Rev.json whose string value contains TEXT
 s:REGEX         strategy lines matching (line number, first 700 chars)
 sl:A-B          strategy lines A..B
 r:ROWID:field   print a row field
 c:ROWID:field:needle   count needle in a row field
 rows            list every row id, span, confidence, unit_type, parent
"""
import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ2\work"
WIT = {"RP": "Rev_rp.txt", "SBL": "Rev_sbl.txt", "WEB": "Rev_web_clean.txt"}
ROWFILES = ["W1_rows.jsonl", "W2_rows.jsonl", "W3_rows.jsonl", "draft_W4_rows.jsonl", "W5_rows.jsonl",
            "draft_W6_rows.jsonl", "W7_rows.jsonl", "W8_rows.jsonl", "W9_rows.jsonl", "W10_rows.jsonl"]

def rd(rel):
    with open(os.path.join(SP, rel), "r", encoding="utf-8") as f:
        return f.read()

_w = {}
def wit(k):
    if k not in _w:
        d = {}
        for line in rd("Rev\\" + WIT[k]).split("\n"):
            m = re.match(r"^\D*?(\d+)[:.](\d+)\s+(.*)$", line)
            if m:
                d[(int(m.group(1)), int(m.group(2)))] = (line, m.group(3))
        _w[k] = d
    return _w[k]

def vrange(spec):
    a, _, b = spec.partition("-")
    c1, v1 = map(int, a.split("."))
    c2, v2 = map(int, (b or a).split("."))
    return (c1, v1), (c2, v2)

def walk(o, path, hit, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if hit(k):
                out.append(path + "/" + k + " (key) = " + json.dumps(v, ensure_ascii=False)[:300])
            walk(v, path + "/" + str(k), hit, out)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, (str, int, float)) and hit(str(v)):
                out.append(path + "[%d of %d] = %s" % (i, len(o), str(v)[:300]))
            elif isinstance(v, list) and v and all(isinstance(x, (str, int, float)) for x in v) and any(hit(str(x)) for x in v):
                out.append(path + "[%d of %d] = %s" % (i, len(o), json.dumps(v, ensure_ascii=False)[:300]))
            else:
                walk(v, path + "[%d]" % i, hit, out)
    elif isinstance(o, str) and hit(o):
        out.append(path + " = " + o[:400])

def versehit(cv):
    c, v = cv.split(".")
    pats = ["Rev.%s.%s" % (c, v), "%s:%s" % (c, v)]
    def hit(s):
        for p in pats:
            i = s.find(p)
            while i >= 0:
                j = i + len(p)
                before = s[i - 1] if i > 0 else " "
                if not (j < len(s) and s[j].isdigit()) and not (p[0].isdigit() and before.isdigit()):
                    return True
                i = s.find(p, i + 1)
        return False
    return hit

_rows = None
def rows():
    global _rows
    if _rows is None:
        _rows = {}
        for fn in ROWFILES:
            with open(os.path.join(WORK, fn), "r", encoding="utf-8") as f:
                for line in f:
                    if line.strip():
                        r = json.loads(line)
                        _rows[r["decision_id"]] = r
    return _rows

for q in sys.argv[1:]:
    print("##", q[:120])
    kind, _, rest = q.partition(":")
    if q == "head":
        for k in WIT:
            t = rd("Rev\\" + WIT[k]).split("\n")
            print(k, len(t), "lines; first:", repr(t[0][:70]), "parsed verses", len(wit(k)))
        for fn in ["pmarks_Rev.json", "rev_device_inventory.json", "strategy_plan_Rev.json", "rev_web_departures.v1.json"]:
            o = json.loads(rd("Rev\\" + fn))
            print(fn, type(o).__name__, [(k, type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in o.items()][:40] if isinstance(o, dict) else len(o))
    elif kind in ("v", "f"):
        parts = rest.split(":", 2)
        lo, hi = vrange(parts[1])
        for key in sorted(wit(parts[0])):
            if lo <= key <= hi:
                line, body = wit(parts[0])[key]
                if kind == "v":
                    print(line)
                else:
                    print("%d.%d count=%d" % (key[0], key[1], body.count(parts[2])))
    elif kind in ("m", "d", "w"):
        fn = {"m": "pmarks_Rev.json", "d": "rev_device_inventory.json", "w": "rev_web_departures.v1.json"}[kind]
        out = []
        walk(json.loads(rd("Rev\\" + fn)), "", versehit(rest), out)
        print(len(out), "hits")
        for o in out[:25]:
            print("  ", o)
    elif kind == "p":
        out = []
        walk(json.loads(rd("Rev\\strategy_plan_Rev.json")), "", lambda s: rest in s, out)
        print(len(out), "hits")
        for o in out[:25]:
            print("  ", o)
    elif kind == "s":
        for i, line in enumerate(rd("Rev\\book_strategy_Rev.md").split("\n"), 1):
            if re.search(rest, line):
                print(i, line[:700])
    elif kind == "sl":
        a, b = map(int, rest.split("-"))
        for i, line in enumerate(rd("Rev\\book_strategy_Rev.md").split("\n"), 1):
            if a <= i <= b:
                print(i, line[:1500])
    elif kind == "r":
        rid, field = rest.split(":", 1)
        print(json.dumps(rows()[rid][field], ensure_ascii=False))
    elif kind == "c":
        rid, field, needle = rest.split(":", 2)
        v = rows()[rid][field]
        v = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
        print("count", v.count(needle))
    elif q == "rows":
        for rid, r in rows().items():
            print(rid, r.get("span"), r.get("confidence"), r.get("unit_type"), str(r.get("parent_collection"))[:40])
