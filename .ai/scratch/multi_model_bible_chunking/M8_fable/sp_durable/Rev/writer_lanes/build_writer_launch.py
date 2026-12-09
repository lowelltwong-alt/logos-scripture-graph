#!/usr/bin/env python3
"""Build one Revelation writer part's brief and launch message from BRIEF_W.template.md, pins MEASURED from disk.

Ported 2026-12-09 from Rom/writer_lanes/build_writer_launch.py (lane rev_writer_tooling_w0_a1, claude-opus-5-5,
bounded build work checked by Fable under OW-42). The part facts come from strategy_plan_Rev.json (parts, parents with
titles) and from strategy §9, whose table header, rule and the part's row are sliced verbatim. By section, never by
line number, it slices verbatim from book_strategy_Rev.md: §3's two attribution lines (each checked equal to the
inventory's attribution), §5's series register (from its "Series register" line to the end of its list), §6's
unit_type table, every §7 item that names a verse of the part or the part's id, and §8 whole (Fable SB ruling,
orchestrator obligation 2: §3, §5 and §6 beside §8). It renders the part's own entries of rev_web_departures.v1.json
(the WRB ruling's list) as JSON lines, and the 19 writer bindings verbatim from the pinned rulings (T1B
writer_brief_rules 7, T3B writer_brief_bindings 7, FXB writer_brief_bindings 5). The book facts' counts are measured
from the witness files and pmarks_Rev.json at build time, and the template's two literal mark claims are asserted
(fail closed). The C-graded parent seams are read from the §5 table into {{C_SEAMS}}. The message, the digest helpers,
the ledger path, the common pins, the stop reasons, lands and the efficiency worker block are imported from
../phase0_lanes/build_launch.py so that both waves launch under one contract; the common pin
campaign/grader_models.v1.json is dropped, because OW-42 supersedes the OW-25 grader carrier for Revelation (as
build_launch's own K lanes drop it). A relaunch (--execution N > 1) gets a fresh OUT, lane_<part>_e<N>, per L-0089.

It refuses to overwrite a brief or message that exists and differs (E-41, E-44); refuses a brief that names another
book of the campaign outside the verbatim blocks copied from Revelation's pinned files (E-65: Rom, Romans, Dan, Daniel,
Ezek, Ezekiel, 1Cor, Corinthians, and John's Gospel by name; bare "John" is Revelation's seer, §8 rule 7, and is not
refused); the verbatim blocks are exempt because FXB F02's binding itself names Daniel, Ezekiel and Isaiah, and §5 and
§8 name John the seer; refuses when a pin is missing, when the pin guard is not CLEAR on the brief it would write, and
when a binding or a section slice cannot be found exactly once. It then runs _brief_pin_check.py and
_launch_message_check.py --book Rev and prints their verdicts and the digests.

WRITE SITES (E-67): without --dry-run, exactly two files, both create-only through build_launch.write_once:
BK/writer_lanes/BRIEF_<part>[_e<N>].md and BK/writer_lanes/launch_message_<part>[_e<N>].txt (BK is the Revelation book
directory, SP/Rev by default). It creates no directory other than BK/writer_lanes if absent (write_once's mkdir) and
does NOT create the writer's OUT: the orchestrator creates OUT and OUT\\work before launch, because the brief tells the
writer that OUT already exists. Its child processes (_inflight_pin_guard.py, _brief_pin_check.py,
_launch_message_check.py) are read-only and run with -B and PYTHONDONTWRITEBYTECODE=1. With --dry-run it writes
NOTHING: it renders the brief in memory and prints its digest, the placeholder and E-65 verdicts, every pin's digest,
and which departure lines and bindings the rendered text carries. --template (dry-run only) renders from another
template, for the E-65 refusal test.

usage: build_writer_launch.py --part W1..W10|ALL [--execution N] [--dry-run [--template FILE]] [--book-dir DIR]
"""
import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
_ap0 = argparse.ArgumentParser(add_help=False)
_ap0.add_argument("--book-dir")
BK = Path(_ap0.parse_known_args()[0].book_dir or HERE.parent).resolve()
SP = BK.parent
sys.path.insert(0, str(BK / "phase0_lanes"))
from build_launch import MESSAGE, write_once, sha, LEDGER, COMMON, STOPS, lands, M8, worker_block  # noqa: E402

