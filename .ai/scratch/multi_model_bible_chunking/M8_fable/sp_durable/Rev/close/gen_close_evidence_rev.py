#!/usr/bin/env python3
"""Close evidence of Revelation: one value for each gate item due at the close act (DUE_AT_CLOSE items 1, 14, 16, 18, 19, 25).

Ported 2026-12-22 by CK1 (rev_close_kit_build_ck1_a1#e1) from Rom/close/gen_close_evidence_rom.py, by reading. Corrected 2026-12-23 by the
coordinating session (claude-opus-5-6) after the third boss ruling (rev_merged_close_boss_mb3_a1):
  - the merged lanes are the accepted pair of attempt a5 (landing_manifest.a5.json), not the first pair;
  - item 1 carries the support digits with their object named, read from the sample and from both lanes' own final checks;
  - items 14 and 25 say what each merged lane recorded that it read. The first version said both lanes read the repaired rows; the lanes'
    own records say otherwise, and the ruling routes the seven rows neither read whole to the end review;
  - item 14 waits for the capture-index check, the transcript census and the cure-verification verdict, which its gate names;
  - item 25 names both models of lane B.
Every file named is Revelation's own. Items 1, 14 and 25 are joined from files. Items 16, 18 and 19, and the three check results of item 14,
are the orchestrator's: it writes them in Rev/close/close_evidence_inputs.v1.json as
{"14": {"what": text, "files": [paths under the M8 root], "tier": text}, "16": {...}, "18": {...}, "19": {...}}; this tool measures the
digests. Anything absent is PENDING with the act that fills it, and --write and --check refuse while anything is PENDING.
usage: python -B gen_close_evidence_rev.py --draft | --write | --check          WRITE SITE: Rev/close/close_evidence.v1.json
"""
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
BK = Path(__file__).resolve().parents[1]
SP = BK.parent
M8 = SP.parent
OUT = BK / "close" / "close_evidence.v1.json"
DUE = [1, 14, 16, 18, 19, 25]
MANIFEST = "Rev/merged_close/landing_manifest.a5.json"
BOSS = "Rev/merged_close/boss_mb3_e1/ruling.json"
SAMPLE = "Rev/close/support_sample.v1.json"
SEVEN = "Rev/fable_end_review/routed_items.addendum_2.jsonl"
REPAIRS = ["Rev/review/landed/fixup_W3_changes.json", "Rev/review/landed/fixup_W5_changes.json", "Rev/close/reviewed_book_changes.v1.json"]
CONFIRMS = ["Rev/review/coverage/confirm_WBF.json", "Rev/review/coverage/confirm_WBF_followup.json"]
OWN = (("14", "the capture-index --check verdict, the transcript census figures and the cure-verification verdict (or why it is unavailable)"),
       ("16", "the book-close status update"), ("18", "the playbook, learning-log and metrics entries"), ("19", "quality over budget"))


def ref(rel, root=SP):
    return {"path": rel, "sha256": hashlib.sha256((root / rel).read_bytes()).hexdigest()}


def load(rel):
    return json.loads((SP / rel).read_text(encoding="utf-8"))


def need(cond, why):
    if not cond:
        raise SystemExit("REFUSED: " + why)


def lane_files():
    """{lane: {file name: {path, sha256}}} of the accepted pair; each digest must be the one the landing recorded."""
    out = {}
    for k, v in sorted(load(MANIFEST)["lanes"].items()):
        out[k] = {}
        for name in ("final_check.json", "named_questions.json", "lane_meta.json"):
            f = v["files"][name]
            r = ref("Rev/merged_close/" + f["durable"])
            need(r["sha256"] == f["sha256"], "%s of lane %s is not the landed file" % (name, k))
            out[k][name] = r
    need(sorted(out) == ["A", "B"], "the landing manifest does not name lanes A and B")
    return out


