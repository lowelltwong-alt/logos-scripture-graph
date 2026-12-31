"""K1 section 4 (E-65): every number in TOOLKIT.md, classified acts_measured / lineage / neither.
Exclusions per the brief (verse and chapter references, dates, digests, ledger ids) plus identifiers/labels/code-line
locations, each counted by category. Reads TOOLKIT.md and this lane's own k1_measured.json / k1_strategy.json."""
import collections, json, os, re

OUT = os.path.dirname(os.path.abspath(__file__))
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
with open(os.path.join(SP, "Acts", "tools", "TOOLKIT.md"), encoding="utf-8") as f:
    TK = f.read().split("\n")
claims = json.load(open(os.path.join(OUT, "k1_measured.json"), encoding="utf-8"))["claims"]
sj = json.load(open(os.path.join(OUT, "k1_strategy.json"), encoding="utf-8"))
claims += sj["claims"]
PM = sj["provenance_measures"]

EXCL = [  # (category, regex) applied in order; matched spans are blanked
    ("digest", r"(?<![0-9a-f])(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{12,64}(?![0-9a-f])"),
    ("date", r"\d{4}-\d{2}-\d{2}(?:T[\d:.]+Z?)?"),
    ("ledger_id", r"\b(?:E|OW|L)-\d+"),
    ("code_point", r"U\+[0-9A-Fa-fX]{4,5}"),
    ("code_line_locations", r"\(lines? \d+(?:, \d+)*\)|\blines \d+ and \d+\b|\bline \d+\b"),
    ("verse_ref", r"(?:(?:web|rp|sbl):)?Acts\.\d+\.\d+(?:-(?:\d+\.)?\d+)?"),
    ("verse_ref", r"\b\d+:\d+[ab]?(?:[-\u2013/]\d+(?::\d+)?[ab]?)*"),
    ("verse_ref", r"\[v\] \d+"),
    ("chapter_ref", r"\b\d+:(?=\s\d)"),
    ("chapter_ref", r"\[19, 24, 28\]"),
    ("chapter_ref", r"\bchapters? \d+(?:(?:, | and )\d+)*"),
    ("chapter_ref", r"Longest chapter: \d+|then \d+ \(|Shortest: \d+"),
    ("verse_ref", r"\bverse 0\b"),
    ("other_book_ref", r"\bLuke \d+|\b1 Cor\b"),
    ("identifier", r"\bCC BY \d\.\d\b"),
    ("identifier", r"\b[A-Z]+(?:-[A-Z]+)*-\d+\b"),
    ("identifier", r"\b[A-Za-z]+-\d+\b"),
    ("identifier", r"#e\d+|§\d+"),
    ("identifier", r"[A-Za-z_]+\d+(?:-[A-Za-z]*\d+)*\w*"),
    ("identifier", r"\b\d+[A-Za-z_]\w*"),
    ("identifier", r"\(\d\)|\brung \d\b"),
]
NUM = re.compile(r"\d+(?:\.\d+)?%?")
excl_counts = collections.Counter()
by_line = collections.defaultdict(list)
for c in claims:
    vals = [w for w in c["written"] if re.fullmatch(r"\d+", w)]
    by_line[c["line"]].append((c["id"], vals, c["measured"], c["ok"], c.get("script", "k1_measure.py")))
ALIAS = {84: [83], 221: [24], 247: [31], 283: [213, 282], 316: [], 25: [25]}


def claim_pool(line):
    pool = []
    for ln in [line] + ALIAS.get(line, []):
        for cid, vals, meas, ok, scr in by_line.get(ln, []):
            for v in vals:
                pool.append([v, cid, ok, scr])
    return pool


def enum_count(line, start, end, rx):
    s = TK[line - 1]
    a = s.index(start) + len(start)
    b = s.index(end, a)
    return len(re.findall(rx, s[a:b]))


