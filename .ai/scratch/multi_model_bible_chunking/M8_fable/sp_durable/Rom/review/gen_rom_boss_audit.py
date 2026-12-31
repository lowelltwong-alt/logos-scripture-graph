#!/usr/bin/env python3
"""The one BOSS record of Romans, written from the rulings already given. It gives no new judgement.

It TRANSCRIBES the nine part rulings (PB2 where a fix-up ran, else PB), the class ruling TB with its two amendments, the
whole-book ruling BB with its amendment, and the byte-fix records with their confirming lane TF4. It MEASURES one thing for each
condition: that the ruling stands at its digest and that every change it ordered is in the reviewed rows. A condition that fails a
measurement is NOT MET with the reason; MET is never written to pass a gate.

HOW: each part's chain is replayed by the installed review/apply_part_ruling.py (ruling, then supplements), must land on
review/accepted/<part>_rows.jsonl, then the part's byte fixes are replayed (old once, then new) and must land on the file that
review/reviewed_book_composition.v1.json names. A fix-up order is measured by the fix-up's own change list (before = the writer's
value, after = the fix-up's value) and by the second ruling, which rules those exact bytes and leaves no order open.

usage: python -B gen_rom_boss_audit.py [--from-composition REL] --write | --check
WRITE SITE: Rom/review/rom_boss_audit.v1.json. No clock, no listing. The installed part validator is run as a subprocess.
"""
import argparse
import tempfile
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BK, SP = HERE.parent, HERE.parents[1]
sys.path.insert(0, str(HERE))
import apply_part_ruling as A  # noqa: E402

OUT = HERE / "rom_boss_audit.v1.json"
COMP = "Rom/review/reviewed_book_composition.v1.json"
COMP_PIN = "9ce4dfd9803818685193c58d0691985fd951326b9c7d49d9c9b2433a8ad6d4fc"
L = "Rom/review/landed/"
PARTS = ["W%d" % i for i in range(1, 10)]
FIXED_UP = ("W1", "W3", "W9")
FIX = {"W1": "W1_fix.json", "W2": "W2_fix.json", "W3": "W3_fix.json", "W4": "W4_fix.v2.json", "W7": "W7_fix.json", "W8": "W8_fix.json"}
TF4 = "Rom/phase0_landed/TF4/confirm_tf4.json"
LATE = [["Rom/review/byte_fix/OT_SOURCE_fix.json", "Rom/close/landed/TF5_e1/confirm_tf5.json"], ["Rom/review/byte_fix/OT_SOURCE_fix2.json", "Rom/close/landed/TF6_e1/confirm_tf6.json"], ["Rom/review/byte_fix/CORR_BATCH_2026-12-22_fix.json", "Rom/review/byte_fix/CORR_BATCH_2026-12-22_confirm.v2.json"]]  # later fixes (OW-40), not ordered by the BOSS, each with its confirming lane
AFTER_JOIN = [["Rom/review/byte_fix/KR_ROWS_2026-12-26_fix.json", "Rom/review/byte_fix/KR_ROWS_2026-12-26_confirm.json"]]  # fixes made after Lowell's joins of 2026-12-22, so they replay after the joins
READERS = "Rom/decision_trail/readers/KR%d/record_check_KR%d.json"   # the eight record readers of 2026-12-23
TB, N3, NG2 = L + "ruling_TB_BOOK.json", L + "ruling_TB_BOOK_N3_amendment.json", L + "ruling_TB_BOOK_NG2_amendment.json"
BB, BQ6 = L + "ruling_BB_BOOK.json", L + "ruling_BB_BOOK_BQ6_amendment.json"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rd(rel):
    return (SP / rel).read_bytes()


def js(rel):
    return json.loads(rd(rel).decode("utf-8"))


def ref(rel):
    return {"path": rel, "sha256": sha(rd(rel))}


def by_id(b):
    return {r["decision_id"]: r for r in (json.loads(x) for x in b.decode("utf-8").split("\n") if x.strip())}


