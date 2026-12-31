"""R53 and the order of work, for the judge, from the harness record. Shares: a verse of J1 counts for RP, SBLGNT or WEB only if its whole labelled line stands in one tool result; J2 and J3 are counted by the
80-character pieces of read_coverage.py. Order: J2 must first be shown after the first step passed, J3 after the draft step passed. It shows what was displayed, never whether it was weighed.
usage: judge_shares.py SP_MATT RECORD OUT.json   |   judge_shares.py SP_MATT --selftest"""
import json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); M = Path(sys.argv[1]); sys.path[:0] = [str(M / "review"), str(M / "p0_scripts")]
import read_coverage as rc  # noqa: E402
import text_shares as ts  # noqa: E402
T = {n: (M / "review/judge" / n).read_text(encoding="utf-8") for n in ("J1_text.md", "J2_arguments.md", "J3_rows.md")}; own = {n: [p for l in t.split("\n") for p in rc.pieces(l) if len(p) >= 60 and not any(p in rc.sq(u) for m, u in T.items() if m != n)] for n, t in T.items()}
def measure(raw):
    seen = rc.shown(raw); d = {k: {"share_shown": round(x[1] / x[0], 4), "verses_not_shown_whole": x[2]} for k, x in ts.share(T["J1_text.md"], seen, rc.sq).items()}
    for n in ("J2_arguments.md", "J3_rows.md"): ps = [p for l in T[n].split("\n") for p in rc.pieces(l)]; d[n] = {"share_shown": round(sum(len(p) for p in ps if p in seen) / sum(map(len, ps)), 4)}
    at = {}
    for i, l in enumerate(raw.split("\n")):
        s = rc.shown(l)
        for n in ("J2_arguments.md", "J3_rows.md"):
            if n not in at and any(p in s for p in own[n]): at[n] = i
        for st in ("first", "draft"):
            if '"step": "%s", "pass": true' % st in s and st not in at: at[st] = i
    ok = lambda a, b: a in at and b in at and at[a] < at[b]; d["order"] = {"records": at, "J2_after_first": ok("first", "J2_arguments.md"), "J3_after_draft": ok("draft", "J3_rows.md")}
    d["accepted"] = all(d[k]["share_shown"] >= .99 for k in ("RP", "SBL", "WEB", "J2_arguments.md", "J3_rows.md")) and d["order"]["J2_after_first"] and d["order"]["J3_after_draft"]; return d
if __name__ == "__main__":
    if sys.argv[2] == "--selftest":
        L = lambda t: json.dumps({"message": {"content": [{"type": "tool_result", "content": t}]}}, ensure_ascii=False); f, g = L('{"step": "first", "pass": true}'), L('{"step": "draft", "pass": true}'); a, b, c = (L(T[n]) for n in T)
        cases = [("all, in order", [a, f, b, g, c], True), ("arguments before the first step", [a, b, f, g, c], False), ("rows before the draft step", [a, f, b, c, g], False), ("no SBLGNT", [L("\n".join(x for x in T["J1_text.md"].split("\n") if not x.startswith("SBL: "))), f, b, g, c], False), ("half the rows", [a, f, b, g, L(T["J3_rows.md"][:70000])], False), ("a line of rows shown early", [a, f, b, L("\n".join(T["J3_rows.md"].split("\n")[12:40])), g, c], False)]
        r = [measure("\n".join(x))["accepted"] == want for _, x, want in cases]; [print("ok  " if y else "FAIL", x[0]) for x, y in zip(cases, r)]; print("selftest", "PASS" if all(r) else "FAIL"); sys.exit(0 if all(r) else 1)
    d = measure(Path(sys.argv[2]).read_bytes().decode("utf-8")); Path(sys.argv[3]).write_bytes((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps({k: v["share_shown"] if "share_shown" in v else v for k, v in d.items() if k != "accepted"}, ensure_ascii=False), "accepted", d["accepted"])
