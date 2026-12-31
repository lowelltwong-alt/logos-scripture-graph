"""How much of its part's text a writer really had in front of it (parent's R48), measured from the harness record of the run, never
from what the writer says. Each verse of the part, in RP, SBLGNT and WEB, is cut into pieces of 80 characters; a piece counts as
seen if it stands in a tool result the run got back. It shows what was displayed, not whether it was weighed. Exit 1 when RP,
SBLGNT or WEB is under --need. Reads the record by script and prints figures only. After Matt/review/read_coverage.py.
usage: part_coverage_acts.py RECORD.jsonl --part W01 [--need 0.99] [--json OUT]  |  --selftest"""
import argparse, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
BK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BK / "tools"))
import acts_lib as A  # noqa: E402
sq = lambda s: re.sub(r"\s+", " ", s).strip()  # noqa: E731
T = A.load_witnesses()


def shown(rec):
    out = []
    for line in rec.split("\n"):
        try: r = json.loads(line)
        except ValueError: continue
        c = (r.get("message") or {}).get("content") if isinstance(r, dict) else None
        for b in c if isinstance(c, list) else []:
            if isinstance(b, dict) and b.get("type") == "tool_result":
                t = b.get("content"); out.append(t if isinstance(t, str) else "\n".join(x.get("text", "") for x in t or [] if isinstance(x, dict)))
    return sq("\n".join(out))


def raw_web():
    """verse -> its lines as the clean file prints them, for a writer that read the file itself"""
    out, ch, v = {}, None, None
    for ln in (BK / "Acts_web_clean.txt").read_text(encoding="utf-8").split("\n"):
        m = re.match(r"=+ ACTS (\d+)", ln); n = re.match(r"\[v\] (\d+) ?(.*)", ln)
        if m: ch, v = int(m[1]), None
        elif n: v = int(n[1]); out.setdefault((ch, v), []).append(n[2])
        elif v and sq(ln): out[(ch, v)].append(ln)
    return out


RAW = raw_web()
cut = lambda s: [p for p in (sq(s)[i:i + 80] for i in range(0, len(sq(s)), 80)) if len(p) > 3]  # noqa: E731


def cover(verses, seen):
    rep = {}
    for w in ("rp", "sbl", "web"):
        tot = got = 0; miss = []
        for v in verses:
            t = T[w].get(v, "")
            if not t.strip(): continue
            best = max((sum(len(p) for p in ps if p in seen) / sum(map(len, ps)) for ps in ([cut(t)] + ([[p for x in RAW.get(v, []) for p in cut(x)]] if w == "web" else [])) if ps), default=1.0)
            n = len(sq(t)); tot += n; got += n * best
            if best < 1: miss.append("%d:%d" % v)
        rep[w] = {"share_seen": round(got / tot, 4) if tot else 1.0, "verses_not_whole": miss}
    return rep


def span(part):
    p = {x["id"]: x for x in json.loads((BK / "strategy_plan_Acts.json").read_text(encoding="utf-8"))["parts"]}[part]
    a, b = (tuple(map(int, p[k].split(":"))) for k in ("start", "end"))
    return [v for v in sorted(set(T["web"]) | set(T["rp"])) if a <= v <= b]


def main():
    if "--selftest" in sys.argv:
        rec = lambda s, k="tool_result": json.dumps({"message": {"content": [{"type": k, "content": [{"type": "text", "text": s}], "text": s}]}}, ensure_ascii=True)  # noqa: E731
        V = span("W05"); full = "\n".join("%s:Acts.%d.%d\t%s" % (w, *v, T[w].get(v, "")) for w in ("rp", "sbl", "web") for v in V)
        f = "\n".join("%6d\t%s" % (i, x) for i, x in enumerate((BK / "Acts_web_clean.txt").read_text(encoding="utf-8").split("\n")))
        g = lambda r: [x["share_seen"] for x in cover(V, shown(r)).values()]  # noqa: E731
        a, b, c, d = g(rec(full)), g(rec(full[:len(full) // 6])), g(rec(full, "text")), g(rec(f))
        ok = a == [1, 1, 1] and b[0] < .8 and b[1] < .2 and b[2] == 0 and c == [0, 0, 0] and d == [0, 0, 1]
        print("selftest", "PASS" if ok else "FAIL", a, b, c, d); return not ok
    ap = argparse.ArgumentParser(); ap.add_argument("record"); ap.add_argument("--part", required=True); ap.add_argument("--need", type=float, default=.99); ap.add_argument("--json"); a = ap.parse_args()
    seen = shown(Path(a.record).read_bytes().decode("utf-8"))
    if len(seen) < 1000: sys.exit("REFUSED: the record holds %d characters of tool results, so nothing was measured; is it the run's real record (subagents/agent-ID.jsonl)?" % len(seen))
    V = span(a.part); rep = {"part": a.part, "verses": len(V), "need": a.need, "record_characters_of_tool_results": len(seen), **cover(V, seen)}
    rep["verdict"] = "PASS" if all(rep[w]["share_seen"] >= a.need for w in ("rp", "sbl", "web")) else "UNDER"
    if a.json:
        with open(a.json, "xb") as fh: fh.write((json.dumps(rep, indent=1) + "\n").encode("utf-8"))
    print(json.dumps(rep)); return rep["verdict"] != "PASS"


if __name__ == "__main__":
    sys.exit(main())
