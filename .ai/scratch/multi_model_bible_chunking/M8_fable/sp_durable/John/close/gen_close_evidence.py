#!/usr/bin/env python3
"""Build the John close-evidence file (R9-CLOSE-EVIDENCE; the items the close spec's DUE_AT_CLOSE names: 1, 14, 16, 18,
19 and 25). Ported from 1Cor/close/gen_close_evidence.py, narrowed to the due items. Every value is read from a file whose
sha256 is recorded beside it; an unsourced value is tier UNAVAILABLE with value null, and a required part that is
UNAVAILABLE leaves its item null, which the close tool's close-evidence gate refuses. No clock, no random number.

Items 1, 14 and 25 come from the two landed blind merged lanes' final checks (duties J1-J3 of
John/review/task_MERGED_john_addendum.md). Items 16, 18 and 19 are read from the OW-12 status file, the learning log,
the metrics regenerated at the close and the current playbook, all written at the close act.

usage: python -B gen_close_evidence.py [--check]
"""
import hashlib
import json
import sys
from pathlib import Path

BK = Path(__file__).resolve().parents[1]          # sp_durable/John
SP = BK.parent
M8 = SP.parent
OUT = BK / "close" / "close_evidence.v1.json"
# The last learning-log entry before John's cycle (1Cor's close checkpoint); John's entries are every one after it.
LAST_BEFORE = "L-0122"
JOHN_OPENED = "2026-11-04"
PLAYBOOK = "ORCHESTRATION_PLAYBOOK.v6.md"
ITEM25_ROWS = ["W1-009", "W2-001", "W2-002", "W2-003", "W2-004", "W2-005", "W3-001", "W3-002", "W3-003"]
ORDER = ["MEASURED", "EXTRACTED", "TRANSCRIBED", "REPORTED", "INFERRED", "ASSUMED", "UNAVAILABLE"]
REQUIRED = {"item_1": ["lf_sample_audit"], "item_14": ["repair_byte_check"], "item_25": ["floor", "merged_review"],
            "item_16": ["status_update"], "item_18": ["learning_log_entries", "metrics_digest", "playbook_version"],
            "item_19": ["quality_for_tokens"]}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rel(p):
    return Path(p).resolve().relative_to(M8).as_posix()


def src(p, locator):
    return {"path": rel(p), "sha256": sha(p), "locator": locator}


def V(value, tier, p, locator):
    if tier == "UNAVAILABLE" and value is not None:
        raise SystemExit("REFUSED: UNAVAILABLE carries value null")
    return {"value": value, "tier": tier, "source": src(p, locator)}


def jl(p):
    return [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]


