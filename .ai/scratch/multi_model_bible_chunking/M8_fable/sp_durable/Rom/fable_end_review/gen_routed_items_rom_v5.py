#!/usr/bin/env python3
"""routed_items.v5.jsonl: version 4 unchanged, plus what the correction batch of 2026-12-22 sends to the campaign-end review.

The four Fable judges after the close (OW-53) proposed 52 changes. The whole-book judge's sorting test (OW-40) let 21 change now
(byte_fix/CORR_BATCH_2026-12-22_fix.json and the two generators); the coordinating session approved the split (a1704b2a8a23) and
these routings on 2026-12-22. Every judge sentence below is EXTRACTED from its landed file by key, never retyped; every old text
of a passage is checked against the final rows. usage (from SP): gen_routed_items_rom_v5.py --write | --check | --dry
WRITE SITE: Rom/fable_end_review/routed_items.v5.jsonl"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
D = Path(__file__).resolve().parent; SP = D.parents[1]; OLD, OUT = D / "routed_items.v4.jsonl", D / "routed_items.v5.jsonl"; sha = lambda b: hashlib.sha256(b).hexdigest()
BATCH, SPLIT = "Rom/review/byte_fix/CORR_BATCH_2026-12-22_batch.v2.jsonl", "Rom/review/byte_fix/CORR_BATCH_2026-12-22_split.v1.jsonl"; L = "Rom/review/rejudge/landed/"
def rd(r): return (SP / r).read_bytes()
def ref(r): return {"path": r, "sha256": sha(rd(r))}
def words(r, *key):
    o = json.loads(rd(r))
    for k in key: o = o[k]
    assert isinstance(o, str) and o.strip(), (r, key); return {"path": r, "key": list(key), "words": o}
APPROVED = "the coordinating session, 2026-12-22 (split a1704b2a8a23 and decisions 1-8)"
def build():
    raw = OLD.read_bytes(); B = {json.loads(l)["bid"]: json.loads(l) for l in rd(BATCH).decode("utf-8").splitlines()}; S = {json.loads(l)["bid"]: json.loads(l) for l in rd(SPLIT).decode("utf-8").splitlines()}
    rows = {r["decision_id"]: r for r in map(json.loads, rd("Rom/rows_v1_final.jsonl").decode("utf-8").splitlines())}
    def once(b):
        v = rows[b["passage"]][b["field"]]; return (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)).count(b["old"])
    routed = [k for k in S if S[k]["decision"] == "routed"]; assert len(routed) == 31; used = set(); out = []
    def one(bid, n, group, extra=None):
        b, s = B[bid], S[bid]; used.add(bid); it = {"id": n, "book": "Rom", "group": group, "from": "the Fable judge %s, after the close (OW-53)" % b["src"].split(":")[1].split()[0], "ruling": None,
              "source": dict(ref(BATCH), bid=bid, source_id=b["id"]), "passage": b.get("passage"), "field": b.get("field"), "old": b["old"], "proposed_new": b["new"], "why_proposed": b["why"],
              "judge_verdict": {"first": b.get("ruling_verdict"), "final": b.get("final_verdict")}, "routed_because": s["reason"], "routed_by": APPROVED, "status": "open",
              "tier": "TRANSCRIBED (the old text and the proposed wording, from the batch); the reasons are the batch's, which the Romans session wrote from the judge's files"}
        if b.get("passage"): it["old_stands_in_final_rows"] = once(b)
        it.update(extra or {}); out.append(it)
    out.append(dict(json.loads(rd("Rom/fable_end_review/shown_only/shown_only_breaks.v1.json")), id="ROM-FE-LATE-19", group="shown-only breaks", source=ref("Rom/fable_end_review/shown_only/shown_only_breaks.v1.json"), routed_by=APPROVED + ", decision 7", status="open"))
    n = 20
    for bid in ("RB-041", "RB-039", "RB-040", "RB-032"): one(bid, "ROM-FE-LATE-%d" % n, "judge corrections that wait (RB-041 first, decision 6)"); n += 1
    tiers = [k for k in routed if B[k]["class"] == "tier"]; used.update(tiers)
    out.append({"id": "ROM-FE-LATE-%d" % n, "book": "Rom", "group": "tier sweep (decision 1)", "ruling": None, "from": "the Fable judges after the close (OW-53)", "what": "One sweep of tier words over the whole record, at the end review. The judges named %d tier words; they are listed here by script from the batch, as the start of the sweep and not the whole of it." % len(tiers),
                "list": [{"bid": k, "passage": B[k]["passage"], "field": B[k]["field"], "old": B[k]["old"], "proposed_new": B[k]["new"], "why_proposed": B[k]["why"], "old_stands_in_final_rows": once(B[k])} for k in tiers], "source": ref(BATCH), "routed_by": APPROVED + ", decision 1", "status": "open", "tier": "TRANSCRIBED (the list); the sweep itself is not yet run"}); n += 1
    one("RB-031", "ROM-FE-LATE-%d" % n, "'family' (decision 2)", {"what": "One class-level question (P2): how may the record use 'family', and for which formulas? W2-005 stays held until it is answered.", "hold": "W2-005 stays held"}); n += 1
    out.append({"id": "ROM-FE-LATE-%d" % n, "book": "Rom", "group": "addressee-change close (decision 3)", "ruling": None, "from": "the part-5 judge and the whole-book judge after the close (OW-53)", "what": "One rule question: when the change of addressee begins in the opening verse of a passage (2:17, 9:19, 11:25), may it count as the close of the passage before? W5-009 is unchanged until the rule is set.",
                "judges_words": [words(L + "J2_W5/differences.json", "differences", 2, "about"), words(L + "J2_W5/differences.json", "differences", 2, "earlier"), words(L + "J2_W5/differences.json", "differences", 2, "why"), words(L + "J2_W5/differences.json", "still_open", 4),
                                 words(L + "BB2/differences.json", "differences", 3, "about"), words(L + "BB2/differences.json", "differences", 3, "why")], "routed_by": APPROVED + ", decision 3", "status": "open", "tier": "EXTRACTED (the judges' words)"}); n += 1
    out.append({"id": "ROM-FE-LATE-%d" % n, "book": "Rom", "group": "shared-seam grades and calibration (decision 4)", "ruling": None, "from": "the whole-book judge after the close (OW-53)", "what": "A METHOD question for the end review, not a change now: the rule for grading a break that two passages share, and one calibration of grades across the book. No grade moves a break.",
                "judges_words": [words(L + "BB2/ruling.json", "like_cases", 7, "how_each_was_ruled"), words(L + "BB2/ruling.json", "like_cases", 7, "ruling"), words(L + "BB2/ruling.json", "like_cases", 7, "why"), words(L + "BB2/ruling.json", "not_carried_out", 5),
                                 words(L + "BB2/differences.json", "differences", 4, "why"), words(L + "BB2/differences.json", "differences", 5, "why")], "routed_by": APPROVED + ", decision 4", "status": "open", "tier": "EXTRACTED (the judge's words)"}); n += 1
    one("RB-046", "ROM-FE-LATE-%d" % n, "holds (decision 5)", {"hold": "W5-003 stays held: a grade, for the one calibration"}); n += 1
    one("RB-048", "ROM-FE-LATE-%d" % n, "holds (decision 5)", {"hold": "W5-005 stays held: a type, for the one type pass"}); n += 1
    for bid in routed:
        if bid not in used: one(bid, "ROM-FE-LATE-%d" % n, "record wording about 'blind' and agreement"); n += 1
    assert used == set(routed), set(routed) - used
    ids = [json.loads(x)["id"] for x in raw.decode("utf-8").splitlines()] + [x["id"] for x in out]; assert len(ids) == len(set(ids)) and raw.endswith(b"\n")
    bad = [x["id"] for x in out if x.get("passage") and x.get("old_stands_in_final_rows") != 1] + [y["bid"] for x in out for y in x.get("list", []) if y["old_stands_in_final_rows"] != 1]
    return raw + ("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n").encode("utf-8"), len(ids), len(out), bad
b, n, new, bad = build()
if sys.argv[1:] == ["--check"]: print("MATCH" if OUT.read_bytes() == b else "DIFFERS")
elif sys.argv[1:] == ["--dry"]: print({"items": n, "new": new, "old_text_not_once_in_final_rows": bad, "sha256": sha(b)})
elif sys.argv[1:] == ["--write"]:
    with open(OUT, "xb") as o: o.write(b)
    print(n, new, sha(b)[:12])
else: raise SystemExit("usage: --write | --check | --dry")
