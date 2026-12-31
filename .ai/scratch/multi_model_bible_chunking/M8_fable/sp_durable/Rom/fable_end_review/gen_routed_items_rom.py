#!/usr/bin/env python3
"""Every Romans item that a record sent to the campaign-end Fable review, one line each, with its source file, digest and id.

Sources: the for_fable_end_review lists of the installed rulings, amendments, TF2, TF3 and TF4; the device inventory's own list; the sentences
in the completion receipts that name the end review; one orchestrator ruling written into the part validator; one item from the build
of the close kit. A fix-up part was ruled twice. Where the second ruling routes the same finding again, the two are ONE item, the
second ruling's, and the first is kept inside it as `earlier`. Where the second ruling disposed of the finding, the item stays and
says so. Counts per source are printed and asserted: raw = written + merged. This tool decides nothing.

usage: python -B gen_routed_items_rom.py --write | --check       WRITE SITE: Rom/fable_end_review/routed_items.v1.jsonl
"""
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
BK = Path(__file__).resolve().parents[1]
SP = BK.parent
OUT = BK / "fable_end_review" / "routed_items.v1.jsonl"
L = "Rom/review/landed/"
# source file, the execution it came from, the number of items it routes (measured 2026-12-14; a different count is refused)
EX = {"PBA": "rom_review_pbb_a_a1#e1", "PBB": "rom_review_pbb_b_a1#e1", "TB": "rom_review_tb_book_a1#e1", "BB": "rom_review_bb_book_a1#e1"}
RULINGS = [("PB-W%d" % i, L + "ruling_PB_W%d.json" % i, EX["PBA" if i < 6 else "PBB"], n)
           for i, n in zip(range(1, 10), (8, 4, 3, 2, 8, 6, 3, 6, 1))]
RULINGS += [("PB2-W%d" % i, L + "ruling_PB2_W%d.json" % i, "rom_review_pb2_w%d_a1#e1" % i, n) for i, n in ((1, 6), (3, 5), (9, 2))]
RULINGS += [("TB", L + "ruling_TB_BOOK.json", EX["TB"], 3), ("TB-N3", L + "ruling_TB_BOOK_N3_amendment.json", EX["TB"], 2),
            ("TB-NG2", L + "ruling_TB_BOOK_NG2_amendment.json", EX["TB"], 4), ("BB", L + "ruling_BB_BOOK.json", EX["BB"], 11),
            ("BB-BQ6A", L + "ruling_BB_BOOK_BQ6_amendment.json", EX["BB"], 0),
            ("TF2", "Rom/phase0_landed/TF2/confirm_tf2.json", None, 6), ("TF3", "Rom/phase0_landed/TF3/confirm_tf3.json", None, 8),
            ("TF4", "Rom/phase0_landed/TF4/confirm_tf4.json", None, 3),
            ("DINV", "Rom/rom_device_inventory.json", "rom_p0_device_inventory_a1#e1", 5)]
RECEIPTS = ("Rom/rom_phase0_attempt_receipts.jsonl", "Rom/rom_review_attempt_receipts.jsonl")
NOTE = re.compile(r"(?i)(?:for the (?:fable )?end review: [^;]*(?:;[^;]*)?|[A-Za-z]+ (?:items|concerns) (?:for|to) the (?:fable )?end review[^;]*)")
# the ruling lanes are counted from their rulings; a close lane reports to the close, so its rows never move this list
RULED = re.compile(r"_(?:tb_book|bb_book|pbb_[ab]|pb2_w\d)_a1$|^rom_(?:close|merged)_")
# the whole-book ruling settled these three by fixing the rows (its row changes under BQ6 and BQ7); they stay on the list, marked
SETTLED = {"PB-W1-005": "BQ6", "L2-W2-007": "BQ6", "L2-W7-004": "BQ7"}
BOOK_RULING = L + "ruling_BB_BOOK.json"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rd(rel):
    b = (SP / rel).read_bytes()
    if b"\r" in b:
        raise SystemExit("REFUSED: CR byte in %s (E-73)" % rel)
    return b


