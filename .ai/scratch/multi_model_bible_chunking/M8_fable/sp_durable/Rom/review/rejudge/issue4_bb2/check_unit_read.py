"""The reading gate for the whole-book judge's reading units (issue 4, BB2). A new file; check_packet_read.py stays as it is.
Its first sitting (stage B, 28 files) did not fit the judge's memory, so it reads in three units, each saving its own notes:
  U1 the table of doubts, the rules and the eight joins; U2 the rulings on parts 1-5; U3 the rulings on parts 6-9 (each unit also holds the table and the rules).
Reads the stored record of the run, never what the run says. A unit PASSES only when, between the LAST message that opens it ("[[BB2 READING UNIT Ux]]")
and the LAST save of its notes (notes_Ux.json, by Write, Edit or a shell command),
 1 every file of the unit stands in tool results at 100% (every 60-character piece of it; 99.995% allows only rounding),
 2 the run's memory was not shortened (a compaction inside the unit means the unit is read again, never the whole stage),
 3 no file of stage C or D was shown anywhere in the record (more than 2% of the text only it holds).
--close PASSES when all three units pass and ruling.json was saved after the last of the three notes; a compaction in the closing sitting is reported, not refused (the close works from saved notes).
usage: check_unit_read.py RECORD.jsonl --packets DIR --unit U1|U2|U3|close   |   --selftest"""
import json, re, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
for d in (HERE.parent / "coverage", HERE.parent.parent / "coverage", Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\review\coverage")):
    if (d / "read_coverage_rom.py").exists(): sys.path.insert(0, str(d)); break
import read_coverage_rom as C
SHARED = ["BB2_B1_table_and_doubts_01.md", "BB2_B3_rules_01.md", "BB2_B3_rules_02.md"]
UNITS = {"U1": SHARED + ["BB2_B4_joins_%02d.md" % i for i in range(1, 7)],
         "U2": SHARED + ["BB2_B2_PB_W1_01.md", "BB2_B2_PB2_W1_01.md", "BB2_B2_PB_W2_01.md", "BB2_B2_PB_W2_02.md", "BB2_B2_PB_W2_03.md", "BB2_B2_PB_W3_01.md", "BB2_B2_PB2_W3_01.md", "BB2_B2_PB2_W3_02.md",
                         "BB2_B2_PB_W4_01.md", "BB2_B2_PB_W4_02.md", "BB2_B2_PB_W4_03.md", "BB2_B2_PB_W5_01.md", "BB2_B2_PB_W5_02.md", "BB2_B2_PB_W5_03.md"],
         "U3": SHARED + ["BB2_B2_PB_W6_01.md", "BB2_B2_PB_W7_01.md", "BB2_B2_PB_W8_01.md", "BB2_B2_PB_W9_01.md", "BB2_B2_PB2_W9_01.md"]}
MARK = "[[BB2 READING UNIT %s]]"; WHOLE = .99995
def events(text):
    """[(line, kind, payload)]: kind is open (a message from the coordinator naming units), shown, save (path or command), compact"""
    out = []
    for n, l in enumerate(text.split("\n")):
        try: r = json.loads(l)
        except ValueError: continue
        if r.get("isCompactSummary"): out.append((n, "compact", "")); continue
        c = (r.get("message") or {}).get("content")
        if r.get("type") == "user" and isinstance(c, str): out.append((n, "open", c)); continue
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "text" and r.get("type") == "user": out.append((n, "open", b.get("text", "")))
            elif b.get("type") == "tool_result":
                t = b.get("content"); t = t if isinstance(t, str) else " ".join(x.get("text", "") for x in t or [] if isinstance(x, dict)); out.append((n, "shown", C.sq(re.sub(r"(?m)^\s*\d+(\t|\u2192)", "", t))))
            elif b.get("type") == "tool_use":
                i = b.get("input") or {}; nm = b.get("name")
                if nm in ("Write", "Edit", "MultiEdit"): out.append((n, "save", str(i.get("file_path", ""))))
                elif nm in ("Bash", "PowerShell"): out.append((n, "save", str(i.get("command", ""))))
    return out
def load(folder):
    man = [json.loads(l) for l in (Path(folder) / "MANIFEST.v1.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]; man = [m for m in man if m["packet"] == "BB2"]
    return man, {m["file"]: (Path(folder) / m["file"]).read_text(encoding="utf-8") for m in man}
def later_shown(ev, man, texts):
    later = [m["file"] for m in man if m["stage"] > "B"]; known = "\n".join(C.sq(t) for f, t in texts.items() if f not in later); seen = "\n".join(t for _, k, t in ev if k == "shown"); bad = []
    for f in later:
        q = [p for l in texts[f].split("\n") for p in C.pieces(l) if len(p) == 60 and p not in known]; g = sum(p in seen for p in q) / max(1, len(q))
        if len(q) < 5: bad.append("%s holds too little text of its own to be told apart" % f)
        if g > .02: bad.append("%s belongs to a later stage and was already shown (%.0f%%)" % (f, 100 * g))
    return bad
def unit(text, folder, u, ev=None, man=None, texts=None):
    if man is None: man, texts = load(folder)
    ev = ev if ev is not None else events(text); bad = []; files = UNITS[u]; name = "notes_%s.json" % u
    stage_b = sorted(m["file"] for m in man if m["stage"] == "B")
    if sorted(set(f for v in UNITS.values() for f in v)) != stage_b: bad.append("the three units do not cover stage B exactly")
    saves = [n for n, k, t in ev if k == "save" and t.replace("\\", "/").rstrip("'\" ").endswith(name) or (k == "save" and name in t and (">" in t or "write" in t.lower() or "Set-Content" in t or "Out-File" in t))]
    if not saves: return {"unit": u, "files": len(files), "verdict": "REFUSED", "problems": ["%s was not saved" % name], "window": None}
    s = saves[-1]; opens = [n for n, k, t in ev if k == "open" and MARK % u in t and n < s]
    if not opens: return {"unit": u, "files": len(files), "verdict": "REFUSED", "problems": ["no message opening %s stands before its notes" % u], "window": None}
    m0 = opens[-1]; seen = "\n".join(t for n, k, t in ev if k == "shown" and m0 < n < s); cov = {}
    for f in files:
        P = [p for l in texts[f].split("\n") for p in C.pieces(l)]; got = sum(len(p) for p in P if p in seen) / max(1, sum(map(len, P))); cov[f] = round(100 * got, 3)
        if got < WHOLE: bad.append("%s: only %.3f%% was shown inside the unit" % (f, 100 * got))
    if any(k == "compact" and m0 < n < s for n, k, _ in ev): bad.append("the run's memory was shortened inside the unit: read the unit again")
    bad += later_shown(ev, man, texts)
    return {"unit": u, "files": len(files), "verdict": "PASS" if not bad else "REFUSED", "problems": bad, "window": [m0, s], "lowest_percent": min(cov.values())}
def close(text, folder):
    man, texts = load(folder); ev = events(text); res = {u: unit(text, folder, u, ev, man, texts) for u in UNITS}; bad = ["%s: %s" % (u, "; ".join(r["problems"])) for u, r in res.items() if r["verdict"] != "PASS"]; info = []
    last = max((r["window"][1] for r in res.values() if r["window"]), default=None)
    rs = [n for n, k, t in ev if k == "save" and "ruling.json" in t and (last is None or n > last)]
    if not rs: bad.append("ruling.json was not saved after the three notes")
    elif any(k == "compact" and last < n < rs[-1] for n, k, _ in ev): info.append("the memory was shortened in the closing sitting (it works from the saved notes)")
    return {"unit": "close", "verdict": "PASS" if not bad else "REFUSED", "problems": bad, "info": info, "units": {u: r["verdict"] for u, r in res.items()}}
def selftest(folder):
    man, texts = load(folder); later = [m["file"] for m in man if m["stage"] > "B"]
    rd = lambda f, cut=1.0: {"type": "user", "message": {"role": "user", "content": [{"type": "tool_result", "content": "\n".join("%6d\t%s" % (i + 1, l) for i, l in enumerate(texts[f].split("\n")[: max(1, int(len(texts[f].split("\n")) * cut))]))}]}}
    op = lambda u, how="str": {"type": "user", "message": {"role": "user", "content": "The coordinator sent a message:\n" + MARK % u}} if how == "str" else {"type": "assistant", "message": {"role": "assistant", "content": [{"type": "text", "text": MARK % u}]}}
    wr = lambda name, tool="Write": {"type": "assistant", "message": {"role": "assistant", "content": [{"type": "tool_use", "name": tool, "input": {"file_path": "C:\\x\\OUT\\" + name, "content": "{}"} if tool == "Write" else {"file_path": "C:\\x\\OUT\\" + name}}]}}
    cp = {"type": "user", "isCompactSummary": True, "message": {"role": "user", "content": "summary"}}
    U = lambda u, **k: [op(u)] + [rd(f) for f in UNITS[u]] + [wr("notes_%s.json" % u)]
    allB = [rd(f) for f in UNITS["U1"] + UNITS["U2"][3:] + UNITS["U3"][3:]]
    J = lambda rows: "\n".join(json.dumps(r) for r in rows)
    cases = [("a unit read whole passes", "U1", U("U1"), "PASS"),
             ("one file cut short is refused", "U1", [op("U1")] + [rd(f, .9 if i == 4 else 1) for i, f in enumerate(UNITS["U1"])] + [wr("notes_U1.json")], "REFUSED"),
             ("a compaction inside the unit is refused", "U2", [op("U2")] + [rd(f) for f in UNITS["U2"][:9]] + [cp] + [rd(f) for f in UNITS["U2"][9:]] + [wr("notes_U2.json")], "REFUSED"),
             ("read before the unit opened (the first sitting) is refused", "U3", allB + [op("U3"), wr("notes_U3.json")], "REFUSED"),
             ("the first sitting, a compaction, then the unit read again passes", "U3", allB + [cp] + U("U3"), "PASS"),
             ("compacted inside, the unit re-sent and read again passes", "U2", [op("U2")] + [rd(f) for f in UNITS["U2"][:7]] + [cp, wr("notes_U2.json")] + U("U2"), "PASS"),
             ("notes not saved is refused", "U1", U("U1")[:-1], "REFUSED"),
             ("notes read, not written, is refused", "U1", U("U1")[:-1] + [wr("notes_U1.json", "Read")], "REFUSED"),
             ("an opening line written by the judge itself does not count", "U1", [op("U1", "assistant")] + U("U1")[1:], "REFUSED"),
             ("a stage C file shown is refused", "U1", U("U1")[:-1] + [rd(later[0])] + [wr("notes_U1.json")], "REFUSED"),
             ("the wrong unit's notes do not count", "U3", [op("U3")] + [rd(f) for f in UNITS["U3"]] + [wr("notes_U2.json")], "REFUSED"),
             ("close: three units and a ruling after them passes", "close", U("U1") + [cp] + U("U3") + [cp] + U("U2") + [wr("ruling.json")], "PASS"),
             ("close: a ruling saved before the last notes is refused", "close", U("U1") + U("U3") + [wr("ruling.json")] + U("U2"), "REFUSED"),
             ("close: one unit refused is refused", "close", U("U1") + U("U3") + [op("U2")] + [rd(f) for f in UNITS["U2"][:5]] + [cp] + [rd(f) for f in UNITS["U2"][5:]] + [wr("notes_U2.json"), wr("ruling.json")], "REFUSED")]
    wrong = []
    for name, u, rows, want in cases:
        got = (close(J(rows), folder) if u == "close" else unit(J(rows), folder, u))["verdict"]
        if got != want: wrong.append((name, got))
    return {"selftest": "PASS" if not wrong else "FAIL", "cases": len(cases), "wrong": wrong}
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        r = selftest(a[a.index("--packets") + 1]); print(json.dumps(r, ensure_ascii=False)); sys.exit(0 if r["selftest"] == "PASS" else 1)
    text = Path(a[0]).read_text(encoding="utf-8"); folder = a[a.index("--packets") + 1]; u = a[a.index("--unit") + 1]
    r = close(text, folder) if u == "close" else unit(text, folder, u); print(json.dumps(r, ensure_ascii=False, indent=1)); sys.exit(0 if r["verdict"] == "PASS" else 1)