MANUAL = {  # (line, value, occurrence) -> (class, basis, measured, script)
    (239, "11", 1): ("acts_measured", "enumeration count in the same sentence (members listed)", enum_count(239, "runs 11 members (", ")", r"[a-z_0-9]+"), "k1_numbers.py"),
    (246, "2", 1): ("acts_measured", "enumeration count in the same sentence (licence strings listed)", enum_count(246, "the 2 licence strings (", ")", r"\"[^\"]+\""), "k1_numbers.py"),
    (246, "16", 1): ("acts_measured", "enumeration count in the same sentence (keys listed)", enum_count(246, "16 structural keys (", "listed in", r"`[a-z_]+`"), "k1_numbers.py"),
    (246, "78", 1): ("acts_measured", "formula keys of acts_device_inventory.json containing '_'", PM["formula keys with _"], "k1_strategy.py"),
    (252, "12", 1): ("acts_measured", "the plan's part count (W01-W12)", next(c["measured"][0] for c in sj["claims"] if c["id"] == "STR.parts_eq_plan"), "k1_strategy.py"),
    (273, "10", 1): ("acts_measured", "enumeration count in the same sentence (files listed with lines)", len(re.findall(r"`[^`]+\.py` \(lines", TK[272])), "k1_numbers.py"),
    (315, "36", 1): ("acts_measured", "enumeration count in the same sentence (JSON paths listed)", len(re.findall(r"`[A-Za-z0-9]+/[^`]+\.json`", TK[314])), "k1_numbers.py"),
    (316, "2", 1): ("acts_measured", "enumeration count in the same sentence (toolkits listed)", len(re.findall(r"`[A-Za-z0-9]+/tools/TOOLKIT\.md`", TK[315])), "k1_numbers.py"),
}
numbers = []
for i, s in enumerate(TK, 1):
    masked = s
    for cat, rx in EXCL:
        def blank(m, cat=cat):
            if NUM.search(m.group(0)):
                excl_counts[cat] += len(NUM.findall(m.group(0)))
            return " " * len(m.group(0))
        masked = re.sub(rx, blank, masked)
    pool = claim_pool(i)
    occ = collections.Counter()
    table_row = re.match(r"^\| (P\d\d|W\d\d) \|", s)
    for m in NUM.finditer(masked):
        v = m.group(0)
        occ[v] += 1
        ctx = s[max(0, m.start() - 40):m.end() + 25].replace("\n", " ")
        rec = {"line": i, "value": v, "text": ctx}
        if table_row and v == re.split(r" \| ", s)[2]:
            rec.update({"class": "acts_measured", "script": "k1_strategy.py", "measured": v, "basis": "WEB verse recount of the span (STR.parent_counts / STR.part_counts_seams)"})
        elif (i, v, occ[v]) in MANUAL:
            cl, basis, meas, scr = MANUAL[(i, v, occ[v])]
            rec.update({"class": cl, "basis": basis, "measured": str(meas), "script": scr})
            if str(meas) != v:
                rec["mismatch"] = True
        else:
            hit = next((p for p in pool if p[0] == v), None)
            if hit:
                pool.remove(hit)
                rec.update({"class": "acts_measured", "script": hit[3], "measured": v if hit[2] else "DIFF in " + hit[1], "basis": "claim " + hit[1]})
                if not hit[2]:
                    rec["mismatch"] = True
            elif re.search(r"(?i)\b(rom(ans)?|john|dan(iel)?|ezek(iel)?|1cor|lineage)\b", s[max(0, m.start() - 80):m.end() + 40]) and False:
                rec.update({"class": "lineage"})
            else:
                rec.update({"class": "neither", "script": None, "measured": None, "basis": "not re-measurable from the pinned bytes by this lane"})
        numbers.append(rec)
summ = collections.Counter(r["class"] for r in numbers)
summary = {"total": len(numbers), "by_class": dict(summ), "mismatches": sum(1 for r in numbers if r.get("mismatch")), "excluded_by_category": dict(excl_counts)}
json.dump({"numbers": numbers, "summary": summary}, open(os.path.join(OUT, "k1_numbers.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("SUMMARY", json.dumps(summary))
for r in numbers:
    if r["class"] != "acts_measured" or r.get("mismatch"):
        print("L%d %s [%s] ...%s..." % (r["line"], r["value"], r["class"] + ("/MISMATCH" if r.get("mismatch") else ""), r["text"][:75]))
