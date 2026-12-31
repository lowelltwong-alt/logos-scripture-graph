"""Build ruling_WBQ2.json from the saved units, test the corrections on private copies, run the two validators
before and after, run the last byte checks and the Greek collation. Writes only under OUT."""
import hashlib, json, os, re, subprocess, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ2"
WORK = os.path.join(OUT, "work")
QS = ["Q5", "Q6", "Q7", "Q8", "Q9", "Q10"]
SRC = {"W4": "draft_W4_rows.jsonl", "W8": "W8_rows.jsonl", "W9": "W9_rows.jsonl", "W10": "W10_rows.jsonl"}
RUN_VALIDATORS = "--novalidate" not in sys.argv

def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower().replace("ς", "σ")
def load(name):
    with open(os.path.join(WORK, name), "r", encoding="utf-8") as f:
        return json.load(f)
def wit(fn):
    d = {}
    with open(os.path.join(SP, "Rev", fn), "r", encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^Rev\.(\d+)\.(\d+)\t(.*)$", line.rstrip("\n"))
            if m:
                d[(int(m.group(1)), int(m.group(2)))] = m.group(3)
    return d
rp, sbl = wit("Rev_rp.txt"), wit("Rev_sbl.txt")

# ---- 1. assemble
answers, corrections, bchanges, nextstrat, endrev, unres = [], [], [], [], [], []
for q in QS:
    v, r = load("unit_%s_1.json" % q), load("unit_%s_2.json" % q)
    answers.append({"question": q,
                    "view_before_the_statements": {"answer": v["answer"], "confidence": v["confidence"], "why": v["why"]},
                    "what_the_statements_changed": r["what_the_statements_changed"], "case_for": r["case_for"],
                    "case_against": r["case_against"], "ruling": r["ruling"], "general_rule": r["general_rule"],
                    "places_tested": r["places_tested"], "what_would_change_it": r["what_would_change_it"],
                    "evidence": r["evidence"]})
    for c in r["corrections"]:
        corrections.append({"n": len(corrections) + 1, "part": c["part"], "row_id": c["row_id"], "field": c["field"],
                            "old": c["old"], "new": c["new"], "question": q, "reason": c["reason"]})
    bchanges += r["boundary_changes"]
    nextstrat += [{"question": q, "line": x["line"], "say_instead": x["say_instead"]} for x in r["for_the_next_strategy"]]
    endrev += [dict(x, question=q) for x in r["for_end_review"]]
    unres += [{"what": q + ": " + x["what"], "why_it_matters": x["why_it_matters"]} for x in r["unresolved"]]

# ---- 2. apply corrections on private copies
def serializer_for(line, row):
    for kw in ({"ensure_ascii": False}, {"ensure_ascii": False, "separators": (",", ":")}, {"ensure_ascii": True},
               {"ensure_ascii": True, "separators": (",", ":")}):
        if json.dumps(row, **kw) == line:
            return kw
    return None
after, apply_log, problems = {}, [], []
for part, fn in SRC.items():
    with open(os.path.join(WORK, fn), "rb") as f:
        raw = f.read()
    lines = raw.decode("utf-8").split("\n")
    assert lines[-1] == ""
    rows = [json.loads(l) for l in lines[:-1]]
    kws = [serializer_for(l, r) for l, r in zip(lines[:-1], rows)]
    if any(k is None for k in kws):
        problems.append("%s: a row does not round-trip through json.dumps; sha after is not reliable" % part)
    kw = next((k for k in kws if k), {"ensure_ascii": False})
    for c in [c for c in corrections if c["part"] == part]:
        hit = [r for r in rows if r["decision_id"] == c["row_id"]]
        cur = hit[0][c["field"]]
        n = cur.count(c["old"]) if isinstance(cur, str) else int(cur == c["old"])
        apply_log.append((c["n"], c["row_id"], c["field"], n))
        if n != 1 or not isinstance(cur, str):
            problems.append("correction %d: old found %d times" % (c["n"], n))
            continue
        hit[0][c["field"]] = cur.replace(c["old"], c["new"])
    newraw = ("\n".join(json.dumps(r, **kw) for r in rows) + "\n").encode("utf-8")
    with open(os.path.join(WORK, "corr_%s_rows.jsonl" % part), "wb") as f:
        f.write(newraw)
    with open(os.path.join(WORK, "base_%s_rows.jsonl" % part), "wb") as f:
        f.write(raw)
    after[part] = hashlib.sha256(newraw).hexdigest()
    print("part", part, "serializer", kw, "bytes", len(raw), "->", len(newraw), "sha after", after[part][:16])
print("corrections applied (n, row, field, old-count):", apply_log)
print("problems:", problems)

# ---- 3. validators, before and after
def runtool(path, *args):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    p = subprocess.run([sys.executable, "-B", path, *args], capture_output=True, text=True, encoding="utf-8", cwd=WORK, env=env)
    return p.returncode, p.stdout, p.stderr
def brief(out):
    out = out.strip()
    try:
        o = json.loads(out)
    except Exception:
        return out[-420:].replace("\n", " | ")
    keep = {}
    for k in ("status", "verdict", "summary", "hard_red", "problems", "warnings", "triage_flags", "dead_members"):
        if k in o:
            keep[k] = o[k]
    return json.dumps(keep, ensure_ascii=False)[:520]
vres = {}
if RUN_VALIDATORS:
    PV = os.path.join(SP, "Rev", "writer_lanes", "_validate_writer_part_rev.py")
    SUITE = os.path.join(SP, "Rev", "tools", "run_validator_suite.py")
    for part in SRC:
        for tag in ("base", "corr"):
            f = os.path.join(WORK, "%s_%s_rows.jsonl" % (tag, part))
            rc1, o1, e1 = runtool(PV, f, "--part", part)
            rc2, o2, e2 = runtool(SUITE, f)
            vres[(part, tag)] = (rc1, brief(o1), rc2, brief(o2))
            print("VALIDATE", part, tag, "| part validator rc", rc1, brief(o1)[:300], "| suite rc", rc2, brief(o2)[:420], "| stderr", (e1 + e2)[-200:].replace("\n", " "))
        same = vres[(part, "base")] == vres[(part, "corr")]
        print("   ", part, "before and after identical in rc and summary:", same)

# ---- 4. last byte checks
def has(v, *needles):
    return all(n in strip(rp[v]) for n in needles)
checks = {
 "elders word in 7:11 and 7:13": has((7, 11), "πρεσβυτερων") and has((7, 13), "πρεσβυτερων"),
 "robe stem in 7:9, 7:13, 7:14": all(has(v, "στολ") for v in ((7, 9), (7, 13), (7, 14))),
 "8:1 has the seal noun and the opening verb": has((8, 1), "σφραγιδα", "ηνοιξεν"),
 "8:2 has neither": not ("σφραγ" in strip(rp[(8, 2)]) or "ηνοιξ" in strip(rp[(8, 2)])),
 "8:2 and 8:6 both name angels and trumpets": has((8, 2), "αγγελ", "σαλπιγγ") and has((8, 6), "αγγελ", "σαλπιγγ"),
 "first-person seeing verb at 8:2, 13:1, 14:14, 18:1, 20:4": all(has(v, "ειδον") for v in ((8, 2), (13, 1), (14, 14), (18, 1), (20, 4))),
 "showing verb at 21:10 or 21:9": has((21, 10), "εδειξ") or has((21, 9), "δειξ"),
 "22:10 negative particle before the sealing verb (RP and SBL)": "μη σφραγισησ" in strip(rp[(22, 10)]) and "μη σφραγισησ" in strip(sbl[(22, 10)]),
}
with open(os.path.join(SP, "Rev", "Rev_web_clean.txt"), "r", encoding="utf-8") as f:
    web = f.read()
checks["WEB has a prohibition with 'seal up the words of the prophecy of this book'"] = bool(re.search(r"Don.t seal up the words of the prophecy of this book", web))
with open(os.path.join(WORK, "draft_W4_rows.jsonl"), "r", encoding="utf-8") as f:
    w4 = {json.loads(l)["decision_id"]: json.loads(l) for l in f if l.strip()}
checks["row 6:3-6:4 rationale already says 'another horse'"] = "another horse" in w4["W4-002"]["boundary_rationale"]
checks["rows 8:1 and 8:2-8:5 carry the restored strategy words"] = ("between its sixth and seventh members" in w4["W4-010"]["strongest_rejected_alternative"]
        and "between its sixth and seventh members" in w4["W4-011"]["strongest_rejected_alternative"] and "contains between members" in w4["W4-011"]["strongest_rejected_alternative"])
for k, v in checks.items():
    print("CHECK", v, "|", k)

# ---- 5. deliverable
rows_files = [{"path": x["path"], "sha256": x["sha256"]} for x in load("rows_files.json")]
doc = {"attempt_id": "rev_review_wbq2_a1", "execution_id": "rev_review_wbq2_a1#e1", "book": "Rev", "lane": "WBQ2",
       "rows_files": rows_files, "answers": answers, "corrections_on_draft": corrections, "boundary_changes": bchanges,
       "for_the_next_strategy": nextstrat, "for_end_review": endrev,
       "draft_rows_sha256_after": after,
       "greek_collation": None,
       "summary": load("final_text.json")["summary"],
       "unresolved_uncertainty": unres + load("final_text.json")["unresolved_general"],
       "e19_selfreport": load("final_text.json")["e19_selfreport"],
       "limit": "one BOSS ruling on open questions; candidate-only, non-authorizing research"}
text = json.dumps(doc, ensure_ascii=False, indent=1)
runs = re.findall(r"[\u0370-\u03FF\u1F00-\u1FFF][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F ,·’ʼ]*[\u0370-\u03FF\u1F00-\u1FFF]|[\u0370-\u03FF\u1F00-\u1FFF]", text)
allw = list(rp.values()) + list(sbl.values())
found = [any(r in w for w in allw) for r in runs]
doc["greek_collation"] = {"strings_checked": len(runs), "all_found": all(found),
                          "method": "s05_final.py scans the finished deliverable for every run of Greek-script characters and tests each as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt; this deliverable was written without Greek, naming each place by verse and position, so the scan is the proof that none slipped in or that each one found collates"}
text = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
data = text.encode("utf-8")
assert b"\r" not in data
dst = os.path.join(OUT, "ruling_WBQ2.json")
with open(dst, "wb") as f:
    f.write(data)
print("GREEK runs", len(runs), "all found", all(found), [r for r, ok in zip(runs, found) if not ok][:5])
print("DELIVERABLE", dst, "bytes", len(data), "sha256", hashlib.sha256(data).hexdigest(), "CR", data.count(b"\r"))
print("answers", len(answers), "corrections", len(corrections), "boundary_changes", len(bchanges), "strategy", len(nextstrat), "end_review", len(endrev), "unresolved", len(doc["unresolved_uncertainty"]))
