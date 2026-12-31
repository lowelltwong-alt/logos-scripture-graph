"""Locate each Acts R178 question in its reader's own file (the list is used only to locate them). For each Acts row of LIST: check the reader file's sha256
against the list; find every JSON path in the reader file whose string value equals the list's words; print a summary (counts and the path patterns), never the
words. usage, from sp_durable: locate_r178.py LIST.jsonl OUT.json"""
import collections, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); lst, out = sys.argv[1:3]; M8 = Path.cwd().parent
rows = [r for r in map(json.loads, Path(lst).read_text(encoding="utf-8").splitlines()) if r and r["book"] == "Acts"]


def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, p + "/%d" % i)
    elif isinstance(o, str): yield p, o


cache, res, pats = {}, [], collections.Counter()
for r in rows:
    f = r["reader_file"]
    if f not in cache:
        b = (M8 / f).read_bytes(); cache[f] = (hashlib.sha256(b).hexdigest(), list(walk(json.loads(b.decode("utf-8")))))
    sha, strings = cache[f]; hits = [p for p, s in strings if r["words"] is not None and s == r["words"]]
    pats.update(re.sub(r"/\d+", "/N", p) for p in hits)
    res.append({"reader": f.split("/")[-2], "question": r["question"], "verse": r["verse"], "decision_ids": r["decision_ids"], "exempt": r["exempt_parse_difference"],
                "prose_only": r["parse_difference_in_prose_only"], "words_null": r["words"] is None, "sha_ok": sha == r["reader_sha256"], "hits": hits})
Path(out).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
c = collections.Counter((x["reader"], len(x["hits"])) for x in res)
print(json.dumps({"rows": len(res), "by_reader_hits": {"%s:%d" % k: v for k, v in sorted(c.items())}, "sha_bad": sum(not x["sha_ok"] for x in res),
                  "words_null": sum(x["words_null"] for x in res), "exempt": sum(x["exempt"] for x in res), "prose_only": sum(x["prose_only"] for x in res),
                  "no_decision_ids": [x["reader"] + "#%d" % x["question"] for x in res if not x["decision_ids"]], "path_patterns": dict(pats)}, ensure_ascii=False))