def build():
    docs = {tag: json.loads(rd(rel).decode("utf-8")) for tag, rel, _, _ in RULINGS}
    settled_ids = {f for c in docs["BB"]["row_changes_requested"] for f in re.findall(r"(?:PB|L[12])-W\d-\d{3}", json.dumps(c))}
    items, raw, merged = [], collections.OrderedDict(), collections.Counter()
    second = {t[4:]: {x["finding_id"]: x for x in docs[t]["for_fable_end_review"]} for t in docs if t.startswith("PB2-")}
    first_used = set()
    for tag, rel, ex, want in RULINGS:
        lst = [x if isinstance(x, dict) else {"what": x} for x in docs[tag].get("for_fable_end_review") or []]   # TF2 and TF3 list sentences
        if len(lst) != want:
            raise SystemExit("REFUSED: %s routes %d items, not %d" % (rel, len(lst), want))
        raw[tag] = len(lst)
        seen = collections.Counter()
        for n, x in enumerate(lst, 1):
            sid = x.get("finding_id") or x.get("question_id") or x.get("row_id") or "item-%d" % n
            seen[sid] += 1
            if seen[sid] > 1 and "finding_id" in x:
                raise SystemExit("REFUSED: %s routes %s twice" % (rel, sid))
            part = tag[-2:] if tag.startswith("PB") else None
            if tag.startswith("PB-") and sid in second.get(part, {}):
                first_used.add((part, sid))
                merged[tag] += 1
                continue
            it = {"id": "ROM-FE-%s-%02d" % (tag, n), "book": "Rom", "from": ex or docs[tag]["execution_id"], "ruling": rel,
                  "source": {"path": rel, "sha256": sha(rd(rel)), "list": "for_fable_end_review", "position": n, "source_id": sid},
                  "what": x.get("what") or x.get("item"), "why": x.get("why") or x.get("measurement"), "status": "open", "tier": "TRANSCRIBED"}
            if x.get("lane"):
                it["lens"] = x["lane"]
            if part:
                it["part"] = part
            if tag.startswith("PB-") and part in second:
                it["numbering_note"] = "written on the writer's rows, before the fix-up changed the row ids of this part"
                re_ruled = [r for r in docs["PB2-" + part]["rulings"] if r["finding_id"] == sid]
                if re_ruled:
                    it["later_ruling"] = {"path": L + "ruling_PB2_%s.json" % part, "disposition": re_ruled[0]["disposition"],
                                          "reason": re_ruled[0]["reason"]}
                    it["status"] = "disposed_by_the_second_ruling"
            if tag.startswith("PB2-"):
                old = [(k, o) for k, o in enumerate(docs["PB-" + part]["for_fable_end_review"], 1) if o["finding_id"] == sid]
                if old:
                    it["earlier"] = {"path": L + "ruling_PB_%s.json" % part, "position": old[0][0], "what": old[0][1]["what"],
                                     "why": old[0][1]["why"]}
            if sid in SETTLED:
                if SETTLED[sid] not in {c["question_id"] for c in docs["BB"]["row_changes_requested"]}:
                    raise SystemExit("REFUSED: the whole-book ruling orders no change under %s" % SETTLED[sid])
                it["status"] = "settled_by_the_whole_book_ruling"
                it["settled_by"] = {"path": BOOK_RULING, "question_id": SETTLED[sid]}
            if tag == "DINV":
                it["note"] = "the lane sent this list to the strategy; kept here so the end review sees it"
            items.append(it)
    if sum(merged.values()) != len(first_used):
        raise SystemExit("REFUSED: a merged item was counted twice")
    for rel in RECEIPTS:
        for n, line in enumerate(rd(rel).decode("utf-8").split("\n"), 1):
            r = json.loads(line) if line.strip() else {}
            if r.get("record_kind") != "completion" or RULED.search(r.get("attempt_id") or ""):
                continue
            for k, m in enumerate(NOTE.finditer(r.get("outcome") or ""), 1):
                tag = "RCPT-" + re.sub(r"^rom_(?:review_tooling_check|review|lexical_check|tool_fix_confirm)_|_a1$", "", r["attempt_id"]).upper()
                raw[tag] = raw.get(tag, 0) + 1
                items.append({"id": "ROM-FE-%s-%02d" % (tag, k), "book": "Rom", "from": r.get("execution_id") or r["amends_execution_id"], "ruling": rel,
                              "source": {"path": rel, "line": n, "line_sha256": sha(line.encode("utf-8")), "source_id": r["attempt_id"]},
                              "what": m.group(0).strip(" .;"), "why": "the receipt keeps this short form; the lane's deliverable, whose digest "
                              "stands in the same receipt line, holds the full text", "status": "open", "tier": "REPORTED"})
    v = "Rom/writer_lanes/_validate_writer_part_rom.py"
    if rd(v).decode("utf-8").count("ORCHESTRATOR RULING (2026-12-09, grader_fallback, for Fable's end review)") != 1:
        raise SystemExit("REFUSED: the part validator no longer carries its C2 ruling")
    raw["VAL-C2"] = 1
    items.append({"id": "ROM-FE-VAL-C2-01", "book": "Rom", "from": "orchestrator", "ruling": v, "source": {"path": v, "sha256": sha(rd(v)),
                  "source_id": "C2-PLAN-CONFLICT"}, "what": "C2 reports 3:31, the end of P08 and of part W2, as a warning and not a problem: the me "
                  "genoito stands in the verse of its own question, so the answer stays in the row.", "why": "The orchestrator ruled it, as a "
                  "recorded fallback, and wrote that Fable sees it at the end.", "status": "open", "tier": "TRANSCRIBED"})
    x = "Rom/close/row_id_crosswalk.v1.json"
    cw = json.loads(rd(x).decode("utf-8"))
    raw["CK1"] = 1
    items.append({"id": "ROM-FE-CK1-01", "book": "Rom", "from": "rom_close_kit_build_ck1_a1#e1", "ruling": x, "source": {"path": x,
                  "sha256": sha(rd(x)), "source_id": "row_id_crosswalk"}, "what": "%d places in the rows name another row or part by its part id "
                  "(W6-008 and the like). The delivered corpus numbers the rows M8-Rom-001 to M8-Rom-086, and writer_decision_id differs from the "
                  "part id in %d rows." % (cw["counts"]["references"], cw["counts"]["writer_decision_id_differs"]),
                  "why": "The text was left as it was accepted. Whether a later version rewrites the references is a wording point (OW-40).",
                  "status": "open", "tier": "MEASURED"})
    ids = [i["id"] for i in items]
    if len(ids) != len(set(ids)) or len(items) + sum(merged.values()) != sum(raw.values()):
        raise SystemExit("REFUSED: an item is lost or doubled")
    counts = {"raw_by_source": dict(raw), "raw": sum(raw.values()), "merged_into_second_ruling": dict(merged), "written": len(items),
              "by_status": dict(sorted(collections.Counter(i["status"] for i in items).items()))}
    return ("\n".join(json.dumps(i, ensure_ascii=False) for i in items) + "\n").encode("utf-8"), counts


def main():
    if sys.argv[1:] not in (["--write"], ["--check"]):
        raise SystemExit("usage: --write | --check")
    b, counts = build()
    try:
        have = OUT.read_bytes()
    except FileNotFoundError:
        have = None
    print(json.dumps({"sha256": sha(b), **counts}))
    if sys.argv[1] == "--check":
        print("MATCH" if have == b else "MISMATCH")
        return 0 if have == b else 1
    if have is not None and have != b:
        raise SystemExit("REFUSED: %s exists with other bytes" % OUT.name)
    if have is None:
        OUT.write_bytes(b)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
