from pathlib import Path
p = Path("val.py"); t = p.read_text(encoding="utf-8")
def r(a, b):
    global t; assert t.count(a) == 1, (t.count(a), a[:80]); t = t.replace(a, b)
r('import argparse\nimport json\n', 'import argparse\nimport hashlib\nimport json\n')
r("      other verses. Every other cal_no_onset opening and every other closure is checked as before\n", '''      other verses. Every other cal_no_onset opening and every other closure is checked as before
      --owner-exception FILE (added 2026-12-21; without it nothing changes): one named row, 13:53-13:58 (OWNER_EXC below),
      may open at 13:53, hold that closure at its head and cross the start of P30 at 13:54. The row is written here, not
      in FILE; FILE must repeat it exactly, carry the owner's question, words, time and source, and quote the judge's
      sentence on 13:53 out of RULING.json (digest and words checked). Every other row is checked as before
''')
r("C7_CLOSURES = [", '''OWNER_EXC = {"decision_id": "M8-Matt-089", "writer_decision_id": "W05-17", "from": "13:53", "to": "13:58",
             "unit_type": "narrative_scene", "section": "P30"}
OWNER_EXC_RULES = ["C1 opening at 13:53", "C7 closure 13:53", "SEAMS before 13:54"]
C7_CLOSURES = [''')
r('    ap.add_argument("--ruled")\n', '    ap.add_argument("--ruled")\n    ap.add_argument("--owner-exception")\n')
r("    woe, diff = fam(", '''    exc = None
    if a.owner_exception:
        xj = json.loads(Path(a.owner_exception).read_text(encoding="utf-8"))
        ow, jd = xj.get("owner") or {}, xj.get("judge") or {}
        rb = (BK / "decision_trail/judge/RULING.json").read_bytes()
        if xj.get("schema") != "m8_matt_owner_exception.v1" or xj.get("row") != OWNER_EXC \\
                or xj.get("rules_not_applied_to_this_row") != OWNER_EXC_RULES:
            raise SystemExit("ERROR: --owner-exception names something other than the one row 13:53-13:58")
        if not all(len(str(ow.get(k) or "").strip()) > 9 for k in ("question", "words", "at", "source")) \\
                or not re.match(r"20\\d\\d-\\d\\d-\\d\\dT\\d\\d:\\d\\d:\\d\\d", str(ow["at"])):
            raise SystemExit("ERROR: --owner-exception lacks the owner's question, words, time or source")
        if jd.get("sha256") != hashlib.sha256(rb).hexdigest() or len(str(jd.get("words") or "")) < 60 \\
                or jd["words"] not in json.loads(rb)["formula_exceptions"]:
            raise SystemExit("ERROR: --owner-exception does not quote the judge's sentence of this RULING.json")
        exc = OWNER_EXC
    woe, diff = fam(''')
r("            for pid, ps, _ in parents:\n                if ps != vs[0] and ps in vs:\n", '''            isx = bool(exc) and (vs[0], vs[-1]) == (cv(exc["from"]), cv(exc["to"])) and ut == exc["unit_type"] \\
                and r.get("writer_decision_id") == exc["writer_decision_id"] \\
                and str(r.get("parent_collection") or "")[:3] == exc["section"]
            for pid, ps, _ in parents:
                if ps != vs[0] and ps in vs and not (isx and ps == (13, 54)):
''')
r('or pc[:3] != home:', 'or pc[:3] != (exc["section"] if isx else home):')
r('and ut == "discourse_closure"):\n                problems.append("%s: opens at', 'and ut == "discourse_closure") and not isx:\n                problems.append("%s: opens at')
r("            for cs, ce in C7_CLOSURES:\n                if (cs, ce) in ruled and", "            for cs, ce in C7_CLOSURES:\n                if isx and cs == (13, 53):\n                    continue\n                if (cs, ce) in ruled and")
p.write_bytes(t.encode("utf-8"))