def jload(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def line_of(p, needle):
    return [i + 1 for i, x in enumerate(Path(p).read_text(encoding="utf-8").splitlines()) if needle in x]


def item(name, parts):
    req = [parts[k] for k in REQUIRED[name]]
    miss = [k for k in REQUIRED[name] if parts[k]["tier"] == "UNAVAILABLE"]
    if miss:
        return {"value": None, "tier": "UNAVAILABLE", "source": req[0]["source"], "missing": miss, "parts": parts}
    return {"value": parts, "tier": max((p["tier"] for p in req), key=ORDER.index), "source": req[0]["source"]}


def merged(rows_sha, sample_p, fix6, fix7, addendum):
    """Items 1, 14 and 25 from the landed _a1 merged pair, each bound to the corpus it was measured on."""
    land = BK / "merged_close" / "landing_manifest.v1.json"
    why = None if land.is_file() else "the merged pair has not landed (no %s)" % rel(land)
    fcs = {}
    if not why:
        for L, ent in sorted(jload(land)["lanes"].items()):
            f = ent["files"]["final_check.json"]
            p = land.parent / f["durable"]
            if not ent["attempt_id"].endswith("_a1") or sha(p) != f["sha256"]:
                why = "lane %s of the landing manifest is not an _a1 attempt or its final check moved" % L
            fcs[L] = p
    if why or len(fcs) != 2:
        u = lambda k: V(None, "UNAVAILABLE", addendum, "%s; %s is filled only from the two landed merged lanes" % (why or "not two lanes", k))  # noqa: E731
        return u("item 1"), u("item 14"), u("item 25")
    got = {L: jload(p) for L, p in fcs.items()}
    out = []
    tests = (
        ("item_1_lf_sample", lambda r: r.get("corpus_sha256") == rows_sha and r.get("sample_sha256") == sha(sample_p)
         and isinstance(r.get("defects"), int) and len(r.get("rows") or []) == r.get("sample_size")
         == jload(sample_p)["sample_size"]),
        ("item_14_repair_bytes", lambda r: r.get("verdict") == "match" and r.get("final_sha256") == rows_sha
         and r.get("fixup6_sha256") == sha(fix6) and r.get("fixup7_sha256") == sha(fix7)
         and not r.get("unstated_changes") and not r.get("missing_changes")
         and not (r.get("final_vs_fixup7") or {}).get("outside_change_rule")),
        ("item_25_repaired_rows", lambda r: sorted(x.get("row_id") for x in r.get("rows") or []) == sorted(ITEM25_ROWS)))
    for key, test in tests:
        bad = [L for L in got if not test(got[L].get(key) or {}) or got[L].get("corpus_sha256") != rows_sha]
        src_p = fcs[sorted(fcs)[0]]
        if bad:
            out.append(V(None, "UNAVAILABLE", src_p, "%s of lane(s) %s is absent, not bound to corpus %s, or records the "
                         "item not met; the item stays blocked" % (key, bad, rows_sha[:12])))
        else:
            out.append({"value": {L: got[L][key] for L in sorted(got)}, "tier": "REPORTED",
                        "source": src(src_p, "%s in both landed merged final checks (%s)" % (key, ", ".join(
                            "%s %s" % (L, sha(fcs[L])[:12]) for L in sorted(fcs))))})
    return tuple(out)


def build():
    rows = BK / "rows_v1_final.jsonl"
    sample_p = BK / "close" / "lf_support_sample.v1.json"
    fix6 = BK / "fixup" / "draft_rows_fixup6_applied.jsonl"
    fix7 = BK / "fixup" / "draft_rows_fixup7_applied.jsonl"
    addendum = BK / "review" / "task_MERGED_john_addendum.md"
    ev = BK / "close" / "evidence"
    met_now = M8 / "orchestration_metrics.v1.json"
    ow12 = ev / "ow12_status_at_close.v1.json"
    ow12_tool = SP / "campaign" / "_book_close_status_ow12.py"
    llog = M8 / "orchestration_learning_log.v1.jsonl"
    pb = M8 / PLAYBOOK
    ledger = M8 / "ERROR_PATTERN_LEDGER.v1.md"
    gate = M8 / "CAMPAIGN_CLOSE_GATE.v1.md"
    ter = SP / "campaign" / "TOKEN_ECONOMY_RULES.v1.md"
    if jload(sample_p)["corpus"]["sha256"] != sha(rows):
        raise SystemExit("REFUSED: the LF-support sample is not bound to the corpus")
    r_1, r_14, r_25 = merged(sha(rows), sample_p, fix6, fix7, addendum)
    cells_now = [x for x in jload(met_now)["by_book_lane_model"] if x["book"] == "John"]
    now = {k: sum(x[k] for x in cells_now) for k in ("executions", "tokens_total", "tokens_counted_executions")}
    # item 16: the OW-12 update written by the installed tool with --count-closed John --next-book Rom
    st = jload(ow12)
    if (st["books"].get("counted_closed_before_the_close_act"), st["books"]["live_book"]) != ("John", "Rom"):
        raise SystemExit("REFUSED: the OW-12 status file is not the one for the John close with Romans next")
    if st["measured_per_book"]["John"]["tokens"] != now["tokens_total"]:
        raise SystemExit("REFUSED: the OW-12 John tokens differ from the metrics regenerated at the close")
    # item 18: John's entries are every one after LAST_BEFORE, all dated on or after the day John opened
    lrows = jl(llog)
    lids = [r["id"] for r in lrows]
    jo = lrows[lids.index(LAST_BEFORE) + 1:]
    n0 = int(LAST_BEFORE[2:]) + 1
    if not jo or [r["id"] for r in jo] != ["L-%04d" % n for n in range(n0, n0 + len(jo))] or \
            min(r["date"] for r in jo) < JOHN_OPENED:
        raise SystemExit("REFUSED: the learning-log entries after %s are not a contiguous John run" % LAST_BEFORE)
    if b"\r" in pb.read_bytes() or not pb.read_text(encoding="utf-8").startswith("# M8 orchestration playbook v6"):
        raise SystemExit("REFUSED: the playbook v6 file is not the expected one")
    o25, o37, te9 = line_of(ledger, "OWNER DIRECTIVE OW-25 (2026-09-22)"), line_of(gate, "- OW-37 point 3: for those six books"), \
        line_of(ter, "weakens a gate, skips a lane, changes a model or bypasses a receipt")
    o40 = line_of(ledger, "OWNER DIRECTIVE OW-40 (2026-12-06)")
    if [len(o25), len(o37), len(te9), len(o40)] != [1, 1, 1, 1]:
        raise SystemExit("REFUSED: an item 19 source line is not unique or absent: %s" % [o25, o37, te9, o40[:1]])

    vals = {
        "item_1": {
            "lf_sample_audit": r_1,
            "sample": V({k: jload(sample_p)[k] for k in ("frame_size", "sample_size", "sample")}, "MEASURED", sample_p,
                        "frame_size, sample_size, sample (every 5th of the id-sorted LF-support frame)")},
        "item_14": {
            "repair_byte_check": r_14,
            "bytes": V({"fixup6_sha256": sha(fix6), "fixup7_sha256": sha(fix7), "final_sha256": sha(rows)}, "MEASURED",
                       fix7, "the three files the J2 duty compares, hashed at generation")},
        "item_25": {
            "floor": V("two blind merged lanes read every repaired row and its seam neighbours on the final bytes; "
                       "FIXUP-7's confirming lane (BOSS_E2) read them first and is a third reader, not one of the two",
                       "TRANSCRIBED", addendum, "J3"),
            "rows": V(ITEM25_ROWS, "TRANSCRIBED", addendum, "J3 ITEM25_ROWS as filled by merged_params task_fill_extra"),
            "merged_review": r_25},
        "item_16": {
            "status_update": V({"books": {k: st["books"][k] for k in ("closed", "total",
                                "left_including_the_live_book", "live_book", "counted_closed_before_the_close_act")},
                                "book_spend": st["measured_per_book"]["John"],
                                "measured_rate": {k: st["measured_rate"][k] for k in ("books_used", "tokens", "verses",
                                                  "tokens_per_verse_pooled", "tokens_per_verse_lowest_book",
                                                  "tokens_per_verse_highest_book", "label")}},
                               "EXTRACTED", ow12, "books, measured_per_book.John, measured_rate"),
            "remaining_estimate": V({k: st["remaining"][k] for k in ("books_left_after_the_live_book", "verses_left",
                                     "tokens_low", "tokens_mid", "tokens_high", "label")}, "INFERRED", ow12,
                                    "remaining (the tool labels every forward number ESTIMATE)"),
            "max20x_plan": V({k: st["max20x_plan"][k] for k in ("rule", "what_can_be_said", "what_cannot_be_said")},
                              "EXTRACTED", ow12, "max20x_plan"),
            "tool": V(rel(ow12_tool), "MEASURED", ow12_tool, "the installed OW-12 tool, run with --count-closed John "
                       "--next-book Rom"),
            "active_hours": V(None, "UNAVAILABLE", ow12, "no active-hours record exists for John; recording starts after "
                              "this close (disclosure, not a required part)")},
        "item_18": {
            "learning_log_entries": V([r["id"] for r in jo], "MEASURED", llog, "every entry after %s; dated %s to %s"
                                       % (LAST_BEFORE, min(r["date"] for r in jo), max(r["date"] for r in jo))),
            "entry_stages": V(sorted({r["stage"] for r in jo}), "MEASURED", llog, "stage of each listed entry"),
            "metrics_digest": V(sha(met_now), "MEASURED", met_now, "sha256 after _orchestration_metrics.py --write at "
                                 "the close"),
            "metrics_john": V(dict(now, label="SUBTOTAL at the close: %s measured tokens across %d of %d folded John "
                                   "executions; the full spend is unknown" % (format(now["tokens_total"], ","),
                                   now["tokens_counted_executions"], now["executions"])), "MEASURED", met_now,
                              "by_book_lane_model, the John cells summed"),
            "playbook_version": V({"version": "v6", "path": rel(pb), "sha256": sha(pb)}, "MEASURED", pb,
                                   "line 1; written at this close because the John evidence changed recommendations")},
        "item_19": {
            "quality_for_tokens": V("None narrowed a gate for tokens: no gate, lane floor or review was cut to save "
                                     "tokens in John. Owner decisions that changed who, when or how many, disclosed "
                                     "below: OW-25 (every Fable role on claude-opus-5-5), OW-28/OW-37 (the Fable end "
                                     "review deferred, not dropped) and OW-40 (at most two fix-up rounds; later byte "
                                     "errors fixed by the orchestrator with one blind confirming lane, later tier and "
                                     "wording findings routed to the end review).", "REPORTED", ter,
                                     "line %d (the rules' no-weakening clause); the statement is the orchestrator's"
                                     % te9[0]),
            "ow25_model_fallback": V("Fable unavailable; every Fable role runs on claude-opus-5-5, recorded as "
                                      "grader_fallback; owner's authority", "TRANSCRIBED", ledger,
                                      "line %d, OWNER DIRECTIVE OW-25" % o25[0]),
            "fable_end_review_deferred": V("the Fable end review stays DEFERRED (OW-28) and the transcript audit "
                                            "stays OWED; owner's authority", "TRANSCRIBED", gate,
                                            "line %d, OW-37 point 3" % o37[0]),
            "ow40_fixup_cap": V("at most two fix-up rounds per book; FIXUP-4 to FIXUP-7 were orchestrator byte fixes "
                                "each confirmed by one blind lane", "TRANSCRIBED", ledger, "line %d, OW-40" % o40[0]),
            "speed_first_order": V("no rule weakens a gate, skips a lane, changes a model or bypasses a receipt",
                                    "TRANSCRIBED", ter, "line %d" % te9[0])},
    }
    return {"schema": "m8_close_evidence.v1", "book": "John", "corpus_sha256": sha(rows),
            "due_at_close_act": ["item_1", "item_14", "item_16", "item_18", "item_19", "item_25"],
            "due_at_close_act_basis": src(addendum, "J4: items 1, 14 and 25 are filled from the two merged lanes' J1-J3 "
                                          "keys; 16, 18 and 19 at the close act (R9-CLOSE-EVIDENCE)"),
            "values": {k: item(k, parts) for k, parts in vals.items()}}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    doc = build()
    text = (json.dumps(doc, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    if "--check" in sys.argv:
        print("MATCH" if OUT.is_file() and OUT.read_bytes() == text else "DIFFERS")
        raise SystemExit(0)
    OUT.write_bytes(text)
    v = doc["values"]
    parts = lambda k: v[k]["parts"] if v[k]["value"] is None else v[k]["value"]  # noqa: E731
    print(json.dumps({"close_evidence": sha(OUT), "items": {k: [v[k]["tier"], v[k].get("missing", [])] for k in v},
                      "unavailable_parts": sorted("%s.%s" % (k, s) for k in v for s in parts(k)
                                                  if parts(k)[s]["tier"] == "UNAVAILABLE")}, indent=1))