def installed(rel):
    """The ruling stands: an install row of the review receipts holds this path at this digest."""
    _, recs = A.read_recs()
    return bool(A.installed_at(recs, "sp_durable/" + rel, sha(rd(rel))))


def holds(value, part):
    """The fix-up's lists give a whole value or the changed slice of it; an entry list is compared entry by entry."""
    if value == part or part in (None, ""):
        return True
    if isinstance(value, list):
        return all(any(x in v for v in value) for x in (part if isinstance(part, list) else [part]))
    return isinstance(value, str) and isinstance(part, str) and part in value


def amends(rel, ruling, bound_in):
    """An amendment has no install row of its own in the review receipts, so it is bound another way: it names the installed
    ruling's digest, and a later installed or pinned record names the amendment's digest. Returns the reason it fails, or ""."""
    if js(rel)["amends_ruling_sha256"] != sha(rd(ruling)):
        return "%s does not amend the installed ruling" % rel
    if sha(rd(rel)) not in rd(bound_in).decode("utf-8"):
        return "%s is not named by %s at its digest" % (rel, bound_in)
    return ""


def replace_once(rows_b, ch):
    """Replay one byte fix on the one line of its row; the bytes of every other line stay."""
    lines = rows_b.decode("utf-8").split("\n")
    at = [i for i, x in enumerate(lines) if x.strip() and json.loads(x)["decision_id"] == ch["row_id"]]
    if len(at) != 1:
        raise ValueError("%s is not one row" % ch["row_id"])
    r = json.loads(lines[at[0]])
    m = re.match(r"(\w+)\[(\d+)\]$", ch["field"])
    if m:  # one item of a list field (the 2026-12-22 batch); a change whose old text is the whole item and whose new text holds '" , "' splits the item in two
        f, k = m[1], int(m[2]); v = r[f]
        if k >= len(v) or v[k].count(ch["old"]) != 1:
            raise ValueError("%s.%s: the old text does not stand once" % (ch["row_id"], ch["field"]))
        v[k:k + 1] = json.loads('["' + ch["new"] + '"]') if (v[k] == ch["old"] and '" , "' in ch["new"]) else [v[k].replace(ch["old"], ch["new"])]
        lines[at[0]] = json.dumps(r, ensure_ascii=False)
        return "\n".join(lines).encode("utf-8")
    v = r[ch["field"]]
    flat = v if isinstance(v, str) else None
    if flat is None:
        hit = [i for i, x in enumerate(v) if ch["old"] in x]
        if len(hit) != 1 or v[hit[0]].count(ch["old"]) != 1:
            raise ValueError("%s.%s: the old text does not stand once" % (ch["row_id"], ch["field"]))
        v[hit[0]] = v[hit[0]].replace(ch["old"], ch["new"])
    else:
        if flat.count(ch["old"]) != 1:
            raise ValueError("%s.%s: the old text stands %d times" % (ch["row_id"], ch["field"], flat.count(ch["old"])))
        r[ch["field"]] = flat.replace(ch["old"], ch["new"])
    lines[at[0]] = json.dumps(r, ensure_ascii=False)
    return "\n".join(lines).encode("utf-8")


OWNER = "Rom/review/owner_joins/owner_joins.v1.json"   # Lowell's joins of 2026-12-22: no boss ruled on them, so they are replayed apart from the fixes


def owner_join(rows_b, own):
    """Replay the owner's joins on one part: the replaced rows, the retired row, then the places inside the part."""
    was, out = {x["row_id"]: x for x in own["rows_replaced"]}, []
    gone = own["row_removed"]["decision_id"]
    for x in rows_b.decode("utf-8").split("\n")[:-1]:
        r = json.loads(x)
        i = r["decision_id"]
        if i == gone:
            if r != own["row_removed"]:
                raise ValueError("%s is not the row the record retires" % i)
            continue
        if i in was:
            if r != was[i]["before"]:
                raise ValueError("%s is not the row the record replaces" % i)
            r = dict(was[i]["after"])
        r["chunk_index_in_book"] = len(out) + 1
        out.append(json.dumps(r, ensure_ascii=False))
    if len(out) != own["after"]["rows"]:
        raise ValueError("the join leaves %d rows" % len(out))
    return ("\n".join(out) + "\n").encode("utf-8")


