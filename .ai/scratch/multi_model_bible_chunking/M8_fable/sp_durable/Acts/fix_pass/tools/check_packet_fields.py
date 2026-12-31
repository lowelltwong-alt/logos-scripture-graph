"""R212 point 4: does each part of a record-check packet print, for EVERY passage it holds, its title, its main rival, and who held what (names with views)?
Built apart from the packet maker: it reads the printed files and compares them with the entry, the row and the two readers' own files.
  title: the entry's "about" (or, without an entry, the row's literature_type_guess) after "- About: "; rival: the row's strongest rejected alternative in the
  reasons file; who: every position's "who" at the head of its own line, as often as the entry gives it, with a view after it, and both readers' own review rows.
usage (from SP): check_packet_fields.py PACKET_DIR [--selftest]"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
D = json.loads(Path("Acts/disputes.json").read_text(encoding="utf-8")); E = {e["decision_id"]: e for e in D["entries"]}
R = {r["decision_id"]: r for r in (json.loads(x) for x in Path(D["rows_file"]).read_text(encoding="utf-8").split("\n") if x.strip())}
def sec(t, k):
    m = re.search(r"(?ms)^## %s, .*?(?=^## M8-|\Z)" % re.escape(k), t); return m.group(0) if m else ""
def check(k, reasons, records):
    bad = []; e = E.get(k); r = R[k]; title = e["about"] if e else r["literature_type_guess"]; s, q = sec(reasons, k), sec(records, k)
    if not title or "\n- About: %s\n" % title not in q: bad.append("title")
    if not r["strongest_rejected_alternative"] or "**The best rival, and why it lost.** " + r["strongest_rejected_alternative"] not in s: bad.append("rival")
    if any("%s, its own review row: {" % n not in q for n in ("The Fable reader", "The Sonnet reader")): bad.append("readers' own rows")
    if e:
        want = collections.Counter(p["who"] for p in e["positions"]); got = collections.Counter(w for w in re.findall(r"(?m)^  - (.+?) \| view: \S", q))
        if want != got: bad.append("who: %s against %s" % (dict(want), dict(got)))
    return bad
P = Path(sys.argv[1]); parts = sorted({f.name[1:3] for f in P.glob("Q[0-9][0-9]_*.md")}); bad, n, seen = [], 0, []
T = {}
for x in parts: T[x] = [(P / ("Q%s_%s.md" % (x, s))).read_text(encoding="utf-8") for s in ("reasons", "records")]
for x in parts:
    ids = re.findall(r"(?m)^## (M8-Acts-\d{3}), ", T[x][0])
    for k in ids: n += 1; seen.append(k); bad += ["part %s %s: %s" % (x, k, b) for b in check(k, *T[x])]
dup = [k for k, c in collections.Counter(seen).items() if c > 1]; miss = sorted(set(E) - set(seen))
print("parts", len(parts), "passages", n, "gaps", len(bad), "twice", dup, "entries in no part", miss); [print("  ", b[:300]) for b in bad[:12]]
if "--selftest" in sys.argv:   # planted faults, on copies in memory: each must be seen
    x = parts[-1]; k = re.findall(r"(?m)^## (M8-Acts-\d{3}), ", T[x][0])[0]; a, b = T[x]; e = E[k]; who = e["positions"][0]["who"]
    pl = {"title": (a, b.replace("\n- About: ", "\n- Abuot: ")), "rival": (a.replace("**The best rival, and why it lost.** ", "**The rival.** "), b), "who": (a, b.replace("  - %s | view: " % who, "  - someone | view: ")), "own rows": (a, b.replace("The Sonnet reader, its own review row", "A reader, its own review row"))}
    ms = [n_ for n_, (u, v) in pl.items() if not check(k, u, v)]; print("planted faults", len(pl), "missed", ms); bad += ms
sys.exit(1 if bad or dup else 0)
