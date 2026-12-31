"""The orchestrator's own check of one returned writer part, on a scratch copy (the same for every part).
Ported from Luke by port_landing_tools.py; names only.
  tools     check_tiling, _validate_writer_part_acts, run_validator_suite: verdicts, and the suite's HARD and FLAG members
  quotes    every "double-quoted" English string of the two reason fields stands in the WEB text of a verse that its sentence
            names, or of the row's own verses and their neighbours; every Greek run there stands in RP or SBLGNT likewise
  seam      boundary_rationale quotes words from the unit's first verse and from the verse before it (the part's and the
            book's first row excepted), and from its last verse or the verse after it
  doubt     a row that is not high says what the doubt is (one of: doubt, uncertain, unclear, could, would, might, if)
Words missing here are listed for a reader to judge; nothing is corrected. Exit 1 when a tool or a quotation fails.
usage: python -X utf8 -I -B verify_landed_part_acts.py --part W01 --rows FILE --work NEW_DIR
"""
import json, os, re, shutil, subprocess, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BK = HERE.parent
sys.path[:0] = [str(BK / "tools")]
import acts_lib as R  # noqa: E402
arg = lambda n: sys.argv[sys.argv.index(n) + 1]  # noqa: E731
W, part = Path(arg("--work")), arg("--part")
W.mkdir(parents=True)
f = W / (part + "_rows.jsonl")
shutil.copyfile(arg("--rows"), f)
rows = [json.loads(x) for x in f.read_text(encoding="utf-8").splitlines() if x.strip()]
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
run = lambda *a: subprocess.run([sys.executable, "-B", *map(str, a)], capture_output=True, text=True, encoding="utf-8", env=env)  # noqa: E731
plan = json.loads((BK / "strategy_plan_Acts.json").read_text(encoding="utf-8"))
p = next(x for x in plan["parts"] if x["id"] == part)
cv = lambda s: tuple(int(x) for x in re.findall(r"\d+", s)[-2:])  # noqa: E731


_w = R.load_witnesses()
WEB, RP, SBL = ({v: x for v, x in _w[k].items() if x.strip()} for k in ("web", "rp", "sbl"))
order = sorted(set(WEB) | set(RP))   # RP alone prints 24:7
pos = {v: i for i, v in enumerate(order)}
en = lambda s: " ".join(re.findall(r"[a-z0-9]+", R.norm_english(s).lower()))  # noqa: E731
SIGNS = re.compile("[\u2e00-\u2e05]")
REF = re.compile(r"(\d{1,2})[:.](\d{1,3})(?:-(?:(\d{1,2})[:.])?(\d{1,3}))?")


def verses(s):
    out = set()
    for m in REF.finditer(s):
        a = (int(m[1]), int(m[2]))
        b = (int(m[3] or m[1]), int(m[4])) if m[4] else a
        if a in pos and b in pos:
            out |= set(order[pos[a]:pos[b] + 1])
    return out


ct = run(BK / "tools/check_tiling.py", f, "--range", "Acts.%d.%d-Acts.%d.%d" % (cv(p["start"]) + cv(p["end"])))
va = json.loads(run(HERE / "_validate_writer_part_acts.py", f, "--part", part).stdout)
run(BK / "tools/run_validator_suite.py", f)
rep = json.loads(Path(str(f) + ".validator_report.json").read_text(encoding="utf-8")) if Path(str(f) + ".validator_report.json").is_file() else {}
badq, notes, nq, ng, nd = [], [], 0, 0, 0


def in_dictionary(t, at, e):
    """A gloss: the sentence names Abbott-Smith and a Strong's number, and the words stand in Abbott-Smith's entry for that number."""
    a = max(t.rfind("] ", 0, at), t.rfind(". ", 0, at)) + 1
    z = t.find("]", at)
    sent = t[a:z if z > 0 else len(t)]
    if "Abbott-Smith" not in sent:
        return False
    if not in_dictionary.lex:
        for x in (BK / "lexical/acts_lemmas.v1.jsonl").read_text(encoding="utf-8").splitlines():
            o = json.loads(x)
            in_dictionary.lex[o["key"]] = " " + en(re.sub("<[^>]+>|\\\\[nt]", " ", json.dumps((o.get("lexicon") or {}).get("abbott_smith"), ensure_ascii=False))) + " "
    return any((" " + e + " ") in in_dictionary.lex.get("G%04d" % int(n), "") for n in re.findall(r"\bG0*(\d{1,4})\b", sent))