def renumbered(rows_b, part):
    """The same rows with ids that count on without a gap: a copy for the part validator only, never installed."""
    rs = [json.loads(x) for x in rows_b.decode("utf-8").split("\n")[:-1]]
    for i, r in enumerate(rs, 1):
        r["decision_id"] = "%s-%03d" % (part, i)
    return ("\n".join(json.dumps(r, ensure_ascii=False) for r in rs) + "\n").encode("utf-8")


def fix_changes(part):
    """The part's byte fixes in order. W4 was fixed twice: its second record starts from the first one's result."""
    rec = js("Rom/review/byte_fix/" + FIX[part])
    if part != "W4":
        return [(rec, rec["changes"])]
    first = [c for c in js(BB)["row_changes_requested"] if c["part"] == "W4"]
    return [({"before": None, "after": rec["before"]}, first), (rec, rec["changes"])]


def part_condition(part, entry):
    """(verdict, how, evidence, {row: [orders that changed it]})"""
    lane = "PB2" if part in FIXED_UP else "PB"
    rel, bad, ev, n = L + "ruling_%s_%s.json" % (lane, part), [], [], {}
    if not installed(rel):
        bad.append("%s has no install row at its digest" % rel)
    touched = {}
    if part in FIXED_UP:
        one, two, chg = js(L + "ruling_PB_%s.json" % part), js(rel), js(L + "fixup_%s_changes.json" % part)
        w, f = by_id(rd("Rom/writer/%s_rows.jsonl" % part)), by_id(rd(L + "%s_rows_fx1.jsonl" % part))
        if two["rows_file"]["sha256"] != sha(rd(L + "%s_rows_fx1.jsonl" % part)):
            bad.append("the second ruling does not rule the fix-up's bytes")
        if two["fixup_orders"]:
            bad.append("the second ruling leaves %d orders open" % len(two["fixup_orders"]))
        ruled = {r["finding_id"] for r in two["rulings"]}
        for o in one["fixup_orders"]:
            mine = [c for c in chg["changes"] if o["id"] in str(c["order"])]
            if not mine:
                bad.append("%s names no change in the fix-up's list" % o["id"])
            for c in mine:
                was, now = w.get(c.get("landed_row_id") or c["row_id"]), f.get(c["row_id"])
                if "row>" in c["field"] or isinstance(c["after"], dict) or isinstance(c["before"], dict):   # a whole row
                    gone = isinstance(c["before"], dict) and c["before"]["span"] not in {x["span"] for x in f.values()}
                    if not (now == c["after"] if isinstance(c["after"], dict) else gone):
                        bad.append("%s: the whole-row change of %s is not in the fix-up's rows" % (o["id"], c["row_id"]))
                    touched.setdefault(c["row_id"], set()).add(o["id"])
                    continue
                if was is None or now is None:
                    continue                                   # a merged-away row: its text is ruled by the second ruling
                if not holds(was[c["field"]], c["before"]) or not holds(now[c["field"]], c["after"]):
                    bad.append("%s %s.%s is not as the fix-up's list says" % (o["id"], c["row_id"], c["field"]))
                touched.setdefault(c["row_id"], set()).add(o["id"])
            lost = [x for x in o["from_findings"] if not x.startswith("PB-") and x not in ruled]
            if lost:
                bad.append("%s: findings %s were not ruled again" % (o["id"], lost))
        n["fixup_orders"] = len(one["fixup_orders"])
        n["fixup_changes"] = len(chg["changes"])
        ev += [ref(L + "ruling_PB_%s.json" % part), ref(L + "%s_rows_fx1.jsonl" % part), ref(L + "fixup_%s_changes.json" % part)]
    try:
        rows, ruling, inst, _ = A.chain_rows(part, lane)
    except SystemExit as e:
        return "NOT MET", "the installed chain does not replay: %s" % e, ev + [ref(rel)], touched, n
    ev.append(ref(rel))
    n["corrections"] = len(ruling["corrections_in_order"])
    n["supplements"] = len(inst)
    n["supplement_changes"] = 0
    for k, p, _, s in inst:
        ev.append(ref(L + p.name))
        n["supplement_changes"] += len(s["corrections_in_order"])
    if rows != rd("Rom/review/accepted/%s_rows.jsonl" % part):
        bad.append("the replayed chain is not the accepted rows file")
    n["byte_fixes"] = 0
    if part in FIX:
        tf4 = rd(TF4).decode("utf-8")
        ev += [ref("Rom/review/byte_fix/" + FIX[part]), ref(TF4)]
        for rec, changes in fix_changes(part):
            if rec["before"] and sha(rows) != rec["before"]["sha256"]:
                bad.append("a byte fix does not start from the bytes before it")
            for c in changes:
                try:
                    rows = replace_once(rows, c)
                except ValueError as e:
                    bad.append("byte fix: %s" % e)
                n["byte_fixes"] += 1
            if sha(rows) != rec["after"]["sha256"]:
                bad.append("a byte fix does not land on its recorded digest")
            if rec["after"]["sha256"] not in tf4:
                bad.append("the confirming lane does not name %s" % rec["after"]["sha256"][:12])
    for ot, lane_file in LATE:
        late = js(ot)["parts"].get(part)
        if not late:
            continue
        ev += [ref(ot), ref(lane_file)]
        if sha(rows) != late["before"]["sha256"]:
            bad.append("a late fix does not start from the bytes before it")
        for c in late["changes"]:
            try:
                rows = replace_once(rows, c)
            except ValueError as e:
                bad.append("late fix: %s" % e)
        n["late_source_corrections"] = n.get("late_source_corrections", 0) + len(late["changes"])
        if sha(rows) != late["after"]["sha256"] or late["after"]["sha256"] not in rd(lane_file).decode("utf-8"):
            bad.append("a late fix does not land on its recorded digest, or its confirming lane does not name it")
    own = js(OWNER)["parts"].get(part)
    if own:
        rec = js(OWNER)
        ev += [ref(OWNER), ref(rec["decision_record"]), ref(rec["wording_check"]["path"])]
        wc = js(rec["wording_check"]["path"])
        if sha(rows) != own["before"]["sha256"]:
            bad.append("the owner's join does not start from the bytes before it")
        if sha(rd(rec["decision_record"])) != rec["decision_record_sha256"] or sha(rd(rec["wording_check"]["path"])) != rec["wording_check"]["sha256"] or wc["clean"] is not True:
            bad.append("the owner's decision record or the wording check is not as the join record says")
        try:
            rows = owner_join(rows, own)
        except ValueError as e:
            bad.append("owner's join: %s" % e)
        n["owner_joins_without_a_ruling"] = 1
        if sha(rows) != own["after"]["sha256"]:
            bad.append("the owner's join does not land on its recorded digest")
    for ot, lane_file in AFTER_JOIN:
        late = js(ot)["parts"].get(part)
        if not late:
            continue
        ev += [ref(ot), ref(lane_file)]
        if sha(rows) != late["before"]["sha256"]:
            bad.append("a fix after the join does not start from the bytes before it")
        for c in late["changes"]:
            try:
                rows = replace_once(rows, c)
            except ValueError as e:
                bad.append("fix after the join: %s" % e)
        n["corrections_after_the_join"] = n.get("corrections_after_the_join", 0) + len(late["changes"])
        if sha(rows) != late["after"]["sha256"] or late["after"]["sha256"] not in rd(lane_file).decode("utf-8"):
            bad.append("a fix after the join does not land on its recorded digest, or its confirming lane does not name it")
    have = rd(entry["path"])
    if sha(have) != entry["sha256"]:
        bad.append("%s is not at the composition's digest" % entry["path"])
    if rows != have:
        bad.append("the replayed rows are not the reviewed rows: an ordered change is missing, or a change was not ordered")
    how = ("MEASURED by script: the ruling has an install row at its digest; replaying %s gives the reviewed rows of %s byte for byte"
           % (", ".join("%d %s" % (v, k.replace("_", " ")) for k, v in n.items()), part))
    return ("NOT MET" if bad else "MET"), ("; ".join(bad) if bad else how), ev, touched, n