REC = BK / "rev_writer_attempt_receipts.jsonl"
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w")
WORK = "dividing the book into candidate reading units (chunk rows) with byte-cited boundary evidence"
MODEL_LINE = ("This writer lane runs on claude-opus-5-5 as bounded build work checked by Fable: under OW-42 "
              "(Revelation's Fable mesh, ledger lines 3974-4012) Fable lanes check each writer part.")
ATTEMPT_FMT = "rev_writer_%s_a1"
RO = "READ ONLY - NEVER RUN (the suite runs it)"
SUITE = ["citation_sweep", "normalize_greek_in_json", "check_web_quotes", "check_refs_mirror", "check_marks",
         "check_universals", "ngram7", "cap_sweep", "check_register", "check_role_tokens", "check_placeholders"]
OTHER_BOOK = re.compile(r"\b(Rom|Romans|Dan|Daniel|Ezek|Ezekiel|1Cor|1 Cor|Corinthians)\b"
                        r"|\bGospel of John\b|\bJohn's Gospel\b|\bJn\b")
PARTS = ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10"]   # a literal: the receipt scripts read it by ast
_COMMON_KEYS = ["campaign/grader_models.v1.json", "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md",
                "../ERROR_PATTERN_LEDGER.v1.md"]
if [c[0] for c in COMMON] != _COMMON_KEYS:
    raise SystemExit("REFUSED: build_launch.COMMON is no longer %s; re-port the common pins" % _COMMON_KEYS)
BINDING_SOURCES = [("T1B", "Rev/phase0_landed/T1B/t1_ruling_t1b.json", "writer_brief_rules", 7),
                   ("T3B", "Rev/phase0_landed/T3B/t3_ruling_t3b.json", "writer_brief_bindings", 7),
                   ("FXB", "Rev/phase0_landed/FXB/fx_ruling_fxb.json", "writer_brief_bindings", 5)]
PINS = [
    ("Rev/tools/TOOLKIT.md", "READ whole, first", "the book facts, the hazards and the tools' contracts"),
    ("Rev/book_strategy_Rev.md", "READ whole", "the BINDING book strategy"),
    ("Rev/strategy_plan_Rev.json", "READ", "the strategy's machine plan: parents, parts, scrutiny targets, zone "
     "dispositions, the device-onset (cal_no_onset) list"),
    ("Rev/Rev_rp.txt", "READ; splice every Greek string from it",
     "the primary witness: Robinson-Pierpont Byzantine Textform (Unlicense), one verse per line; 404 verses, no "
     "12:18, its 13:1 opening with the standing clause"),
    ("Rev/Rev_sbl.txt", "READ; splice a disclosed SBLGNT reading from it, signs kept",
     "the secondary witness: SBLGNT (CC BY 4.0) with its critical signs, one verse per line; 405 verses, with 12:18"),
    ("Rev/Rev_web_clean.txt", "READ", "the WEB text, cleaned; its [fn] markers are not words"),
    ("Rev/verse_inventory.json", "READ", "the verse counts per chapter, WEB face"),
    ("Rev/web_greek_verse_check.json", "READ", "the WEB/RP/SBLGNT verse-count check per chapter"),
    ("Rev/web_greek_offset_map.json", "READ", "the WEB/Greek crosswalk (offset zero, not identity; zones 12:18 "
     "sbl_only_verse and 13:1 sbl_split_remainder)"),
    ("Rev/pmarks_Rev.json", "READ", "the RP pilcrows at verse start and mid-verse, the WEB paragraph starts, the "
     "SBLGNT variant sites, the RP/SBLGNT difference list and the WEB footnote verses"),
    ("Rev/rev_device_inventory.json", "READ", "the EXTRACTED devices: families, formulae, pairs, attribution"),
    ("Rev/rev_web_departures.v1.json", "READ; copy each disclosure line by script",
     "the WEB departure list, from the Fable WRB ruling: the verses where the WEB departs from RP in person or number"),
    ("Rev/phase0_landed/SB/strategy_ruling_sb.json", "READ, through scripts of yours",
     "the Fable SB ruling on the strategy (its corrections are in the strategy you read)"),
] + [(rel, "READ, through scripts of yours; its %s are rendered verbatim in this brief" % key,
      "the Fable %s ruling" % src) for src, rel, key, _ in BINDING_SOURCES] + [
    ("Rev/tools/rev_lib.py", "READ; you may import it (python -B with PYTHONDONTWRITEBYTECODE=1); never run its "
     "selftest", "the Revelation library: verse order, faces, refs, the 12:18 and 13:1 zones, witness loaders, the "
     "Greek-run pattern, norm_english, web_quote_found"),
    ("../greek_substrate/tools/greek_lib.py", "READ ONLY - NEVER RUN; rev_lib imports it at load time; never call its "
     "load_* functions", "the Greek substrate library: nfc, skeleton, strip_accents, the Greek-run pattern"),
    ("Rev/tools/check_tiling.py", "RUN on a private copy in OUT\\work only", "the tiling check"),
    ("Rev/tools/run_validator_suite.py", "RUN on a private copy in OUT\\work only (it writes its report beside it)",
     "the validator suite"),
] + [("Rev/tools/%s.py" % m, RO, "a validator suite member") for m in SUITE] + [
    ("Rev/writer_lanes/_validate_writer_part_rev.py", "RUN on a private copy in OUT\\work only (it writes "
     "nothing)", "the writer-part validator: schema, unit types, tiling, seams, the §10 conventions C1-C15, the "
     "Fable bindings it can test, spliced Greek, departure lines and attribution"),
] + [c for c in COMMON if c[0] != "campaign/grader_models.v1.json"]