in_dictionary.lex = {}
for r in rows:
    d = r["decision_id"]
    a, b = (tuple(map(int, x.split(".")[1:])) for x in r["span"].split("-"))
    i, j = pos[a], pos[b]
    near = set(order[max(0, i - 2):j + 3])
    used = {"first": 0, "before": 0, "last or after": 0}
    for fld in ("boundary_rationale", "strongest_rejected_alternative"):
        t = r[fld]
        cited = verses(t) | near
        for qm in re.finditer("[\"\u201c]([^\"\u201c\u201d]+)[\"\u201d]", t):
            q = qm.group(1)
            e = en(q)
            if re.search("[\u0370-\u03ff\u1f00-\u1fff]", q):
                continue
            if len(e.split()) < 2:
                continue
            nq += 1
            at = {v for v in cited if (" " + e + " ") in (" " + en(WEB.get(v, "")) + " ")}
            if not at and (" " + e + " ") not in (" " + " ".join(en(WEB.get(v, "")) for v in order[max(0, i - 2):j + 3]) + " "):
                if in_dictionary(t, qm.start(), e):
                    nd += 1
                    continue
                badq.append("%s %s: English not found at a cited or neighbouring verse: %r" % (d, fld, q[:70]))
            if fld == "boundary_rationale":
                used["first"] += a in at
                used["before"] += i > 0 and order[i - 1] in at
                used["last or after"] += bool({b, order[min(j + 1, len(order) - 1)]} & at)
        for m in R.GREEK_RUN.finditer(t):
            g = m.group(0).strip()
            if len(re.findall("[\u0370-\u03ff\u1f00-\u1fff]", g)) < 4:
                continue
            ng += 1
            at = {v for v in cited if g in RP.get(v, "") or g in SBL.get(v, "") or g in SIGNS.sub("", SBL.get(v, ""))}
            if not at:
                badq.append("%s %s: Greek not found at a cited or neighbouring verse: %r" % (d, fld, g[:50]))
            if fld == "boundary_rationale":
                used["first"] += a in at
                used["before"] += i > 0 and order[i - 1] in at
                used["last or after"] += bool({b, order[min(j + 1, len(order) - 1)]} & at)
    miss = [k for k, n in used.items() if not n and not (k == "before" and a == order[0])]
    if miss:
        notes.append("%s %s: no words quoted from: %s" % (d, r["span"], ", ".join(miss)))
    if r["confidence"] != "high" and not re.search(r"doubt|uncertain|unclear|\bcould\b|\bwould\b|\bmight\b|\bif\b", r["boundary_rationale"]
                                                   + r["strongest_rejected_alternative"] + str(r["device_notes"]) + str(r["counterevidence"]), re.I):
        notes.append("%s: %s confidence, and no doubt stated" % (d, r["confidence"]))
s = rep.get("summary", {})
red = ct.returncode != 0 or va["verdict"] != "GREEN" or bool(badq) or s.get("hard_status") != "GREEN"
print(json.dumps({"verdict": "RED" if red else "GREEN", "part": part, "rows": len(rows), "check_tiling_rc": ct.returncode,
                  "validator": va["verdict"], "problems": va["problems"][:8], "warnings": len(va["warnings"]),
                  "confidence": va["confidence_spread"], "suite_summary": s, "quotes_checked": {"english": nq, "of_them_dictionary": nd, "greek": ng},
                  "quotes_not_found": badq, "for_a_reader": notes}, ensure_ascii=False, indent=1))
sys.exit(1 if red else 0)