def validator(entry, part, path=None):
    r = subprocess.run([sys.executable, "-B", str(BK / "writer_lanes" / "_validate_writer_part_rom.py"), str(path or SP / entry["path"]),
                        "--part", part, "--attempt", "rom_writer_%s_a1" % part], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout


def id_gap_only(entry, part, out):
    """A retired id leaves a gap, which the part validator (made for a writer's fresh part) calls a problem. True only if every problem
    it names is that gap, and the same rows with ids counted on are GREEN."""
    own = js(OWNER)["parts"].get(part)
    if not own:
        return False
    ids = [json.loads(x)["decision_id"] for x in rd(entry["path"]).decode("utf-8").split("\n")[:-1]]
    want = ["%s: decision_id is '%s', expected '%s-%03d'" % (i, i, part, k) for k, i in enumerate(ids, 1) if i != "%s-%03d" % (part, k)]
    if json.loads(out)["problems"] != want or not want:
        return False
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / Path(entry["path"]).name
        p.write_bytes(renumbered(rd(entry["path"]), part))
        rc, o = validator(entry, part, p)
    return rc == 0 and json.loads(o)["verdict"] == "GREEN" and not json.loads(o)["problems"]


def build(comp_rel):
    comp_b = rd(comp_rel)
    if comp_rel == COMP and sha(comp_b) != COMP_PIN:
        raise SystemExit("REFUSED: the composition is not at its pin")
    comp = json.loads(comp_b.decode("utf-8"))
    conds, touched, counts, rows, part_of = [], {}, {}, {}, {}
    for p in PARTS:
        v, how, ev, t, n = part_condition(p, comp["parts"][p])
        touched.update(t)
        counts[p] = n
        conds.append({"id": "R-" + p, "verdict": v, "tier": "MEASURED (that the orders are in the rows); REPORTED (the ruling)",
                      "asks": "the part ruling of %s stands and every change it ordered is in the reviewed rows" % p, "how": how,
                      "evidence": ev})
        for i, r in by_id(rd(comp["parts"][p]["path"])).items():
            rows[i], part_of[i] = r, p
    # the class ruling
    bad, inv = [], js("Rom/rom_device_inventory.json")
    if not installed(TB):
        bad.append("%s has no install row at its digest" % TB)
    bad += [x for x in (amends(N3, TB, BB), amends(NG2, TB, BB)) if x]
    for p in PARTS:
        rc, out = validator(comp["parts"][p], p)
        if (rc != 0 or '"RED"' in out) and not id_gap_only(comp["parts"][p], p, out):
            bad.append("the part validator is not GREEN on %s (rc %d)" % (p, rc))
    ng2, n3 = js(NG2), js(N3)
    for s in ng2["row_rule"]["steps"]:
        hit = [i for i, r in rows.items() if s["old"] in r["device_notes"]]
        if hit:
            bad.append("NG2: the withdrawn sentence %r still stands in %s" % (s["old"][:40], hit))
    tool = rd("Rom/tools/ngram7.py").decode("utf-8")
    gone = [x for x in ng2["tool_rule"]["what_is_masked"] if x not in tool]
    if gone:
        bad.append("NG2: ngram7.py does not hold the ordered masks %s" % gone)
    greek = re.compile("[\\u0370-\\u03ff\\u1f00-\\u1fff]")
    for i, r in rows.items():
        text = json.dumps({k: v for k, v in r.items()}, ensure_ascii=False)
        if greek.search(text) and text.count(inv["attribution"]["greek"]) != 1:
            bad.append("A-1: %s does not hold the attribution exactly once" % i)
    conds.append({"id": "R-TB", "verdict": "NOT MET" if bad else "MET",
                  "tier": "MEASURED (the machine arms); REPORTED (the ruling)",
                  "asks": "the class ruling (C1, T, R, A, S6, N) with its N-3 and NG2 amendments stands and holds in all %d rows" % len(rows),
                  "how": "; ".join(bad) if bad else
                  "MEASURED by script: the ruling has an install row at its digest; both amendments name that digest and are named at their own digests by the whole-book ruling (they have no install row of their own); the installed part validator, "
                  "which carries the arms the ruling ordered, is GREEN on all nine files (in W6, where a join retired an id, its only problem is that gap in the ids, and it is GREEN on a copy with the ids counted on); the four NG2 sentences stand in no row; the five "
                  "ordered masks stand in ngram7.py; every row with Greek holds the attribution once. The tags' near and far senses (N-3) "
                  "are the suite's role_tokens member. The wording of 'near side' and 'far side' in accepted prose was sent to the end "
                  "review by NG2 and is not part of this condition.",
                  "evidence": [ref(TB), ref(N3), ref(NG2), ref("Rom/writer_lanes/_validate_writer_part_rom.py"), ref("Rom/tools/ngram7.py")]})
    # the whole-book ruling
    bb, am = js(BB), js(BQ6)
    asked = bb["row_changes_requested"] + am["row_changes_requested"]
    starts = {re.match(r"Rom\.(\d+)\.(\d+)", r["span"]).groups(): i for i, r in rows.items()}
    for a in bb["answers"]:
        q, bad = a["question_id"], []
        if not installed(BB):
            bad.append("the ruling has no install row at its digest")
        if q == "BQ6" and amends(BQ6, BB, "Rom/review/byte_fix/" + FIX["W4"]):
            bad.append(amends(BQ6, BB, "Rom/review/byte_fix/" + FIX["W4"]))
        if a["verdict"] != "RULED":
            bad.append("the question is not ruled: %s" % a["verdict"])
        ch, seams = [c for c in asked if c["question_id"] == q], [s for s in bb["seams_re_ruled"] if s["question_id"] == q]
        for c in ch:
            v = rows[c["row_id"]][c["field"]]
            v = v if isinstance(v, str) else "\n".join(v)
            if v.count(c["new"]) != 1 or (c["old"] not in c["new"] and c["old"] in v):
                bad.append("%s.%s does not hold the ordered text" % (c["row_id"], c["field"]))
            touched.setdefault(c["row_id"], set()).add(q)
        for s in seams:
            edge = tuple(s["seam"].split("/")[1].split(":"))
            if not s["ruling"].startswith("No seam.") or edge in starts:
                bad.append("a row opens at %s, where the ruling finds no seam" % ":".join(edge))
        done = ["the ruling stands at its installed digest"]
        done += ["all %d ordered row changes are in the reviewed rows" % len(ch)] if ch else ["it ordered no row change"]
        done += ["no row opens at the %d places ruled 'No seam'" % len(seams)] if seams else []
        conds.append({"id": "R-" + q, "verdict": "NOT MET" if bad else "MET", "tier": "MEASURED (orders in the rows); REPORTED (the answer)",
                      "asks": a["question"], "answer": a["ruling"], "how": "; ".join(bad) if bad else "MEASURED by script: " + "; ".join(done),
                      "evidence": [ref(BB)] + ([ref(BQ6)] if q == "BQ6" else [])})
    ok = {c["id"]: c["verdict"] == "MET" for c in conds}
    out_rows = []
    joined = {x["row_id"]: x for v in js(OWNER)["parts"].values() for x in v["rows_replaced"]}
    grades = {}
    for k in range(1, 9):
        for g in js(READERS % (k, k))["grades"]:
            grades.setdefault(g.get("decision_id"), []).append(k)
    after = {c["row_id"]: [ot, lane] for ot, lane in AFTER_JOIN for v in js(ot)["parts"].values() for c in v["changes"]}
    for i in rows:
        p = part_of[i]
        lane = "PB2" if p in FIXED_UP else "PB"
        rel = L + "ruling_%s_%s.json" % (lane, p)
        corr = [c for c in js(rel)["corrections_in_order"] if c["row_id"] == i]
        out_rows.append({"row": i, "verdict": "CONFIRM" if ok["R-" + p] else "RETURN", "lane": lane, "ruling": rel,
                         "ruling_verdict": js(rel)["verdict"], "corrections_by_the_ruling": len(corr),
                         "why": "%s accepts part %s (%s), and the part replays to the reviewed bytes" % (lane, p, js(rel)["verdict"])
                                if ok["R-" + p] else "part %s does not replay to the reviewed bytes" % p,
                         "other_orders": sorted(touched.get(i, ()))})
        if i in joined:
            span = joined[i]["before"]["span"] != joined[i]["after"]["span"]
            out_rows[-1].update(verdict="NOT_RULED", why="Lowell decided on 2026-12-22 that %s is one passage. The boss accepted the two earlier rows, not this one." % joined[i]["after"]["span"] if span else
                                "The boss accepted this row before one sentence was changed to fit the join after it; the changed sentence has no ruling.", owner_join=OWNER, second_reader=js(OWNER)["second_reader"],
                                read_since=[dict(ref(READERS % (k, k)), reader="KR%d" % k) for k in grades.get(i, [])])
            if i in after:
                out_rows[-1].update(corrected_since=[ref(x) for x in after[i]])
    met = sum(ok.values())
    unruled = [r["row"] for r in out_rows if r["verdict"] == "NOT_RULED"]
    back = sum(1 for r in out_rows if r["verdict"] == "RETURN")
    verdict = "CONFIRM" if met == len(conds) and not back else "RETURN"
    return {"schema": "rom_boss_audit.v1", "book": "Rom", "record_kind": "transcription of existing rulings",
            "attempt_id": None, "execution_id": None, "written_by": "Rom/review/gen_rom_boss_audit.py",
            "role": "one BOSS record joined by script from the rulings of the BOSS lanes; no lane wrote it and it judges nothing new",
            "tier": "The verdicts on rows and questions are TRANSCRIBED from rulings by claude-fable-5-2 lanes (REPORTED here). MET means a "
                    "script MEASURED that the ruling stands and that its ordered changes are in the reviewed rows. It is not a fresh audit.",
            "verdict": verdict, "verdict_note": "CONFIRM on a row means: the covering ruling accepted it and the bytes replay. NOT_RULED means: the row was changed on Lowell's decision of 2026-12-22 and no boss has ruled on it. This record adds no "
                                                "row judgement of its own.",
            "rows_file": {"composition": ref(comp_rel), "joined_sha256": comp["joined_sha256"], "parts": comp["parts"]},
            "conditions": conds, "rows": out_rows, "measured_per_part": counts,
            "overall": {"conditions": len(conds), "met": met, "not_met": [c["id"] for c in conds if c["verdict"] != "MET"], "rows": len(out_rows),
                        "rows_confirm": len(out_rows) - back - len(unruled), "rows_return": back, "rows_not_ruled": unruled},
            "unresolved_uncertainty": ["fix-up orders on W1-008, W3-001 and W3-004 name the confidence field; the fix-up left its value as it stood "
                                       "and the second rulings accepted the rows (MEASURED)"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-composition", default=COMP)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    a = ap.parse_args()
    doc = build(a.from_composition)
    b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    try:
        have = OUT.read_bytes()
    except FileNotFoundError:
        have = None
    print(json.dumps({"sha256": sha(b), **doc["overall"], "why_not": {c["id"]: c["how"][:300] for c in doc["conditions"] if c["verdict"] != "MET"}},
                     ensure_ascii=False))
    if a.check:
        print("MATCH" if have == b else "MISMATCH")
        return 0 if have == b else 1
    if doc["overall"]["not_met"]:
        raise SystemExit("REFUSED: not written while a condition is NOT MET")
    if have is not None and have != b:
        raise SystemExit("REFUSED: %s exists with other bytes" % OUT.name)
    if have is None:
        OUT.write_bytes(b)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