def cv(ch, v):
    return "%d:%d" % (ch, v)


def one(seq, pred, what):
    hits = [x for x in seq if pred(x)]
    if len(hits) != 1:
        raise SystemExit("REFUSED: strategy %s matched %d lines, not 1" % (what, len(hits)))
    return hits[0]


def section_lines(strat, num):
    lines = strat.splitlines()
    a = one(range(len(lines)), lambda i: lines[i].startswith("## %s " % num), "%s heading" % num)
    b = next((i for i in range(a + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return lines[a:b]


def neighbour(ch, v, step, last):
    if step < 0:
        if v > 1:
            return ch, v - 1
        return (ch - 1, last[ch - 1]) if ch > 1 else None
    if v < last[ch]:
        return ch, v + 1
    return (ch + 1, 1) if ch + 1 in last else None


REF_RANGE = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})(?:-(?:(\d{1,2}):)?(\d{1,3}))?(?![\d:])")


def names_part(line, part, s, e):
    if re.search(r"\b%s\b" % part, line):
        return True
    for m in REF_RANGE.finditer(line):
        a = (int(m.group(1)), int(m.group(2)))
        b = (int(m.group(3)) if m.group(3) else a[0], int(m.group(4))) if m.group(4) else a
        if a <= e and b >= s:
            return True
    return False


def part_facts(part, plan, strat, last):
    p = {x["id"]: x for x in plan["parts"]}[part]
    parents = {x["id"]: x for x in plan["parents"]}
    s, e = [tuple(int(n) for n in x.split(":")) for x in (p["start"], p["end"])]
    sec9 = section_lines(strat, "§9")
    head = [one(sec9, lambda x: x.startswith("| id |"), "§9 table header"),
            one(sec9, lambda x: x.startswith("|---"), "§9 table rule"),
            one(sec9, lambda x: x.startswith("| %s |" % part), "§9 row " + part)]
    out = ["- **Part %s**: WEB %s-%s, %d verses. Your deliverable file name is `%s_rows.jsonl`."
           % (part, cv(*s), cv(*e), p["verses"], part)]
    out.append("- **Parents** (id, span on the WEB face, title; `parent_collection` is the id then the title in "
               "parentheses):")
    for pid in p["parents"]:
        q = parents[pid]
        out.append("  - %s: %s-%s, %d verses. Title: %s" % (pid, q["start"], q["end"], q["verses"], q["title"]))
    seams = p["internal_parent_seams"]
    out.append("- **Internal parent seams** (a row never straddles one): %s." % ("; ".join(seams) if seams else "none"))
    ro = [neighbour(*s, -1, last), neighbour(*e, 1, last)]
    ro = ["%s (%s-%s)" % (q["id"], q["start"], q["end"]) for x in ro if x for q in plan["parents"]
          if tuple(int(n) for n in q["start"].split(":")) <= x <= tuple(int(n) for n in q["end"].split(":"))]
    out.append("- **Read-only context** (read it to weigh your outer edges; never tile it): %s."
               % (" and ".join(ro) if ro else "none"))
    out.append("- From strategy §9, verbatim:")
    out.append("")
    out.extend(head)
    rng = "Rev.%d.%d-Rev.%d.%d" % (s + e)
    return "\n".join(out), rng, s, e


def c_seams(strat, plan):
    """The §5 parent seams graded C, as 'prev/start', checked against the plan's parents."""
    pars = {x["id"]: x for x in plan["parents"]}
    order = [x["id"] for x in plan["parents"]]
    got = re.findall(r"^\| (P\d\d) \| (\d+:\d+)-(\d+:\d+) \| \d+ \| [^|]* \| \[C\] [^|]*\|$", strat, re.M)
    if len(got) != 10:
        raise SystemExit("REFUSED: the §5 table yields %d C-graded parents, not §1's 10" % len(got))
    out = []
    for pid, st, en in got:
        if pars[pid]["start"] != st or pars[pid]["end"] != en:
            raise SystemExit("REFUSED: §5 row %s disagrees with the plan" % pid)
        out.append("%s/%s" % (pars[order[order.index(pid) - 1]]["end"], st))
    return ", ".join(out)


def strategy_copies(strat, inv_attr):
    sec3 = section_lines(strat, "§3")
    attr = [one(sec3, lambda x, t=t: x == "- " + t, "§3 attribution line") for t in (inv_attr["greek"], inv_attr["english"])]
    sec5 = section_lines(strat, "§5")
    a = sec5.index(one(sec5, lambda x: x.startswith("Series register"), "§5 series register line"))
    reg = [sec5[a]]
    for x in sec5[a + 1:]:
        if x.strip() and not x.startswith("- "):
            break
        reg.append(x)
    reg = "\n".join(reg).strip("\n").split("\n")
    sec6 = section_lines(strat, "§6")
    t0 = sec6.index(one(sec6, lambda x: x.startswith("| unit_type |"), "§6 unit_type table header"))
    tab = []
    for x in sec6[t0:]:
        if not x.startswith("|"):
            break
        tab.append(x)
    if len(tab) != 16:
        raise SystemExit("REFUSED: §6's unit_type table has %d lines, not a header, a rule and 14 rows" % len(tab))
    a8 = strat.index("\n## §8 Register and hygiene\n") + 1
    b8 = strat.index("\n## §9 ", a8) + 1
    return "\n".join(attr), "\n".join(reg), "\n".join(tab), strat[a8:b8].rstrip("\n")


def book_counts(bk):
    vl = re.compile(r"^Rev\.(\d+)\.(\d+)\t")
    rp = [vl.match(x).groups() for x in (bk / "Rev_rp.txt").read_text(encoding="utf-8").splitlines() if vl.match(x)]
    sbl_text = (bk / "Rev_sbl.txt").read_text(encoding="utf-8")
    sbl = [vl.match(x).groups() for x in sbl_text.splitlines() if vl.match(x)]
    pm = json.loads((bk / "pmarks_Rev.json").read_text(encoding="utf-8"))
    om = json.loads((bk / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    inv = json.loads((bk / "verse_inventory.json").read_text(encoding="utf-8"))
    dinv = json.loads((bk / "rev_device_inventory.json").read_text(encoding="utf-8"))
    n_web = sum(int(n) for n in inv["chapters"].values())
    only = [z["ref"] for z in om["zones"] if z["kind"] == "sbl_only_verse"]
    if not (len(rp) == n_web and len(sbl) == n_web + len(only) and only == ["Rev.12.18"]
            and om["ref_offset_zero_throughout"] is True and om["identity_throughout"] is False):
        raise SystemExit("REFUSED: the witness counts or the offset map no longer match the template's fact 1")
    mids = pm["rp_paragraph_midverse_offsets"]
    letter = {"Rev.%d.%d" % tuple(x) for x in dinv["citation_sweep_constants"]["LETTER_OPENING_PAIRS"]}
    sev = {"Rev.7.%d" % v for v in range(5, 9)}
    rp_d = {"Rev.%s.%s" % g: x.split("\t", 1)[1] for g, x in zip(rp, [y for y in (bk / "Rev_rp.txt").read_text(
        encoding="utf-8").splitlines() if vl.match(y)])}

    def bare(t):
        return "".join(ch for ch in unicodedata.normalize("NFD", t) if not unicodedata.combining(ch)).lower()

    if (set(mids) != letter | sev or any(len(mids[r]) != 1 for r in letter) or any(len(mids[r]) != 2 for r in sev)
            or not all("ταδε" in bare(rp_d[r][max(0, mids[r][0] - 1):mids[r][0] + 5]) for r in letter)):
        # pmarks gives character offsets "before pilcrow removal": measured, the offset lands on Tade in 2:1 and 3:1
        # and one character past it in the other five commission verses, so the check allows that one character
        raise SystemExit("REFUSED: the mid-verse pilcrows are no longer one before Tade legei in each commission verse "
                         "and two in each of 7:5-7:8 (template fact 5)")
    if any(r.endswith(".1") and r.count(".") == 2 for r in pm["rp_paragraph_starts"]):
        raise SystemExit("REFUSED: a chapter's first verse now carries an RP pilcrow (template fact 5)")
    signs = sorted({ch for ch in sbl_text if "\u2e00" <= ch <= "\u2e0f"})
    return {"{{N_WEB}}": str(n_web), "{{N_SBL}}": str(len(sbl)), "{{N_DIFF}}": str(len(pm["rp_sbl_differences"])),
            "{{N_SIGN}}": str(len(pm["sbl_variant_sites"])), "{{N_RP_START}}": str(len(pm["rp_paragraph_starts"])),
            "{{N_RP_MID_SITES}}": str(sum(len(v) for v in mids.values())), "{{N_RP_MID_VERSES}}": str(len(mids)),
            "{{SIGN_CHARS}}": ", ".join("%s U+%04X" % (ch, ord(ch)) for ch in signs)}


def bindings(bk):
    out, texts, counts = [], [], {}
    for src, rel, key, n in BINDING_SOURCES:
        j = json.loads((SP / rel).read_text(encoding="utf-8"))[key]
        items = list(j.items()) if isinstance(j, dict) else list(enumerate(j))
        if len(items) != n or not all(isinstance(t, str) for _, t in items):
            raise SystemExit("REFUSED: %s %s has %d items, not %d strings" % (src, key, len(items), n))
        out.append("From `SP\\%s`, `%s` (%d):" % (rel.replace("/", "\\"), key, n))
        out.append("")
        for k, t in items:
            out.append("- **%s %s %s**: %s" % (src, key, k, t))
            texts.append((src, key, str(k), t))
        out.append("")
        counts[src] = n
    if sum(counts.values()) != 19:
        raise SystemExit("REFUSED: the bindings are not 19")
    return "\n".join(out).rstrip("\n"), texts, counts


def departures(bk, s, e):
    d = json.loads((bk / "rev_web_departures.v1.json").read_text(encoding="utf-8"))
    ent = d["departure_list"]
    if len(ent) != d["count"]:
        raise SystemExit("REFUSED: the departure list's count disagrees with its entries")
    mine = [x for x in ent if s <= tuple(int(n) for n in x["ref"].split(".")[1:]) <= e]
    if not mine:
        txt = "- none in this part (the list holds %d entries: %s)." % (len(ent), ", ".join(x["ref"] for x in ent))
    else:
        txt = "\n".join("- `%s`: %s" % (x["ref"], json.dumps(x, ensure_ascii=False)) for x in mine)
    return txt, ent, mine


def sec7_part(strat, part, s, e):
    items = [x for x in section_lines(strat, "§7") if x.startswith("- ") and names_part(x, part, s, e)]
    return "\n".join("  " + x for x in items) if items else "  - none names a verse of this part", len(items)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, choices=PARTS + ["ALL"], help="ALL renders W1..W10 (--dry-run only)")
    ap.add_argument("--execution", type=int, default=1)
    ap.add_argument("--dry-run", action="store_true", help="render in memory and report; writes nothing")
    ap.add_argument("--template", help="(dry-run only) render from this template instead of BRIEF_W.template.md")
    ap.add_argument("--book-dir", help="the Revelation book directory (default: this file's parent's parent)")
    args = ap.parse_args()
    if args.template and not args.dry_run:
        raise SystemExit("REFUSED: --template is for --dry-run only")
    if args.part == "ALL" and not args.dry_run:
        raise SystemExit("REFUSED: --part ALL is for --dry-run only")
    for part in (PARTS if args.part == "ALL" else [args.part]):
        build(args, part)
    return 0


def build(args, part):
    N = args.execution
    if N < 1:
        raise SystemExit("REFUSED: --execution must be >= 1")
    attempt = ATTEMPT_FMT % part
    tag = "" if N == 1 else "_e%d" % N
    out = SCR / ("lane_" + part + tag)
    plan = json.loads((BK / "strategy_plan_Rev.json").read_text(encoding="utf-8"))
    strat = (BK / "book_strategy_Rev.md").read_text(encoding="utf-8")
    inv = json.loads((BK / "verse_inventory.json").read_text(encoding="utf-8"))
    dinv = json.loads((BK / "rev_device_inventory.json").read_text(encoding="utf-8"))
    last = {int(c): n for c, n in inv["chapters"].items()}
    facts, rng, s, e = part_facts(part, plan, strat, last)
    s3, s5, s6, sec8 = strategy_copies(strat, dinv["attribution"])
    s7, n7 = sec7_part(strat, part, s, e)
    btxt, btexts, bcounts = bindings(BK)
    dtxt, dall, dmine = departures(BK, s, e)
    rows = ["| input | sha256 |", "|---|---|"]
    uses = ["", "How you may use each input:", ""]
    missing = []
    for rel, use, what in PINS:
        p = (SP / rel).resolve()
        win = "SP\\" + rel.replace("/", "\\")
        try:   # opened by its exact path; no existence check (E-19)
            digest = sha(p.read_bytes())
        except FileNotFoundError:
            missing.append(rel)
            digest = "MISSING"
        rows.append("| `%s` | `%s` |" % (win, digest))
        uses.append("- `%s`: %s. %s." % (win, use, what[0].upper() + what[1:]))
    if missing and not args.dry_run:
        raise SystemExit("REFUSED: pinned inputs missing: %s" % ", ".join(missing))
    eff = worker_block(M8)
    tpl = Path(args.template or (HERE / "BRIEF_W.template.md")).read_text(encoding="utf-8")
    verbatim = {"{{SECTION3_ATTR}}": s3, "{{SECTION5_REGISTER}}": s5, "{{SECTION6_TABLE}}": s6, "{{SECTION7_PART}}": s7,
                "{{SECTION8}}": sec8, "{{BINDINGS}}": btxt, "{{DEPARTURES}}": dtxt}
    fill = {"{{SP}}": str(SP), "{{OUT}}": str(out), "{{PINS}}": "\n".join(rows + uses), "{{PART}}": part,
            "{{ATTEMPT}}": attempt, "{{EXECUTION}}": attempt + "#e1", "{{DELIVERABLE}}": part + "_rows.jsonl",
            "{{RANGE}}": rng, "{{PART_FACTS}}": facts, "{{C_SEAMS}}": c_seams(strat, plan),
            "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out}
    fill.update(book_counts(BK))
    body = tpl
    for k, v in fill.items():
        body = body.replace(k, v)
    # E-65 runs on everything except the verbatim blocks copied from Revelation's own pinned files
    scan = body
    for k in verbatim:
        if scan.count(k) != 1:
            raise SystemExit("REFUSED: the template must carry %s exactly once" % k)
        scan = scan.replace(k, " ")
    if OTHER_BOOK.search(scan):
        raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % OTHER_BOOK.search(scan).group(0))
    for k, v in verbatim.items():
        body = body.replace(k, v)
    if "{{" in body:
        raise SystemExit("REFUSED: an unfilled placeholder remains: %s" % sorted(set(re.findall(r"\{\{\w+\}\}", body))))
    e1 = "execution `%s#e1`." % attempt
    if body.count(e1) != 1 or body.count("#e1") != 1:
        raise SystemExit("REFUSED: the brief must name %s#e1 exactly once" % attempt)
    if N > 1:
        prev = "%s#e%d" % (attempt, N - 1)
        recs = [json.loads(x) for x in REC.read_text(encoding="utf-8").splitlines() if x.strip()]
        land = [r for r in recs if lands(r) and prev in (r.get("execution_id"), r.get("amends_execution_id"))]
        why = [v for k, v in STOPS.items() if len(land) == 1 and str(land[0].get("outcome") or "").startswith(k + " ")]
        if len(why) != 1:
            raise SystemExit("REFUSED: %s needs exactly one landing row whose outcome opens with one of: %s"
                             % (prev, ", ".join(STOPS)))
        body = body.replace(e1, "execution `%s#e%d`. This is a relaunch: execution #e%d was %s and landed no "
                                "deliverable, so OUT starts empty and nothing of #e%d's is yours to use."
                            % (attempt, N, N - 1, why[0], N - 1))
    brief = BK / "writer_lanes" / ("BRIEF_%s%s.md" % (part, tag))
    carried = {"departure_lines": [x["ref"] for x in dall if x["disclosure_line"] in body],
               "departures_expected": [x["ref"] for x in dmine],
               "bindings_carried": sum(1 for _, _, _, t in btexts if t in body), "bindings_by_source": bcounts,
               "section7_items": n7, "section3_lines": s3.count("\n") + 1, "section5_lines": s5.count("\n") + 1,
               "section6_lines": s6.count("\n") + 1}
    if args.dry_run:
        pin_rows = [ln for ln in rows[2:]]
        print(json.dumps({"dry_run": True, "writes": "nothing", "part": part, "range": rng,
                          "rendered_sha256": sha(body.encode("utf-8")), "rendered_bytes": len(body.encode("utf-8")),
                          "unfilled_placeholders": body.count("{{"), "other_book": None,
                          "pins": len(PINS), "missing_pins": missing, "carried": carried,
                          "pin_digests": {r.split("`")[1]: r.split("`")[3] for r in pin_rows}},
                         ensure_ascii=False, indent=1))
        return 0
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    run = lambda *a: subprocess.run([sys.executable, "-B", *a], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env)
    g = run("campaign/_inflight_pin_guard.py", "--book", "Rev", "--target", "Rev/writer_lanes/" + brief.name)
    if json.loads(g.stdout).get("verdict") != "CLEAR":
        raise SystemExit("REFUSED: the pin guard is not CLEAR on %s" % brief.name)
    write_once(brief, body.encode("utf-8"))
    bsha = sha(brief.read_bytes())
    msg = MESSAGE.format(ledger=str(LEDGER), brief=str(brief), sha=bsha, work=WORK, efficiency=eff, out=str(out),
                         model_line=MODEL_LINE)
    mfile = BK / "writer_lanes" / ("launch_message_%s%s.txt" % (part, tag))
    write_once(mfile, msg.encode("utf-8"))
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "Rev", "--message", str(mfile))
    print(json.dumps({"part": part, "attempt": attempt, "execution": N, "range": rng, "brief": brief.name,
                      "brief_sha256": bsha, "pins": len(PINS), "message": mfile.name,
                      "message_sha256": sha(mfile.read_bytes()), "writer_out_to_create": str(out), "carried": carried,
                      "brief_pin_check": json.loads(pc.stdout)["verdict"],
                      "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
