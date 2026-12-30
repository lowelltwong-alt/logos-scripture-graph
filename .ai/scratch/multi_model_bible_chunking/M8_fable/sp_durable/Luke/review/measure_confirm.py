"""What one confirm sitting was shown, and in what order, from the harness record (R48, R53; order of the M8 parent, 2026-12-21).
Shares, for each part: the rows file, and RP, SBLGNT and WEB each. Order, for each part: Dnn.json stood complete before any line that only the rows file of that part holds was shown, and it was not written again later (its time on disk).
Exit 1 if a share is under 99%, or a part's order is broken. usage: measure_confirm.py RECORD.jsonl PACKET_DIR SITTING OUT_DIR REPORT.json   |   --selftest"""
import collections, datetime, hashlib, json, os, sys, tempfile
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, str(Path(__file__).resolve().parent))
import read_coverage as rc  # noqa: E402
ts = lambda t: datetime.datetime.fromisoformat(t.replace("Z", "+00:00")).timestamp()  # noqa: E731


def measure(rec, D, k, O):
    T = json.loads((D / ("todo_C%d.json" % k)).read_text(encoding="utf-8")); seen = rc.shown(rec); F = {(p["part"], n): (D / f).read_text(encoding="utf-8") for p in T["parts"] for f, n in zip(p["files"], ("text", "rows"))}
    allsq = {q: rc.sq(t) for q, t in F.items()}; R = {}
    own = {i: {x for line in F[i, "rows"].split("\n") for x in rc.pieces(line) if len(x) > 40 and not any(x in v for q, v in allsq.items() if q != (i, "rows"))} for i in {p["part"] for p in T["parts"]}}; first = {}; used = set()
    for line in rec.split("\n"):
        try: r = json.loads(line)
        except ValueError: continue
        c = (r.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if not isinstance(b, dict) or b.get("type") != "tool_result" or b.get("tool_use_id") in used or not r.get("timestamp"): continue
            used.add(b.get("tool_use_id")); t = b.get("content"); t = rc.sq(t if isinstance(t, str) else " ".join(y.get("text", "") for y in t or [] if isinstance(y, dict)))
            for i in own:
                if i not in first and any(x in t for x in own[i]): first[i] = r["timestamp"]
    for p in T["parts"]:
        i = p["part"]; S = collections.defaultdict(lambda: [0, 0]); miss = []
        for n in ("text", "rows"):
            for m, line in enumerate(F[i, n].split("\n"), 1):
                g = "rows" if n == "rows" else next((x for x in ("RP", "SBL", "WEB") if line.startswith(x + ": ")), "text")
                for x in rc.pieces(line): ok = x in seen; S[g][0] += len(x); S[g][1] += len(x) if ok else 0; miss += [] if ok else ["%s:%d" % (n, m)]
        f = O / ("D%02d.json" % i); at = f.stat().st_mtime if f.exists() else None; ok = bool(at and i in first and at < ts(first[i]))
        R["%02d" % i] = {"shares_shown": {g: round(v[1] / v[0], 4) for g, v in S.items() if v[0]}, "not_shown": sorted(set(miss))[:20], "D_last_written": at and datetime.datetime.fromtimestamp(at, datetime.timezone.utc).isoformat().replace("+00:00", "Z"), "rows_first_shown": first.get(i), "D_sha256": hashlib.sha256(f.read_bytes()).hexdigest() if f.exists() else None, "D_before_rows_and_unchanged": ok}
    low = min(s for x in R.values() for s in x["shares_shown"].values())
    return {"schema": "m8_luke_confirm_measured.v1", "sitting": k, "parts": R, "least_share": low, "accepted": low >= 0.99 and all(x["D_before_rows_and_unchanged"] for x in R.values()), "limit": "It shows what was displayed and when, never whether it was weighed. The reader had read the book plan before any part."}


def selftest():
    bad = 0
    for name, order, cut, want in (("right order", "tdr", 0, True), ("D after the rows", "trd", 0, False), ("D changed after the rows", "tdrd", 0, False), ("rows shown in part", "tdr", 400, False), ("no D", "tr", 0, False)):
        with tempfile.TemporaryDirectory() as q:
            D = Path(q); text = "# head of the text file\n" + "\n".join("## 1:%d\nRP: %s\nSBL: %s\nWEB: %s" % (i, "alpha%d " % i * 20, "beta%d " % i * 20, "gamma%d " % i * 20) for i in range(1, 9)); rows = "\n".join("- boundary_rationale: %s" % ("delta%d words of a reason " % i * 12) for i in range(1, 9))
            (D / "P01_text.md").write_text(text, encoding="utf-8"); (D / "P01_rows.md").write_text(rows, encoding="utf-8"); (D / "todo_C1.json").write_text(json.dumps({"parts": [{"part": 1, "files": ["P01_text.md", "P01_rows.md"]}]}), encoding="utf-8"); L = []; t = 1.7e9
            for n, c in enumerate(order):
                t += 60
                if c == "d": (D / "D01.json").write_text("{}", encoding="utf-8"); os.utime(D / "D01.json", (t, t))
                else: L.append(json.dumps({"timestamp": datetime.datetime.fromtimestamp(t, datetime.timezone.utc).isoformat().replace("+00:00", "Z"), "message": {"content": [{"type": "tool_result", "tool_use_id": "x%d" % n, "content": text if c == "t" else rows[:len(rows) - cut]}]}}))
            got = measure("\n".join(L), D, 1, D)["accepted"]; bad += got != want; print("%s: %s" % (name, "PASS" if got == want else "FAIL"))
    return bad


if __name__ == "__main__":
    if "--selftest" in sys.argv: sys.exit(selftest())
    o = measure(Path(sys.argv[1]).read_text(encoding="utf-8"), Path(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4]))
    with open(sys.argv[5], "xb") as fh: fh.write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print("accepted" if o["accepted"] else "REFUSED", "least share", o["least_share"], {i: (min(x["shares_shown"].values()), x["D_before_rows_and_unchanged"]) for i, x in o["parts"].items()}); sys.exit(0 if o["accepted"] else 1)
