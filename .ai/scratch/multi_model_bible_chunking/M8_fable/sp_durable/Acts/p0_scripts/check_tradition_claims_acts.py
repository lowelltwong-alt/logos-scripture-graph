"""Sentences in landed rows that may say what a church, tradition, school or group of interpreters teaches (asked for by
the M8 orchestrator on 2026-12-15). Every field is read. A hit is a sentence with one of the words below; each is read by a
person, because some of the words are also Acts' own. "Church", "fathers", "school" and "reception" are ordinary words of Acts
(5:11, 7:2, 19:9), so they count only beside a word that says what someone holds.
usage: check_tradition_claims.py ROWS.jsonl [...]"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
W = re.compile(r"\b(Catholic|Protestant|Orthodox|Reformed|Lutheran|Calvin\w*|Luther|Augustin\w*|Chrysostom|Jerome|Origen|"
               r"[Pp]atristic|Church Fathers?|Pentecostal\w*|[Cc]essationist\w*|Restorationist\w*|Oneness|Anglican\w*|Baptists?|Methodist\w*|Adventist\w*|Jehovah\w*|[Dd]enomination\w*|[Cc]onfessional|[Tt]raditions?|[Tt]eaches|[Tt]aught by|"
               r"holds? that|[Ii]nterpreters|[Cc]ommentators?|[Ss]cholars?|[Rr]abbinic|[Ee]xegetes?|readers (?:have|differ|divide)|"
               r"(?:[Cc]hurch(?:es)?|[Ss]chools?|[Tt]heologians|[Rr]eaders) (?:\w+ )?(?:hold|teach|read|see|understand|take|claim|argue|baptize|held|taught|differ|divide)\w*|"
               r"history of (?:interpretation|reception)|reception history)\b")
LINES = [x for x in json.loads((Path(__file__).resolve().parents[1] / "acts_device_inventory.json").read_text(encoding="utf-8"))["attribution"].values()]


def walk(x, k=""):
    if isinstance(x, str):
        yield k, x
    elif isinstance(x, (list, dict)):
        for a, y in (x.items() if isinstance(x, dict) else ((k, z) for z in x)):
            yield from walk(y, a if not k else k)


hits = []
for f in sys.argv[1:]:
    for r in map(json.loads, Path(f).read_text(encoding="utf-8").splitlines()):
        for k, t in walk(r):
            if k in ("attribution",):
                continue
            for x in LINES:   # the licence lines are no claim; only their own words are set aside
                t = t.replace(x, "\n")
            for s in re.split(r"(?<=[.;])\s+|\n", t):
                if W.search(s):
                    hits.append((r["decision_id"], k, sorted(set(m[0] for m in W.finditer(s))), s.strip()))
print(json.dumps({"sentences": len(hits), "rows": len({h[0] for h in hits})}))
for d, k, w, s in hits:
    print("-", d, k, "/".join(w), "|", s[:300])
