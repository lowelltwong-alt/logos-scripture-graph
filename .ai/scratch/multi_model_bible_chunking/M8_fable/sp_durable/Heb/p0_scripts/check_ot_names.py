"""Every Old Testament source a row names must carry the tier its evidence has (no Old Testament text is pinned):
REPORTED when the book strategy or the hardness entry names that book and chapter; ASSUMED when no pinned file does; never MEASURED, EXTRACTED or INFERRED, never bare.
Where a pinned file names the chapter only, the verse numbers are the writer's own: 'Ps 95:7-11 (ASSUMED)' stands if the row also gives the chapter as REPORTED.
The label is the next tier word after the name within the same list item or field. Titles of the plan's parents are skipped. Exit 1 on any fault.
usage: check_ot_names.py ROWS.jsonl PINNED.md [PINNED2 ...]"""
import json, re, sys
from pathlib import Path
B = {"Ps": "Psalm", "Psalm": "Psalm", "Gen": "Genesis", "Genesis": "Genesis", "Exod": "Exodus", "Exodus": "Exodus", "Num": "Numbers", "Numbers": "Numbers", "Deut": "Deuteronomy", "Deuteronomy": "Deuteronomy", "Josh": "Joshua", "Joshua": "Joshua", "2 Sam": "2 Samuel", "2 Samuel": "2 Samuel",
     "Prov": "Proverbs", "Proverbs": "Proverbs", "Isa": "Isaiah", "Isaiah": "Isaiah", "Jer": "Jeremiah", "Jeremiah": "Jeremiah", "Hab": "Habakkuk", "Habakkuk": "Habakkuk", "Hag": "Haggai", "Haggai": "Haggai", "Lev": "Leviticus", "Leviticus": "Leviticus"}
N = re.compile(r"\b(%s)\.? (\d+)(?!\d)" % "|".join(sorted(map(re.escape, B), key=len, reverse=True))); T = re.compile(r"\((MEASURED|EXTRACTED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\b"); names = lambda s: {(B[m.group(1)], m.group(2)) for m in N.finditer(s)}
full = lambda s: {(B[m.group(1)], m.group(2), m.group(3)) for m in re.finditer(N.pattern + r":(\d+)", s)}; texts = [Path(p).read_text(encoding="utf-8") for p in sys.argv[2:]]; verses = set().union(*map(full, texts))
pinned = set().union(*(names(Path(p).read_text(encoding="utf-8")) for p in sys.argv[2:])); rows = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n") if l]; bad = seen = 0
for r in rows:
    chap = {(B[m.group(1)], m.group(2)) for v in r.values() for m in N.finditer(json.dumps(v, ensure_ascii=False)) if (lambda t: t and t.group(1) == "REPORTED")(T.search(json.dumps(v, ensure_ascii=False), m.end()))}
    for f, v in r.items():
        if f in ("parent_collection", "parent_id"): continue
        for item in (v if isinstance(v, list) else [v]):
            for m in N.finditer(str(item)):
                seen += 1; t = T.search(str(item), m.end()); got = t.group(1) if t else "NONE"; want = "REPORTED" if (B[m.group(1)], m.group(2)) in pinned else "ASSUMED"
                k = (B[m.group(1)], m.group(2)); vs = re.match(r":(\d+)", str(item)[m.end():])
                if got == "ASSUMED" and k in pinned and vs and k + (vs.group(1),) not in verses and k in chap: continue
                if got != want: bad += 1; print("%s %s: %s is %s, not %s | %s" % (r["decision_id"], f, m.group(0), got, want, str(item)[max(0, m.start() - 60):m.end() + 60]))
print("names", seen, "faults", bad, "| the pinned files name", len(pinned)); sys.exit(bool(bad))
