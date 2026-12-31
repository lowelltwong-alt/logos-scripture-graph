#!/usr/bin/env python3
"""The two things the third boss ruling on Revelation's merged lanes asks the orchestrator to show by measure
(Rev/merged_close/boss_mb3_e1/ruling.json, ruling_reason; checked_by_neither 3 and 4).

usage: gen_mb3_conditions.py --m8 M8 --receipt PREVIEW.json --out FILE   (create-only; reads, measures, writes FILE only)
"""
import argparse, collections, difflib, hashlib, json, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser()
for x in ("--m8", "--receipt", "--out"):
    ap.add_argument(x, required=True)
a = ap.parse_args()
M8 = Path(a.m8).resolve(); SP = M8 / "sp_durable"; R = SP / "Rev"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rd(p):
    return Path(p).read_text(encoding="utf-8")


def leaves(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from leaves(v, p + "/" + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from leaves(v, p + "/" + str(i))
    else:
        yield p, x


def cmp_leaves(old, new):
    o, n = dict(leaves(old)), dict(leaves(new))
    return {"leaves_before": len(o), "leaves_now": len(n), "changed": sum(1 for k in o if k in n and o[k] != n[k]),
            "added": sorted(set(n) - set(o)), "removed": sorted(set(o) - set(n))}


def pins(b):
    o = {}
    for ln in rd(R / "review" / ("BRIEF_MERGED_%s.md" % b)).split("\n"):
        m = re.match(r"^\|\s*`([^`]+)`\s*\|\s*`([0-9a-f]{64})`", ln)
        if m:
            o[m[1].replace("\\", "/")] = m[2]
    return o


def real(p):
    return SP / p[3:] if p.startswith("SP/") else M8 / p[3:] if p.startswith("M8/") else M8 / p


def rel(p):
    return Path(p).resolve().relative_to(M8).as_posix()


P = {b: pins(b) for b in ("A4", "B4", "A5", "B5")}
graded = {}
for b in ("A4", "B4"):
    for p, h in P[b].items():
        graded.setdefault(p, set()).add(h)
moved = {}
for p, hs in sorted(graded.items()):
    f = real(p)
    if not f.is_file():
        raise SystemExit("STOP: a file graded at a4 is missing: " + p)
    if hs != {sha(f)}:
        if len(hs) != 1:
            raise SystemExit("STOP: the two a4 briefs give different digests for " + p)
        old = f.with_name(f.name + ".pre_" + next(iter(hs))[:12])
        if not old.is_file() or sha(old) not in hs:
            raise SystemExit("STOP: no kept copy of the graded bytes of " + p)
        moved[rel(f)] = (f, old, {b: P[b][p] for b in ("A5", "B5") if p in P[b]})
EXPECT = {"ERROR_PATTERN_LEDGER.v1.md", "sp_durable/Rev/close/close_params.v1.json", "sp_durable/Rev/disputes.json",
          "sp_durable/Rev/decision_trail/index/decision_index_Rev.v1.jsonl",
          "sp_durable/Rev/fable_end_review/Rev_fable_end_packet.v1.json", "sp_durable/campaign/_close_book.py"}
if set(moved) != EXPECT:
    raise SystemExit("STOP: the moved set is not the one this record explains: %s" % sorted(set(moved) ^ EXPECT))


def base(k):
    f, old, a5 = moved[k]
    return {"file": k, "sha256_graded_at_a4": sha(old), "kept_copy": rel(old), "sha256_in_a5_briefs": a5, "sha256_now": sha(f)}


out = []
# 1 ledger
k = "ERROR_PATTERN_LEDGER.v1.md"; f, old, _ = moved[k]
ob, nb = old.read_bytes(), f.read_bytes()
tail = nb[len(ob):].decode("utf-8")
if not nb.startswith(ob):
    raise SystemExit("STOP: the ledger is not the graded bytes plus an ending")
out.append({**base(k), "cause": "owner directives for Romans were appended", "measured": {
    "new_file_starts_with_the_graded_bytes": True, "headings_added": [x for x in tail.split("\n") if x.startswith("#")]},
    "touches_what_the_lanes_graded_for_revelation": "no: nothing before the addition changed"})
# 2 close params
k = "sp_durable/Rev/close/close_params.v1.json"; f, old, _ = moved[k]
c = cmp_leaves(json.loads(rd(old)), json.loads(rd(f)))
out.append({**base(k), "cause": "generated again by campaign/_make_close_params.py from the close spec: once to name the a5 lanes, once after "
            "they landed, once for four landed folders the list had missed, once for gate item 1's figures in the receipt text",
            "measured": c, "touches_what_the_lanes_graded_for_revelation":
            "it is a generated record of names and digests; the dry close report made from it is measured below"})
# 3 index
k = "sp_durable/Rev/decision_trail/index/decision_index_Rev.v1.jsonl"; f, old, _ = moved[k]


def rows(p):
    d = [json.loads(x) for x in rd(p).split("\n") if x.strip()]
    key = next(q for q in ("unit", "decision_id", "row_id", "id") if q in d[0])
    return {r[key]: r for r in d}


o, n = rows(old), rows(f)
if list(o) != list(n):
    raise SystemExit("STOP: the index does not list the same decisions")
cnt = collections.Counter(q for u in n for q in set(o[u]) | set(n[u]) if o[u].get(q) != n[u].get(q))
for q in ("span", "reason", "rejected_alternative", "confidence"):
    if cnt[q]:
        raise SystemExit("STOP: the index field %s changed" % q)
out.append({**base(k), "cause": "rebuilt by campaign/decision_index/gen_decision_index.py", "measured": {
    "decisions": len(n), "rows_in_which_each_field_changed": dict(sorted(cnt.items())),
    "span_reason_rejected_alternative_confidence": "0 rows changed"},
    "touches_what_the_lanes_graded_for_revelation": "no: it lists where the records are; no passage, reason, rival or confidence changed"})
# 4 disputes
k = "sp_durable/Rev/disputes.json"; f, old, _ = moved[k]


def ents(p):
    d = json.loads(rd(p)); l = d if isinstance(d, list) else next(v for v in d.values() if isinstance(v, list) and v and isinstance(v[0], dict))
    key = next(q for q in ("unit", "decision_id", "row_id", "id", "final_row_id") if q in l[0])
    return {e[key]: e for e in l}


o, n = ents(old), ents(f)
if set(o) - set(n):
    raise SystemExit("STOP: a dispute entry was removed")
ch = [{"entry": u, "field": q, "before": o[u].get(q), "now": n[u].get(q)} for u in o for q in sorted(set(o[u]) | set(n[u])) if o[u].get(q) != n[u].get(q)]
if {c["field"] for c in ch} - {"outcome", "story", "still_open", "sent_to_end_review"}:
    raise SystemExit("STOP: a dispute field outside the four explained ones changed")
out.append({**base(k), "cause": "three entries added by gen_disputes_rev.py; then the last record reader's (R6c) findings put right by "
            "fix_r6c_disputes.py", "measured": {"entries_before": len(o), "entries_now": len(n), "entries_added": sorted(set(n) - set(o)),
            "entries_removed": [], "fields_changed_in_the_old_entries": ch, "positions_ruling_span_decision_title": "0 changed"},
            "touches_what_the_lanes_graded_for_revelation": "yes, in the words of the record: these are corrections of what the record tells, "
            "and three more entries. No passage moved. This pair does not cover them; the fresh record reader R6c read all 65 entries, and "
            "the trail gate T10 holds the one entry still unread in its present form, W4-005"})
# 5 packet
k = "sp_durable/Rev/fable_end_review/Rev_fable_end_packet.v1.json"; f, old, _ = moved[k]
od, nd = json.loads(rd(old)), json.loads(rd(f)); c = cmp_leaves(od, nd)
lo, ln = dict(leaves(od)), dict(leaves(nd)); diff = sorted(q for q in set(lo) | set(ln) if lo.get(q) != ln.get(q))
if [q for q in diff if not q.startswith("/inputs/")]:
    raise SystemExit("STOP: the packet changed outside its list of inputs: %s" % diff[:5])
out.append({**base(k), "cause": "generated again by gen_fable_end_packet.py when an input's digest moved", "measured": {**c, "changed_at": diff},
            "touches_what_the_lanes_graded_for_revelation": "no: only the digests of its inputs changed; the rows and the 298 items are the same"})
# 6 close tool
k = "sp_durable/campaign/_close_book.py"; f, old, _ = moved[k]
d = [x for x in difflib.unified_diff(rd(old).split("\n"), rd(f).split("\n"), lineterm="", n=0) if x[:1] in "+-" and x[:3] not in ("+++", "---")]
gone = [x for x in d if x.startswith("-")]
out.append({**base(k), "cause": "the decision-trail gates were added on 2026-12-22", "measured": {
    "lines_added": len(d) - len(gone), "lines_removed": gone, "added_text": [x[1:] for x in d if x.startswith("+")]},
    "touches_what_the_lanes_graded_for_revelation": "it makes the close stricter: it adds the decision-trail gates T1 to T10 and the checks that go with them, and "
    + ("no line taken away" if not gone else "%d line(s) replaced, shown here" % len(gone))})

# condition 1
rc = json.loads(rd(a.receipt)); lm = json.loads(rd(R / "merged_close/lane_b_e5/lane_meta.json"))
hits = [{"at": p, "text": v} for p, v in leaves(rc) if isinstance(v, str) and "claude-opus-5-6" in v]
fc = json.loads(rd(R / "merged_close/lane_b_e5/final_check.json"))
led = rd(M8 / "ERROR_PATTERN_LEDGER.v1.md").split("\n")
Q = ("one Fable and one Opus lane for decorrelation", "Every check from here has two blind lanes, ONE Fable and ONE Opus")
auth = []
for q in Q:
    # the ledger wraps its lines, so each window of four lines is joined and its spaces made single
    win = [i for i in range(len(led)) if q in " ".join(" ".join(led[i:i + 4]).split())]
    if not win:
        raise SystemExit("STOP: the owner's words are not in the ledger: " + q)
    auth.append({"words": q, "ledger_line": max(i for i in win if i - win[0] < 4) + 1})
if not hits or lm.get("model") != "claude-opus-5-6" or fc.get("model") != "claude-opus-5-6":
    raise SystemExit("STOP: the receipt or lane B's own files do not name claude-opus-5-6")
rule = json.loads(rd(R / "merged_close/boss_mb3_e1/ruling.json"))
rec = {"schema": "m8_rev_boss_conditions.v1", "book": "Rev", "written_by": "the coordinating session (claude-opus-5-6)", "date": "2026-12-23",
       "ruling": {"file": "sp_durable/Rev/merged_close/boss_mb3_e1/ruling.json", "sha256": sha(R / "merged_close/boss_mb3_e1/ruling.json"),
                  "ruling": rule["ruling"], "asks": [x for x in rule["checked_by_neither"] if x["n"] in (3, 4)]},
       "condition_1_the_receipt_names_lane_b_truly": {"result": "SHOWN", "receipt_preview_sha256": sha(a.receipt),
           "receipt_preview_is": "a dry report made outside the project; the close writes the real receipt from the same settings",
           "lane_b_lane_meta": {"sha256": sha(R / "merged_close/lane_b_e5/lane_meta.json"), "record": lm},
           "receipt_fields_naming_claude_opus_5_6": hits,
           "authority": {"directives": "OW-42 point 4 as amended by OW-44 rule 1; both say 'one Opus' with no version. OW-42 point 2's 'Opus 5.5' speaks "
                         "of build and writer work", "ledger_sha256": sha(M8 / "ERROR_PATTERN_LEDGER.v1.md"), "words": auth},
           "tier": "MEASURED for the fields; that the wording covers claude-opus-5-6 is the coordinator's reading (R209, R227), told to the owner"},
       "condition_2_files_moved_since_a4": {"result": "SHOWN", "files_graded_at_a4": len(graded), "missing_today": 0, "changed_today": len(out),
           "how": "the digest tables of BRIEF_MERGED_A4.md and BRIEF_MERGED_B4.md against the bytes on disk", "files": out}}
b = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
with open(a.out, "xb") as h:
    h.write(b)
print(json.dumps({"sha256": hashlib.sha256(b).hexdigest(), "bytes": len(b), "graded": len(graded), "changed": len(out), "receipt_fields": len(hits)}))
