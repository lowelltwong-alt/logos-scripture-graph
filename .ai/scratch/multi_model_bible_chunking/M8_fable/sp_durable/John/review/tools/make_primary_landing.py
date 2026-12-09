"""Build the landing row (m8_attempt_receipt.v1 completion) of one John primary lane from the deliverable's bytes plus
notification facts, and keep the landed bytes durable.

Ported 2026-12-07 from 1Cor/review/tools/make_primary_landing.py. The checks are the John primary brief's deliverable
contract (SP/John/review/PRIMARY_BRIEF.template.md), MEASURED here:
  one JSON object, no CR; every top-level key; attempt, execution, book, role and cluster equal the brief's; the rows
  digest equals the round's pin; the extract digest equals the installed extract; rows_reviewed and the items' row_ids
  each equal the cluster's rows exactly once; verdict in {support, challenge}; severity present exactly on a challenge;
  a non-empty claim, both_sides and evidence; a tier from the list; summary equals the recount; exactly one
  target_answers entry per scrutiny target of the cluster; every Greek-script phrase in any string is an exact substring
  of the RP or SBLGNT witness (raw bytes, or the verse texts joined by a space for a cross-verse run; NFC-only is a
  warning). A phrase already in skeleton form (no combining marks, casefolded, final sigma as medial; the greek_lib
  skeleton tier) counts as found only as a whole-word run of a witness's skeleton, and is a warning (added 2026-12-07:
  CR_c04 reported a measured RP/SBLGNT skeleton diff as labelled skeleton tokens; MEASURED: each was an RP 5:3 token).
  An accented phrase never falls back to the skeleton tier.
NEW for John (owner order 2026-12-06: check that subagents do real work, not thin work or rubber stamps), the THIN-WORK
checks, each a problem:
  every item carries a `checks` list with at least one entry per numbered step of its lens (LF 6, CR 6, OL 5); a check
  whose result is shorter than 25 characters or is a bare stamp ("ok", "fine", "consistent", "no issue", "n/a", "none",
  "pass", "verified", "correct") is thin; more than a quarter of an item's checks thin, or any support whose evidence
  names no verse, is a problem. A substantive check that names no verse is counted (checks_without_verse) but is not
  thin: a step such as "no cross-book link is used" or "the tier words fit" has no verse to name (recalibrated
  2026-12-07 on the first landed lane, CR_c01, whose 10 such checks were substantive; MEASURED by reading them); `tool_runs` must name the validator suite and at least one other
  run; `greek_collation.all_found` true while this script finds a missing phrase is a problem (a false self-report).
The landed bytes are copied create-only to SP/John/review/primaries/finals/ (E-85: scratch is wiped); an existing copy
with other bytes refuses. notification_time is stamped by this script's clock. A failing deliverable is still landed
and the row records each failure.

usage: make_primary_landing.py --lane LF|CR|OL --cluster cNN --agent-id ID --tokens N --tool-uses N --duration-ms N
       --outcome TEXT --summary TEXT [--note TEXT ...] --out FILE [--file FIXTURE]
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
P = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9"
         r"\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad")  # worker deliverables stay here until landed
BK = Path(__file__).resolve().parents[2]
ROWS_SHA = "06b273e918598d9832c6b6cdfd3fc97c97e1a36241a3ce5eb69cd611a92e61c4"
KEYS = ("attempt_id", "execution_id", "book", "role", "cluster", "model_ordered", "rows_file", "extract",
        "artifacts_reviewed", "rows_reviewed", "items", "target_answers", "tool_runs", "greek_collation", "summary",
        "unresolved_uncertainty", "e19_selfreport", "limit")
TIERS = {"MEASURED", "EXTRACTED", "TRANSCRIBED", "REPORTED", "INFERRED", "ASSUMED"}
SEV = {"high", "medium", "low"}
STEPS = {"LF": 6, "CR": 6, "OL": 5}
STAMP = re.compile(r"^\W*(ok|okay|fine|consistent|no issues?|n/?a|none|pass(ed)?|verified|correct|clean|good|yes|"
                   r"agrees?|confirmed)\W*$", re.I)
VREF = re.compile(r"\b\d{1,2}:\d{1,2}\b|John\.\d{1,2}\.\d{1,2}|\b(rp|sbl|web):")
GW = r"[\u0370-\u03FF\u1F00-\u1FFF][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u0342-\u0345\u2019\u02BC]*"
GPH = re.compile(GW + r"(?: " + GW + r")*")
ap = argparse.ArgumentParser()
for k in ("--lane", "--cluster", "--agent-id", "--outcome", "--summary", "--out"):
    ap.add_argument(k, required=True)
for k in ("--tokens", "--tool-uses", "--duration-ms"):
    ap.add_argument(k, required=True, type=int)
ap.add_argument("--note", action="append", default=[])
ap.add_argument("--file", help="fixture tests only: check this deliverable instead of the lane's OUT path")
a = ap.parse_args()
if a.lane not in STEPS:
    raise SystemExit("REFUSED: lane %r" % a.lane)
h = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
plan = json.loads((BK / "review_clusters.json").read_bytes().decode("utf-8"))
if plan["rows_file"]["sha256"] != ROWS_SHA:
    raise SystemExit("REFUSED: the cluster plan was built on other rows")
cl = {c["id"]: c for c in plan["clusters"]}[a.cluster]
ext_path = BK / "review" / "primaries" / "extracts" / ("extract_%s.json" % a.cluster)
EXT_SHA = h(ext_path.read_bytes())
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
tag = "%s_%s" % (a.lane, a.cluster)
att = "john_primary_%s_a1" % tag.lower()
eid = att + "#e1"
out_dir = P / "john_prim" / tag
f = Path(a.file) if a.file else out_dir / ("final_%s_e1.json" % tag)
problems, warnings, d, b, durable = [], [], None, b"", None
if not f.is_file():
    problems.append("deliverable absent")
else:
    b = f.read_bytes()
    if b"\r" in b:
        problems.append("CR bytes %d" % b.count(b"\r"))
    try:
        d = json.loads(b.decode("utf-8"))
    except ValueError as e:
        problems.append("not JSON: %s" % e)
    if not a.file:  # E-85: keep the landed bytes beside the receipts, create-only
        fin = BK / "review" / "primaries" / "finals"
        fin.mkdir(exist_ok=True)
        dst = fin / f.name
        if dst.exists():
            if dst.read_bytes() != b:
                raise SystemExit("REFUSED: %s exists with other bytes" % dst)
        else:
            fd = os.open(str(dst), os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_BINARY", 0))
            with os.fdopen(fd, "wb") as fh:
                fh.write(b)
            if dst.read_bytes() != b:
                raise SystemExit("REFUSED: read-back of %s differs" % dst)
        durable = {"path": str(dst).replace("\\", "/"), "sha256": h(b)}
wit = {}
skw = {}


def skel(s):
    """greek_lib.skeleton (greek_substrate/tools/greek_lib.py), restated so this tool takes no new import."""
    d = unicodedata.normalize("NFD", s)
    d = "".join(c for c in d if unicodedata.category(c) != "Mn").casefold().replace("\u03c2", "\u03c3")
    d = "".join("" if c in "\u02bc\u2019\u1fbd\u1fbf'" else (" " if unicodedata.category(c)[0] in "PSZ" else c)
                for c in d)
    return re.sub(r"\s+", " ", d).strip()


for w in ("rp", "sbl"):
    t = (BK / ("John_%s.txt" % w)).read_text(encoding="utf-8")
    joined = " ".join(x.split("\t", 1)[1] for x in t.splitlines() if "\t" in x)
    wit[w] = (t, joined, unicodedata.normalize("NFC", t + "\n" + joined))
    skw[w] = " " + skel(t + "\n" + joined) + " "


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from strings(v)


summ, greek = None, {"phrases": 0, "found_raw": 0, "found_nfc_only": 0, "found_skeleton_only": 0, "missing": 0}
thin = {"items_checked": 0, "checks_total": 0, "checks_thin": 0, "items_short_of_steps": 0, "items_mostly_thin": 0,
        "supports_without_verse": 0, "checks_without_verse": 0}
if isinstance(d, dict):
    problems += ["missing key %s" % k for k in KEYS if k not in d]
    want = {"attempt_id": att, "execution_id": eid, "book": "John", "role": "primary_" + a.lane, "cluster": a.cluster}
    problems += ["%s %r" % (k, d.get(k)) for k, v in want.items() if d.get(k) != v]
    if not isinstance(d.get("rows_file"), dict) or d["rows_file"].get("sha256") != ROWS_SHA:
        problems.append("rows_file.sha256 is not the round's pin")
    ex = d.get("extract") if isinstance(d.get("extract"), dict) else {}
    if ex.get("sha256") != EXT_SHA:
        problems.append("extract.sha256 is not the installed extract's digest")
    if ex.get("row_line_sha256_confirmed") is not True:
        problems.append("extract.row_line_sha256_confirmed is not true")
    if sorted(d.get("rows_reviewed") or []) != sorted(cl["row_ids"]):
        problems.append("rows_reviewed differs from the cluster")
    items = d.get("items") if isinstance(d.get("items"), list) else []
    rid = [i.get("row_id") if isinstance(i, dict) else None for i in items]
    problems += ["no item for %s" % r for r in cl["row_ids"] if r not in rid]
    problems += ["item for a row outside the cluster: %r" % r for r in rid if r not in cl["row_ids"]]
    problems += ["%d items for %s" % (rid.count(r), r) for r in sorted(set(rid), key=str) if rid.count(r) > 1]
    rec = {"supports": 0, "challenges": 0, "by_severity": {"high": 0, "medium": 0, "low": 0}}
    for i in items:
        if not isinstance(i, dict):
            problems.append("an item is not an object")
            continue
        r, v = i.get("row_id"), i.get("verdict")
        if v == "support":
            rec["supports"] += 1
            if "severity" in i:
                problems.append("%s: severity on a support" % r)
            if not any(VREF.search(e) for e in (i.get("evidence") or []) if isinstance(e, str)):
                thin["supports_without_verse"] += 1
                problems.append("%s: thin work: a support whose evidence names no verse" % r)
        elif v == "challenge":
            rec["challenges"] += 1
            if i.get("severity") in SEV:
                rec["by_severity"][i["severity"]] += 1
            else:
                problems.append("%s: severity %r on a challenge" % (r, i.get("severity")))
        else:
            problems.append("%s: verdict %r" % (r, v))
        for k in ("claim", "both_sides"):
            if not (isinstance(i.get(k), str) and i[k].strip()):
                problems.append("%s: empty %s" % (r, k))
        if i.get("tier") not in TIERS:
            problems.append("%s: tier %r" % (r, i.get("tier")))
        if not (isinstance(i.get("evidence"), list) and i["evidence"]):
            problems.append("%s: empty evidence" % r)
        ch = i.get("checks") if isinstance(i.get("checks"), list) else []
        thin["items_checked"] += 1
        n_thin = 0
        for c in ch:
            res = c.get("result") if isinstance(c, dict) else None
            if not isinstance(res, str) or len(res.strip()) < 25 or STAMP.match(res):
                n_thin += 1
            elif not VREF.search(res):
                thin["checks_without_verse"] += 1
        thin["checks_total"] += len(ch)
        thin["checks_thin"] += n_thin
        if len(ch) < STEPS[a.lane]:
            thin["items_short_of_steps"] += 1
            problems.append("%s: thin work: %d checks for a %d-step lens" % (r, len(ch), STEPS[a.lane]))
        if ch and n_thin * 4 > len(ch):
            thin["items_mostly_thin"] += 1
            problems.append("%s: thin work: %d of %d checks are stamps or under 25 characters" % (r, n_thin, len(ch)))
    summ = rec
    if d.get("summary") != rec:
        problems.append("summary %r differs from the recount %r" % (d.get("summary"), rec))
    ta = [t.get("target") if isinstance(t, dict) else None for t in (d.get("target_answers") or [])]
    if sorted(ta, key=str) != sorted(cl["scrutiny_targets"]):
        problems.append("target_answers targets %r, want %r" % (ta, cl["scrutiny_targets"]))
    tr = d.get("tool_runs") if isinstance(d.get("tool_runs"), list) else []
    if not any("run_validator_suite" in json.dumps(t) for t in tr) or len(tr) < 2:
        problems.append("thin work: tool_runs must name the validator suite run and at least one other run")
    for s in strings(d):
        for ph in GPH.findall(s):
            greek["phrases"] += 1
            if any(ph in raw or ph in jn for raw, jn, _ in wit.values()):
                greek["found_raw"] += 1
            elif any(unicodedata.normalize("NFC", ph) in nf for _, _, nf in wit.values()):
                greek["found_nfc_only"] += 1
                warnings.append("Greek phrase found only after NFC: %s" % ph)
            elif skel(ph) == ph and any(" " + ph + " " in sk for sk in skw.values()):
                greek["found_skeleton_only"] += 1
                warnings.append("Greek skeleton-form token found in a witness skeleton: %s" % ph)
            else:
                greek["missing"] += 1
                problems.append("Greek phrase not in RP or SBLGNT: %s" % ph)
    gc = d.get("greek_collation") if isinstance(d.get("greek_collation"), dict) else {}
    if gc.get("all_found") is True and greek["missing"]:
        problems.append("greek_collation.all_found is true but %d phrase(s) are missing (a false self-report)"
                        % greek["missing"])
    if not isinstance(gc.get("strings_checked"), int):
        problems.append("greek_collation.strings_checked is not a count")
elif d is not None:
    problems.append("not one JSON object")
work = sorted(p.name for p in (out_dir / "work").iterdir()) if (out_dir / "work").is_dir() and not a.file else []
row = {
    "schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "John",
    "attempt_id": att, "amends_execution_id": eid, "lane": "primary_%s" % tag,
    "agent_id": a.agent_id, "model_ordered": "claude-opus-5-5",
    "model_actual": "UNAVAILABLE (the notification does not report the served model)",
    "model_actual_tier": "UNAVAILABLE", "grader_role": "grader_fallback (OW-25)",
    "outcome": a.outcome, "notification_time": NOW + " (the orchestrator's read of the notification, measured by this "
    "script's clock when the landing row was built; an upper bound; the notification carried no time)",
    "tokens_notification_unit": a.tokens,
    "tokens_spend_unit": "UNAVAILABLE (the notification reports subagent_tokens only)",
    "token_note": "subagent_tokens from the completion notification; OW-28 tracked, not enforced",
    "tool_uses": a.tool_uses, "duration_ms": a.duration_ms, "out_dir": str(out_dir).replace("\\", "/"),
    "outputs": ([{"path": str(f).replace("\\", "/"), "sha256": h(b)}] if b else []),
    "durable_copy": durable,
    "result_summary": a.summary,
    "orchestrator_verification": {
        "method": "John/review/tools/make_primary_landing.py: JSON parse, schema keys, identity fields, rows and "
                  "extract digests, one item per cluster row (%d rows of %s), verdict/severity/claim/both_sides/tier/"
                  "evidence, summary recount, target answers, THIN-WORK checks (per-step checks with verse, supports "
                  "with verse, tool runs), Greek phrases against both witnesses, CR count (MEASURED)"
                  % (len(cl["row_ids"]), a.cluster),
        "problems": problems, "warnings": warnings, "summary_recount": summ, "greek_phrases": greek,
        "thin_work": thin},
    "for_fable_end_review": a.note,
    "working_files_count": len(work), "working_files_manifest": work,
    "lane_verdict": ("LANDED_FORM_OK (form and measured-work checks only; the findings are candidate claims)"
                     if not problems else "LANDED_WITH_FORM_PROBLEMS"),
}
Path(a.out).write_text(json.dumps(row, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"row_built": eid, "problems": problems[:12], "n_problems": len(problems), "warnings": len(warnings),
                  "summary": summ, "greek": greek, "thin": thin, "work_files": len(work)}, ensure_ascii=False))
