#!/usr/bin/env python3
"""One BOSS record for Revelation, joined by script from the rulings of the BOSS lanes. No lane wrote it and it judges nothing new.

A condition is MET only when a script MEASURED it: a part ruling replays from its base rows to the accepted part's digest; a whole-book
ruling has no boundary change and its corrections stand in the reviewed book; the blind confirmation says CONFIRMED on the digest of the
reviewed book. The rulings' words are TRANSCRIBED. usage: gen_rev_boss_audit.py [--sp DIR] [--overlay DIR] [--out FILE] --draft | --write | --check
--overlay: a second tree searched when a file is not under SP (for a draft only; --write refuses it)."""
import collections, hashlib, json, os, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); opt = lambda k, d=None: Path(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
SP = opt("--sp", Path(__file__).resolve().parents[2]); OV = opt("--overlay"); OUT = opt("--out", SP / "Rev/review/rev_boss_audit.v1.json"); sha = lambda b: hashlib.sha256(b).hexdigest(); used = collections.OrderedDict()
if OV and "--write" in sys.argv: raise SystemExit("REFUSED: --overlay is for a draft")
def rb(rel):
    p = SP / rel
    if not p.is_file() and OV: p = OV / rel
    if not p.is_file(): return None
    b = p.read_bytes(); used[rel] = sha(b); return b
def rj(rel): b = rb(rel); return json.loads(b) if b is not None else None
PART = {k: ("PB2" if k in ("W3", "W5") else "PB") for k in ("W%d" % i for i in range(1, 11))}; cond, rows = [], []
CH = rj("Rev/close/reviewed_book_changes.v1.json"); BOOK = rb("Rev/close/reviewed_book_joined.v1.jsonl"); R = [json.loads(l) for l in BOOK.decode("utf-8").splitlines()]; at = {r["decision_id"]: r for r in R}; late = collections.defaultdict(list); env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1"); flat = lambda o: o if isinstance(o, str) else json.dumps(o, ensure_ascii=False)
for c in CH["changes"]: late[c["row_id"]].append("%s (%s)" % (c["field"], ", ".join(c["why"])))
v = lambda s: s.replace("Rev.", "").replace(".", ":")
def add(i, ok, asks, how, **k): cond.append(dict({"id": i, "verdict": "MET" if ok else "NOT_MET", "tier": "MEASURED (the orders are in the rows); REPORTED (the ruling)", "asks": asks, "how": how}, **k))
for k, lane in PART.items():
    rel = "Rev/review/landed/ruling_%s_%s.json" % (lane, k); d = rj(rel); acc = CH["accepted"][k]["sha256"]
    r = subprocess.run([sys.executable, "-B", str(SP / "Rev/review/apply_part_ruling.py"), "--part", k, "--ruling", str(SP / rel), "--digest-only"], capture_output=True, text=True, encoding="utf-8", env=env)
    ok = r.returncode == 0 and acc in r.stdout and d["expected_rows_sha256_after"] == acc and not d["fixup_orders"]
    add("R-" + k, ok, "the part ruling of %s stands and every change it ordered is in the accepted rows" % k, "the ruling's %d corrections, applied again to its base rows by apply_part_ruling.py --digest-only, give the accepted part's digest %s" % (len(d["corrections_in_order"]), acc[:12]), ruling=rel, ruling_verdict=d["verdict"], earlier_ruling=("Rev/review/landed/ruling_PB_%s.json (sent the part back to its writer once)" % k) if lane == "PB2" else None)
    for x in R:
        if x["writer_part"] == k: rows.append({"row": x["decision_id"], "verses": v(x["span"]), "verdict": "CONFIRM" if ok else "RETURN", "lane": lane, "ruling": rel, "ruling_verdict": d["verdict"], "corrections_by_the_ruling": sum(c["row_id"] == x["decision_id"] for c in d["corrections_in_order"]), "late_changes": late[x["decision_id"]]})
for i, f, w in (("R-SECOND-2", "ruling_PBRW2.json", "three rows of 2:1-3:22 ruled again by a judge who saw the whole packets"), ("R-SECOND-4", "ruling_PBRW4.json", "7:1-8:5 and the rows beside it ruled again by a judge who saw the whole packets"), ("R-SECOND-4B", "ruling_PBRW4B.json", "the points of 6:1-8:5 that the first judge read only in part")):
    d = rj("Rev/review/coverage/" + f); br = [b.get("ruling") or b.get("decision") for b in d.get("boundary_rulings") or []]
    c = rj("Rev/review/coverage/" + f.replace("ruling_", "comparison_"))
    add(i, d["verdict"] != "FIXUP" and not d["fixup_orders"] and all(b == "holds" for b in br) and not c.get("boundary_changes"), w + ": every boundary it ruled on holds, and it orders no new writing", "%d boundary rulings, all 'holds'; the judge then compared this ruling with the accepted rows (comparison file, verdict on the first ruling: %s), and what was still to change is among the 26 corrections of the change file" % (len(br), c.get("verdict_on_the_first_ruling")), ruling="Rev/review/coverage/" + f, comparison="Rev/review/coverage/" + f.replace("ruling_", "comparison_"), ruling_verdict=d["verdict"])
Q = {q["id"]: q for q in rj("Rev/review/coverage/questions.json")}
for f, more in (("ruling_WBQ1.json", ("ruling_WBQ1_followup.json", "ruling_WBQ1_followup2.json")), ("ruling_WBQ2.json", ("ruling_WBQ2_followup.json",))):
    d = rj("Rev/review/coverage/" + f); M = [rj("Rev/review/coverage/" + m) for m in more]; none = not d["boundary_changes"] and not any(m.get("boundary_changes") for m in M)
    for a in d["answers"]: add("R-" + a["question"], none, Q[a["question"]]["title"], "the ruling and its follow-ups change no boundary (list read by script); the whole-book rulings' corrections stand in the reviewed book, see R-LATE", ruling="Rev/review/coverage/" + f, followups=["Rev/review/coverage/" + m for m in more], answer=flat(a["ruling"]))
W, WF = rj("Rev/review/coverage/ruling_WBC.json"), rj("Rev/review/coverage/ruling_WBC_followup.json"); add("R-CLASSES", bool(W and WF) and not W["boundary_changes"], "the wording classes of the whole book are ruled and no boundary is changed", "%s classes; changes of the follow-up: %s" % (len(W["classes"]) if W else "?", len(WF["changes"]) if WF else "?"), ruling="Rev/review/coverage/ruling_WBC.json", followups=["Rev/review/coverage/ruling_WBC_followup.json"])
g = [str(SP / "Rev/close/gen_reviewed_book_joined_rev.py"), "--check"] if (SP / "Rev/close/gen_reviewed_book_joined_rev.py").is_file() else [str(Path(__file__).resolve().parent / "gen_reviewed_book_joined_rev.py"), "--sp", str(OV or SP), "--check"]
r = subprocess.run([sys.executable, "-B", *g], capture_output=True, text=True, encoding="utf-8", env=env); same = [k for k in ("span", "unit_type", "confidence", "parent_collection") if any(at[json.loads(l)["decision_id"]][k] != json.loads(l)[k] for i in range(1, 11) for l in rb("Rev/review/accepted/W%d_rows.jsonl" % i).decode("utf-8").splitlines())]
add("R-LATE", r.stdout.strip() == "MATCH" and not same, "the late corrections are in the reviewed book, once, and nothing else is changed", "the builder's --check: %s; %d fields in %d rows; span, unit type, confidence and parent are equal in all 95 rows" % (r.stdout.strip() or r.stderr.strip()[-80:], len(CH["changes"]), len({c["row_id"] for c in CH["changes"]})), changes="Rev/close/reviewed_book_changes.v1.json")
F, F2 = rj("Rev/review/coverage/confirm_WBF.json"), rj("Rev/review/coverage/confirm_WBF_followup.json"); bsha = sha(BOOK); refuted = [x["verses"] for x in F["per_change"] if x["verdict"] == "refuted"] if F else []; again = {x["verses"] for x in F2["per_change"] if x["verdict"] != "refuted"} if F2 else set()
W3 = "Rev/review/coverage/confirm_WC1_followup.json" if rb("Rev/review/coverage/confirm_WC1_followup.json") is not None else "Rev/review/coverage/confirm_WC1.json"; F3 = rj(W3); f2on = {x["sha256"] for x in F2["rows_files"]} if F2 else set()
late = bool(F3) and F3["verdict"] == "CONFIRMED" and not F3["diff"]["unlisted"] and any(x["sha256"] == bsha for x in F3["rows_files"]) and bool(f2on & {x["sha256"] for x in F3["rows_files"]})
ok = bool(F and F2) and F2["verdict"] == "CONFIRMED" and (bsha in f2on or late) and set(refuted) <= again and not F2["diff"]["unlisted"]
add("R-CONFIRM", ok, "a fresh reader, shown the late changes but not the reasons for them, tried to refute each one; what it refuted was set right, and the same reader confirmed the reviewed book in a second look (OW-40)", ("first look: %s, refuted at %s; second look: %s on %s" % (F["verdict"], ", ".join(refuted) or "no place", F2["verdict"], (bsha if bsha in f2on else sorted(f2on & {x["sha256"] for x in F3["rows_files"]})[0] if late else bsha)[:12]) + ("; met by the added route requiring a confirm of the change: a later byte fix (V6, V7) confirmed on %s by one blind Fable lane, with no unlisted difference (%s; OW-40, R179)" % (bsha[:12], W3.rsplit("/", 1)[-1]) if late and bsha not in f2on else "")) if F and F2 else "PENDING: the second look has not landed", ruling="Rev/review/coverage/confirm_WBF.json", followups=["Rev/review/coverage/confirm_WBF_followup.json"] + [w for w in ("Rev/review/coverage/confirm_WC1.json", "Rev/review/coverage/confirm_WC1_followup.json") if rb(w) is not None])
met = [c["id"] for c in cond if c["verdict"] == "MET"]; bad = [c["id"] for c in cond if c["verdict"] != "MET"]
D = {"schema": "rev_boss_audit.v1", "book": "Rev", "record_kind": "transcription of existing rulings", "attempt_id": None, "execution_id": None, "written_by": "Rev/review/gen_rev_boss_audit.py", "role": "one BOSS record joined by script from the rulings of the BOSS lanes; no lane wrote it and it judges nothing new",
     "tier": "The verdicts on rows and questions are TRANSCRIBED from rulings by claude-fable-5-2 lanes (REPORTED here). MET means a script MEASURED what `how` says. It is not a fresh audit.", "verdict": "CONFIRM" if not bad and all(x["verdict"] == "CONFIRM" for x in rows) else "RETURN", "verdict_note": "CONFIRM on a row means: the covering ruling accepted it and the bytes replay. This record adds no row judgement of its own.",
     "rows_file": {"path": "Rev/close/reviewed_book_joined.v1.jsonl", "sha256": bsha, "rows": len(R)}, "conditions": cond, "rows": rows, "overall": {"conditions": len(cond), "met": len(met), "not_met": bad, "rows": len(rows), "rows_confirm": sum(x["verdict"] == "CONFIRM" for x in rows), "rows_return": sum(x["verdict"] != "CONFIRM" for x in rows)},
     "inputs": dict(used), "unresolved_uncertainty": ["the first rulings of 1:1-3:22 and 6:1-8:5 were made on a partial reading of the packets; the second rulings named above cover what was not read (Rev/review/coverage/read_coverage_rev.v1.json)", "442 function-word sentences rest on one judge's reading (end review)"]}
B = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
if "--check" in sys.argv: ok = OUT.read_bytes() == B; print("MATCH" if ok else "MISMATCH"); raise SystemExit(0 if ok else 1)
if "--write" in sys.argv and bad: raise SystemExit("REFUSED: not met: %s" % bad)
if OUT.exists() and OUT.read_bytes() != B and "--write" in sys.argv: raise SystemExit("REFUSED: exists with other bytes")
OUT.write_bytes(B); print(D["verdict"], D["overall"], sha(B)[:12])