def build():
    corpus = ref("Rev/rows_v1_final.jsonl")["sha256"]
    lanes = lane_files()
    a, b = (load(lanes[k]["final_check.json"]["path"]) for k in "AB")
    b_meta = load(lanes["B"]["lane_meta.json"]["path"])
    checks = [lanes[k]["final_check.json"] for k in "AB"]
    named = [lanes[k]["named_questions.json"] for k in "AB"]
    boss, boss_ref = load(BOSS), ref(BOSS)
    need(boss["ruling"] == "ACCEPT" or str(boss["ruling"]).startswith("ACCEPT"), "the boss did not accept the pair")

    # item 1: the digits, each read from the record that holds it
    sdoc, sample = load(SAMPLE), ref(SAMPLE)
    ja, jb = a["j1_support_sample"], b["audit_coverage"]["J1"]
    need(sdoc["corpus"]["sha256"] == ja["corpus_sha256"] == jb["corpus_sha256"] == corpus, "the support sample is not of this corpus")
    need(sdoc["sample"] == ja["rows"] == jb["sample"] == [r["row"] for r in jb["rows"]], "the lanes did not audit the sample as drawn")
    need(len(sdoc["sample"]) == sdoc["sample_size"] and len(sdoc["frame"]) == sdoc["frame_size"] == jb["frame_size"], "the sample's counts differ")
    n = sdoc["sample_size"]
    need(ja["finding"].startswith("%d of %d supported" % (n, n)), "lane A's finding does not open with %d of %d supported" % (n, n))
    need(all("supports both edges" in r["finding"] for r in jb["rows"]), "a row of lane B's audit is not found supported")
    total = sdoc["corpus"]["rows"]
    item1 = ("defective %d of %d sampled rows, by each of the two blind merged lanes. Object: the evidence stated for both edges of a final row. "
             "Frame: %d of the %d final rows, those %s. Rule: %s. Sample of %d: %s. Lane A audited it on %s; lane B's audit was graded at "
             "attempt a4 on claude-opus-5-5 and is copied unchanged at a5. Not covered: %d rows of the frame were not sampled, and %d of the %d "
             "rows lie outside the frame" % (0, n, sdoc["frame_size"], total, sdoc["frame_object"].replace("final rows ", "", 1), sdoc["rule"], n,
                                               ", ".join(sdoc["sample"]), a["model"], sdoc["frame_size"] - n, total - sdoc["frame_size"], total))
    vals = {"1": {"what": item1, "files": [sample] + checks + [boss_ref],
                  "tier": "MEASURED (frame, rule, sample and digests); REPORTED (each lane's finding on the 10 rows)"}}

    # item 14: what bound the repairs, and what each lane recorded that it read
    j2a, j2b = a["j2_repaired_rows"], b["audit_coverage"]["J2"]
    listed = j2a["rows_listed"]
    need(listed == j2b["rows"] == len(j2b["per_row"]) == len(j2a["read_whole_by_me"]) + len(j2a["not_read_whole"]), "the lanes count the repaired rows differently")
    seven = [x for x in boss["end_review_items"] if len(x.get("decision_ids") or []) == 7]
    need(len(seven) == 1 and set(seven[0]["decision_ids"]) <= set(j2a["not_read_whole"]), "the seven rows of the ruling are not in lane A's unread list")
    seven = seven[0]["decision_ids"]
    reading = ("Both merged lanes checked all %d repaired rows by script and report no failure; lane A read %d of them whole and records %d it "
               "did not; lane B read four of them whole at a4 (W4-011, W5-001, W5-002, W5-003) and records the rest as read whole by "
               "the earlier lane of attempt a3 or covered by script only. By the boss's ruling seven late-changed rows were read whole by neither lane: %s. They go to the end review "
               "(REV-FE-BOSS-19)" % (listed, len(j2a["read_whole_by_me"]), len(j2a["not_read_whole"]), ", ".join(seven)))
    vals["14"] = {"what": ("each repair is bound to the bytes before and after it: the fix-up rounds of W3 and W5 record their rows' digests "
                           "and the ruling they carried out; the late changes the whole-book rulings ordered are joined once with each old "
                           "value's digest; the one blind confirmation (WBF), which is not their author, refuted one change on its first "
                           "round and confirmed the corrected set on its follow-up. " + reading + "."),
                  "files": [ref(x) for x in REPAIRS + CONFIRMS] + checks + [boss_ref, ref(SEVEN)],
                  "tier": "MEASURED (digests); REPORTED (the lanes' and the boss's findings)"}

    # item 25: the lenses, with both models of lane B
    moved = sdoc["rows_outside_span_changed_after_the_lenses"]
    need(set(moved) <= set(j2a["read_whole_by_me"]), "lane A did not read whole every row whose span changed after the lenses")
    need(a["model"] == "claude-fable-5-2" and b["model"] == b_meta["model"] == "claude-opus-5-6", "a lane's model is not the one this text names")
    need("claude-opus-5-5" in b["grades_by_model"], "lane B's record does not name the model of its a4 grades")
    vals["25"] = {"what": ("two blind first lenses, L1 on claude-opus-5-5 and L1F on claude-fable-5-2, read every part before the part "
                           "rulings. The spans of " + ", ".join(moved) + " changed after them; lane A read those rows whole. The late changes were read by the one blind confirmation (WBF) and checked by both merged lanes: lane A on "
                           "claude-fable-5-2; lane B on claude-opus-5-5 for the full grading at a4 and on claude-opus-5-6 for the narrow "
                           "re-check of item 21 at a5 (OW-42 as amended by OW-44). " + reading + ". All are one provider's model family: "
                           "decorrelated, never cross-provider evidence"),
                  "files": [ref("Rev/review/rev_boss_audit.v1.json")] + checks + named + [lanes["B"]["lane_meta.json"], boss_ref], "tier": "REPORTED"}

    # the orchestrator's own inputs, written at the close
    wait = []
    try:
        own = json.loads((BK / "close" / "close_evidence_inputs.v1.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        own = {}
    for k, needs in OWN:
        x = own.get(k) or {}
        if not (x.get("what") and x.get("files")):
            wait.append({"items": [int(k)], "needs": needs + ", with its files, in Rev/close/close_evidence_inputs.v1.json", "filled_at": "the close act"})
            vals[k] = "PENDING"
            continue
        files = [ref(f, M8) for f in x["files"]]
        if k == "14":
            vals[k]["what"] += " " + x["what"]
            vals[k]["files"] += files
            vals[k]["tier"] += "; for the three check results: " + x.get("tier", "REPORTED")
        else:
            vals[k] = {"what": x["what"], "files": files, "tier": x.get("tier", "REPORTED")}
    return {"schema": "m8_close_evidence.v1", "book": "Rev", "corpus_sha256": corpus, "due_at_close_act": DUE,
            "values": {"item_" + k: v if v == "PENDING" else {"value": v["what"], "tier": v["tier"], "source": v["files"][0],
                                                              "more_sources": v["files"][1:]} for k, v in sorted(vals.items(), key=lambda kv: int(kv[0]))}}, wait


def main():
    if sys.argv[1:] not in (["--draft"], ["--write"], ["--check"]):
        raise SystemExit("usage: --draft | --write | --check")
    doc, wait = build()
    b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    print(json.dumps({"sha256": hashlib.sha256(b).hexdigest(), "pending": wait}))
    if sys.argv[1] == "--draft":
        return 0
    if wait:
        raise SystemExit("REFUSED: %d inputs are PENDING" % len(wait))
    if sys.argv[1] == "--check":
        ok = OUT.read_bytes() == b
        print("MATCH" if ok else "MISMATCH")
        return 0 if ok else 1
    with open(OUT, "xb") as fh:
        fh.write(b)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
