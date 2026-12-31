#!/usr/bin/env python3
"""CHECKER for a book's scholar record (close-gate item 20). Book-agnostic: every book-specific value is in the
parameter file the generator also reads.

Item 20 asks that the checker pass on four things: every landed packet represented, every high-severity finding
present, every cross-lane disagreement surfaced, nothing asserted that is not in a packet. Each is a separate test
here, enumerated from the landed files by this script and not taken from the generator's own bookkeeping. Added:
every routed open question present as open, with the count measured; byte-identical regeneration.

"Nothing asserted that is not in a packet" is tested three ways, none of which reads the prose and judges it:
  (a) regeneration: the generator is re-run in memory and its bytes compared with the document on disk;
  (b) quotation trace: every quoted line must equal some string of a landed or pinned file after the printed
      substitution table is applied to it, under the entry numbering that file was written in;
  (c) frame trace: every other line of the body must be an instance of a template the document itself prints.

The generator module is imported for its digest-checked loader, its substitution function, its reference formatter
and the two small formatters of a check's verdict. Those are shared on purpose and disclosed in the check record.

Usage: python -B check_scholar_record.py [--params FILE] [--book-root DIR] [--out-root DIR] [--check]
  --check  write nothing; recompute and compare with the check record on disk (exit 1 on a difference or FAIL)
"""
import hashlib
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SECTIONS = ["What made this book difficult", "How the division was examined, and what that does and does not establish", "The disputes", "What changed",
            "Disputes that concern more than one passage", "What remains open", "Provenance", "Licence and attribution", "Private terms replaced", "The apparatus's own words"]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def leaves(v):
    if isinstance(v, str):
        if v.strip():
            yield v
    elif isinstance(v, dict):
        for k in v:
            yield from leaves(v[k])
    elif isinstance(v, list):
        for x in v:
            yield from leaves(x)


def instance_test(t):
    """is a line an instance of this template? Its fixed pieces are sought in order first, so the pattern runs on few lines."""
    pieces = re.split(r"%[ds]", t)
    rx = re.compile(re.escape(t).replace("%d", r"\d+").replace("%s", r".*"))

    def test(line):
        if not line.startswith(pieces[0]) or not line.endswith(pieces[-1]):
            return False
        at = 0
        for p in pieces:
            at = line.find(p, at)
            if at < 0:
                return False
            at += len(p)
        return bool(rx.fullmatch(line))
    return test


def run(gen, P, params_sha, book_root, out_root):
    X = P["expected"]
    doc_bytes = (Path(out_root) / "scholar_record" / P["book"]["doc_name"]).read_bytes()
    text = doc_bytes.decode("utf-8")
    checks = []

    def check(name, passed, **detail):
        checks.append({"check": name, "passed": bool(passed), "detail": detail})

    # ---- regeneration
    b1, _ = gen.build(P, book_root)
    b2, _ = gen.build(P, book_root)
    check("regeneration_is_byte_identical", sha(b1) == sha(doc_bytes) == sha(b2), on_disk=sha(doc_bytes), rebuilt_first=sha(b1), rebuilt_second=sha(b2), bytes=len(doc_bytes))
    check("lf_line_endings_only", b"\r" not in doc_bytes, carriage_returns=doc_bytes.count(b"\r"))

    heads = re.findall(r"^## (\d+)\. (.+)$", text, re.M)
    check("sections_present_in_order", heads == [(str(i), s) for i, s in enumerate(SECTIONS, 1)], found=[h for _n, h in heads])

    def section(n):
        m = re.search(r"^## %d\. .+$" % n, text, re.M)
        m2 = re.search(r"^## %d\. .+$" % (n + 1), text, re.M)
        return text[m.start():m2.start() if m2 else len(text)]

    body = text[:re.search(r"^## 7\. ", text, re.M).start()]
    through8 = text[:re.search(r"^## 9\. ", text, re.M).start()]

    # ---- own enumeration of the landed files
    inp = gen.Inputs(P, book_root)
    refs = gen.Refs(inp)
    cl = gen.Cleaner(inp, refs)
    span = re.compile(P["span_pattern"])
    pos = lambda s: tuple(int(x) for x in span.fullmatch(s).groups())
    final = {r["decision_id"]: pos(r["span"]) for r in inp.rows}
    ref_of = {r["decision_id"]: refs.full(r["span"]) for r in inp.rows}
    touching = lambda p: {k for k, f in final.items() if f[:2] <= p[2:] and p[:2] <= f[2:]}
    drafted = {}
    for rel in P["numberings"]["drafted"]:
        for l in inp.raw[rel].decode("utf-8").splitlines():
            if l.strip():
                r = json.loads(l)
                drafted[r["decision_id"]] = pos(r["span"])
    raw = {e["rel"]: json.loads(inp.raw[e["rel"]].decode("utf-8")) for e in inp.outputs if e["quoted"] and e["rel"].endswith(".json")}
    kinds = Counter(e["kind"] for e in inp.outputs)
    lens = {rel: d for rel, d in raw.items() if re.fullmatch(P["reading_pattern"], rel)}
    finds, by_row, rep = {}, defaultdict(lambda: defaultdict(list)), defaultdict(set)
    for rel, d in lens.items():
        lane = re.fullmatch(P["reading_pattern"], rel).group(1)
        rep[lane] |= {c["row_id"] for c in d["rows_checked"]}
        for f in d["findings"]:
            finds[f["id"]] = (lane, f, rel)
            by_row[f["row_id"]][lane].append(f)

    check("landed_list_is_whole", sum(e["in_manifest"] for e in inp.outputs) == len(inp.manifest["outputs"]) == X["manifest_outputs"] and len(inp.manifest["not_matching"]) == X["manifest_outputs_missing"],
          listed=len(inp.manifest["outputs"]), expected=X["manifest_outputs"], listed_but_missing=len(inp.manifest["not_matching"]), by_kind={k: kinds[k] for k in sorted(kinds)})
    check("both_first_readings_cover_every_drafted_passage", all(rep[l] == set(drafted) for l in P["readings"]) and len(drafted) == X["drafted_units"] and len(lens) == X["readings_reports"],
          drafted=len(drafted), covered={P["readings"][l]: len(rep[l]) for l in sorted(rep)}, reports=len(lens))

    # ---- entries of section 3
    entries = {}
    for blk in re.split(r"(?m)^(?=### )", section(3))[1:]:
        entries[blk.split("\n", 1)[0]] = blk
    entry_of = {}
    for rid, ref in ref_of.items():
        hit = [h for h in entries if h.startswith("### " + ref + " — ")]
        if len(hit) == 1:
            entry_of[rid] = hit[0]
    mq = re.search(r"change from the adjudication of the whole book: (.*)\.\n", section(3))
    quiet = set() if not mq or mq.group(1) == "none" else set(mq.group(1).split("; "))
    once = all((rid in entry_of) != (ref_of[rid] in quiet) for rid in ref_of)
    check("every_unit_placed_exactly_once", once and len(entry_of) + len(quiet) == len(final) == X["units"], units=len(final), dispute_entries=len(entry_of), quiet=len(quiet))

    # what was raised, by this script's own count
    raised = set()
    for lane, f, _rel in finds.values():
        raised |= touching(drafted[f["row_id"]])
    own, own_placed = [], 0
    for rel, d in raw.items():
        m = re.fullmatch(P["adjudication_pattern"], rel)
        if m:
            nm = inp.maps[inp.numbering_of(rel)]
            for r in d["rulings"]:
                if r["finding_id"] not in finds:
                    own.append((rel, r))
                    ids = {c["row_id"] for c in d["corrections_in_order"] + d["fixup_orders"] if r["finding_id"] in c["from_findings"]}
                    if not ids:
                        t = json.dumps([r["reason"], next((x for x in d["for_fable_end_review"] if x["finding_id"] == r["finding_id"]), None)], ensure_ascii=False)
                        ids = {x for x in re.findall(P["row_id_pattern"], re.sub(P["adjudicator_finding_pattern"], "", t)) if x in nm}
                    own_placed += bool(ids)
                    for x in ids:
                        raised |= touching(pos(nm[x]["span"]))
        for c in d.get("row_changes_requested", []) or []:
            raised.add(c["row_id"])
        for s in d.get("seams_re_ruled", []) or []:
            for v in s["seam"].split("/"):
                c1, v1 = [int(x) for x in v.split(":")]
                raised |= touching((c1, v1, c1, v1))
    check("every_raised_passage_has_an_entry", raised == set(entry_of), raised=len(raised), entries=len(entry_of),
          missing=sorted(ref_of[x] for x in raised - set(entry_of)), unexpected=sorted(ref_of[x] for x in set(entry_of) - raised))

    # ---- item 20: every landed packet represented
    prov = section(7)
    missing = [e["rel"] for e in inp.outputs if not re.search(r"(?m)^\| %s \| .* \| %s \| " % (re.escape(e["rel"]), e["sha256"]), prov)]
    quote_lines = [l[2:] for l in through8.split("\n") if l.startswith("> ")]
    quote_set = set(quote_lines)
    S, unquoted = set(), []
    for e in inp.outputs:
        if not e["quoted"]:
            continue
        rel, ctx = e["rel"], inp.numbering_of(e["rel"])
        if rel in raw:
            mine = {cl.clean(x, ctx) for x in leaves(raw[rel])}
        else:
            mine = {cl.clean(l, ctx) for l in inp.raw[rel].decode("utf-8").split("\n") if l.strip()}
        S |= mine
        if not (mine & quote_set):
            unquoted.append(rel)
    lost = [x["listed_path"] for x in inp.manifest["not_matching"] if "| %s | %s |" % (x["listed_path"], x["sha256"]) not in prov]
    check("every_landed_packet_represented", not missing and not unquoted and not lost, files=len(inp.outputs), named_in_provenance=len(inp.outputs) - len(missing), missing=missing,
          quoted_kinds=sum(1 for e in inp.outputs if e["quoted"]), quoted_kind_but_no_line_quoted=unquoted, listed_but_missing_files_not_named=lost,
          note="programs, instructions, builder reports and working files are represented by name, digest and reason, not by content; closing messages by name and listed digest only")

    # ---- every finding of every first reading: its evidence, its proposed change and every ruling on it, in the right entry
    bad, hi_missing, pairs_checked = [], [], 0
    for fid, (lane, f, rel) in sorted(finds.items()):
        want = ["> " + cl.clean(x, "drafted") for x in leaves(f["evidence"])]
        for r2, d in raw.items():
            if re.fullmatch(P["adjudication_pattern"], r2):
                want += ["> " + cl.clean(r["reason"], inp.numbering_of(r2)) for r in d["rulings"] if r["finding_id"] == fid]
        if f.get("no_correction_reason"):
            want.append("> " + cl.clean(f["no_correction_reason"], "drafted"))
        for k in ("old", "new"):
            v = (f.get("exact_correction") or {}).get(k)
            if isinstance(v, str) and v.strip():
                want.append("> " + cl.clean(v, "drafted"))
        for rid in touching(drafted[f["row_id"]]):
            pairs_checked += 1
            have = set(entries[entry_of[rid]].split("\n")) if rid in entry_of else set()
            if any(w not in have and w != "> " for w in want):
                bad.append(fid)
                if f["kind"] == P["high_grade"]:
                    hi_missing.append(fid)
            if f["kind"] == P["high_grade"] and (rid not in entry_of or not entry_of[rid].endswith("highest grade: " + P["grades"][P["high_grade"]]["name"])):
                hi_missing.append(fid)
    check("every_first_reading_finding_present_with_its_rulings", not bad and len(finds) == X["first_reading_findings"], findings=len(finds), expected=X["first_reading_findings"], placements_checked=pairs_checked, incomplete=sorted(set(bad)))

    # ---- item 20: every high-severity finding present
    nhigh = sum(1 for _l, f, _r in finds.values() if f["kind"] == P["high_grade"])
    s5 = set(section(5).split("\n"))
    block, block_missing = 0, []
    for rel, d in raw.items():
        for x in d.get("defects", []) or []:
            if str(x.get("severity") or P["high_severity_prefix"]).startswith(P["high_severity_prefix"]):  # ungraded defects are held to the same test
                block += 1
                if any("> " + cl.clean(y, inp.numbering_of(rel)) not in s5 for y in leaves(x.get("what") or x.get("finding"))):
                    block_missing.append("%s %s" % (rel, x.get("id")))
    check("every_high_severity_finding_present", not hi_missing and not block_missing and nhigh == X["high_grade_findings"], highest_grade_findings_of_the_first_readings=nhigh, expected=X["high_grade_findings"],
          missing=sorted(set(hi_missing)), blocking_or_ungraded_findings_of_the_plan_lexical_and_tool_checks=block, missing_of_those=block_missing,
          rule="this book's reports carry no field named severity for the division; the highest grade its first readings could give is %s, and the checks of plan, lexical layer and tools grade by a severity word or not at all" % P["high_grade"])

    # ---- the adjudicator's own points
    own_bad = []
    for rel, r in own:
        if "> " + cl.clean(r["reason"], inp.numbering_of(rel)) not in section(3).split("\n"):
            own_bad.append(r["finding_id"])
    check("every_point_the_adjudicator_raised_present", not own_bad, points=len(own), placed_under_a_passage=own_placed, missing=own_bad)

    # ---- item 20: every cross-lane disagreement surfaced
    la, lb = sorted(P["readings"])
    rank = lambda fs: max([P["grades"][f["kind"]]["rank"] for f in fs] or [0])
    want_kind = defaultdict(set)
    for did in drafted:
        fa, fb = by_row[did][la], by_row[did][lb]
        k = set()
        if rank(fa) != rank(fb):
            k.add("their highest grades differ")
        if {f["field"] for f in fa} != {f["field"] for f in fb}:
            k.add("one raised a point on a part of the entry that the other passed over")
        ca, cb = defaultdict(list), defaultdict(list)
        for fs, c in ((fa, ca), (fb, cb)):
            for f in fs:
                if f.get("exact_correction"):
                    c[f["exact_correction"]["field"]].append(json.dumps([f["exact_correction"]["old"], f["exact_correction"]["new"]], ensure_ascii=False))
        if any(set(ca[x]) != set(cb[x]) for x in set(ca) & set(cb)):
            k.add("both proposed to correct the same part of the entry, in different words")
        if k:
            for rid in touching(drafted[did]):
                want_kind[rid] |= k
    got_kind = {}
    for rid, h in entry_of.items():
        m = re.search(r"\*\*The first readings differed here\*\* \((.*)\)\.", entries[h])
        if m:
            got_kind[rid] = set(m.group(1).split("; "))
    wrong = sorted(ref_of[r] for r in set(want_kind) | set(got_kind) if want_kind.get(r, set()) != got_kind.get(r, set()))
    ta = defaultdict(dict)
    for rel, d in lens.items():
        lane, part = re.fullmatch(P["reading_pattern"], rel).groups()
        for a in d["target_answers"]:
            ta[(part, a["target"])][lane] = a["follows_disposition"]
    tsplit = [k for k, v in ta.items() if len(set(v.values())) > 1 or len(v) < 2]
    tmiss = [k for k in tsplit if sum(1 for l in s5 if l.startswith("**The first readings differed on whether the draft follows the plan at %s**" % cl.clean(k[1]))) < 1]
    n_t = sum(1 for l in section(5).split("\n") if l.startswith("**The first readings differed on whether the draft follows the plan"))
    pdiff, pmiss = [], []
    for name, a, b in P["check_pairs"]:
        if gen.verdict_text(raw[a]) != gen.verdict_text(raw[b]):
            pdiff.append(name)
            if gen.pair_line(lambda s: s, cl, name, raw[a], raw[b]) not in s5:
                pmiss.append(name)
    check("every_cross_reading_disagreement_surfaced", not wrong and not tmiss and n_t == len(tsplit) and not pmiss, units_where_the_first_readings_differ=len(want_kind), marked_in_document=len(got_kind), marked_wrongly_or_not_at_all=wrong,
          by_kind={k: sum(1 for v in want_kind.values() if k in v) for k in sorted({x for v in want_kind.values() for x in v})},
          scrutiny_passages_answered_differently=len(tsplit), of=len(ta), scrutiny_missing=[list(k) for k in tmiss], check_pairs_with_different_verdicts=pdiff, check_pairs_missing=pmiss)
    over, over_missing = 0, []
    for rel, d in raw.items():
        for c in d.get("row_changes_requested", []) or []:
            over += 1
            h = entries.get(entry_of.get(c["row_id"]), "")
            if any("\n> " + cl.clean(c[k], inp.numbering_of(rel)) + "\n" not in h for k in ("old", "new")):
                over_missing.append("%s %s" % (rel, c["row_id"]))
        for s in d.get("seams_re_ruled", []) or []:
            over += 1
            ends = [tuple(int(x) for x in v.split(":")) for v in s["seam"].split("/")]
            for rid in set().union(*(touching(e + e) for e in ends)):  # the unit on each side of the seam must carry the ruling
                h = entries.get(entry_of.get(rid), "")
                if ("\nThe adjudication of the whole book ruled on the seam %s:\n" % s["seam"]) not in h or "> " + cl.clean(s["ruling"]) not in h.split("\n"):
                    over_missing.append("%s %s" % (rel, s["seam"]))
    check("every_change_the_whole_book_ruling_made_to_a_stretch_ruling_present", not over_missing, changes_and_seams=over, missing=over_missing)

    lacking = [h for rid, h in sorted(entry_of.items()) if any(x not in entries[h] for x in ["**Evidence on each side.**", "**Resolution.**"] + [P["readings"][l] + " raised " for l in P["readings"]])]
    check("every_dispute_entry_has_evidence_on_each_side_and_a_resolution", not lacking, entries=len(entry_of), lacking=lacking)

    # ---- the open questions
    s6 = section(6)
    opened = [it for it in inp.routed if it["status"] == X["open_status"]]
    settled = [it for it in inp.routed if it["status"] != X["open_status"]]
    oq = [b for b in re.split(r"(?m)^(?=### )", s6)[1:] if b.startswith("### Open question ")]
    badq = []

    def ctx_of(it):
        p = (it.get("source") or {}).get("path") or ""
        pre = P["book"]["code"] + "/"
        return inp.numbering_of(p[len(pre):] if p.startswith(pre) else p)
    for n, it in enumerate(opened, 1):
        blk = oq[n - 1] if n <= len(oq) else ""
        have = blk.split("\n")
        if not blk.startswith("### Open question %d\n" % n) or "Status: open." not in have or any("> " + cl.clean(x, ctx_of(it)) not in have for x in leaves([it["what"], it["why"]])) or not re.search(r"(?m)^\| open %d \| %s \| " % (n, re.escape(it["id"])), prov):
            badq.append(it["id"])
    set_bad = [it["id"] for it in settled if "> " + cl.clean(it["what"], ctx_of(it)) not in s6.split("\n")]
    check("open_questions_present_as_open", len(opened) == X["routed_open"] == len(oq) and len(inp.routed) == X["routed_total"] and len(settled) == X["routed_settled"] and not badq and not set_bad
          and ("%d questions are carried open." % len(opened)) in s6 and len(re.findall(r"(?m)^Status: open\.$", s6)) == len(opened),
          routed=len(inp.routed), open_in_routed_file=len(opened), open_in_document=len(oq), settled_by_a_later_ruling=len(settled), by_status=dict(sorted(Counter(it["status"] for it in inp.routed).items())), not_fully_rendered=badq + set_bad)

    # ---- nothing asserted that is not in a packet
    final_ctx = lambda v: {cl.clean(x) for x in leaves(v)}
    pa = P["paths"]
    for v in (inp.rows, inp.rows_manifest, inp.marks, inp.inventory, inp.manifest["not_matching"], inp.audit):
        S |= final_ctx(v)
    for it in inp.routed:
        c = ctx_of(it)
        S |= {cl.clean(x, c) for x in leaves([it["what"], it["why"]])}
        for k in ("later_ruling", "settled_by", "earlier"):
            v = it.get(k)
            if v:
                S |= {cl.clean(x, inp.numbering_of(v["path"].split("/", 1)[-1])) for x in leaves(v)}
    S |= {cl.clean(l) for l in inp.text(pa["plan"]).split("\n") if l.strip()}
    S.add("(nothing)")
    untraced = [x for x in quote_lines if x not in S]
    check("every_quoted_line_traces_to_a_landed_or_pinned_string", not untraced, quoted_lines=len(quote_lines), distinct=len(quote_set), untraced=len(untraced), first_untraced=[u[:160] for u in untraced[:5]],
          emptied_by_the_substitutions=sum(1 for x in quote_lines if x == "(nothing)"))
    tmpl = [l[2:] for l in section(10).split("\n") if l.startswith("- ")] + [l[2:] for l in section(10).split("\n") if l.startswith("- - ")]
    tset = set(tmpl)
    tests = [instance_test(t) for t in tmpl if "%" in t and t.replace("%s", "").replace("%d", "").strip(" -.:;()") != ""]
    frame = [l for l in through8.split("\n") if l and not l.startswith("> ") and not l.startswith("|")]
    off = [l for l in sorted(set(frame)) if l not in tset and not any(t(l) for t in tests)]
    table_in_body = sum(1 for l in body.split("\n") if l.startswith("|"))
    check("every_other_line_is_an_instance_of_a_printed_template", not off and table_in_body == 0, frame_lines=len(frame), templates_printed=len(tmpl), off_template=len(off), first_off=[u[:160] for u in off[:5]], table_lines_in_body=table_in_body)

    # ---- vocabulary
    prose = "\n".join(x for d in raw.values() for x in leaves(d))
    vocab, total = [], 0
    for v in P["vocabulary"]:
        hits = [m.group(0) for m in re.finditer(v["pattern"], body)]
        total += len(hits)
        vocab.append({"pattern": v["pattern"], "class": v["class"], "hits_in_body": len(hits), "first": [h[:40] for h in hits[:3]], "positive_control_hits_in_landed_prose": sum(1 for _ in re.finditer(v["pattern"], prose))})
    dead = [v["pattern"] for v in vocab if v["positive_control_hits_in_landed_prose"] == 0]
    check("body_is_free_of_campaign_vocabulary", total == 0, body_chars=len(body), patterns=len(vocab), hits=total, dead_patterns=dead, by_pattern=vocab)

    # ---- the two disclosure tables and the licence section
    sub_rows = [l for l in section(9).split("\n") if l.startswith("| `")]
    check("substitution_table_and_template_list_present", len(sub_rows) == len(cl.table) and len(tmpl) > 0, substitution_rows=len(sub_rows), substitutions_in_generator=len(cl.table), templates=len(tmpl))
    s8, lic = section(8), P["licence"]
    unsupported = [rel for _t, rel, must in lic["terms"] if must not in inp.raw[rel].decode("utf-8")]
    lrx = re.compile(r"(?i)licen[cs]e|public domain|creative commons|\bCC BY\b|copyright")
    silent = {x: len(lrx.findall(inp.raw[x].decode("utf-8"))) for x in lic["silent_files"]}
    q8 = sum(1 for l in s8.split("\n") if l.startswith("> "))
    check("licence_and_attribution_present_and_in_the_books_own_files", not unsupported and all(t in s8 for t, _r, _m in lic["terms"]) and all(x in s8 for x in lic["limits"]) and q8 >= len(lic["quote_json"]) + len(lic["quote_lines"]) and not any(silent.values()),
          terms=len(lic["terms"]), terms_not_found_in_the_file_they_rest_on=unsupported, quoted_source_lines=q8, licence_words_in_the_text_files=silent)

    # ---- informational, not gating: Greek runs against the witnesses
    wit = "\n".join(inp.raw[x].decode("utf-8") for x in lic["silent_files"])
    runs = {m.group(0).strip() for x in quote_lines for m in re.finditer(r"[Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿ ’,·;.]*[Ͱ-Ͽἀ-῿’]", x) if len(m.group(0)) >= 12}
    found = sum(1 for r in runs if r in wit)
    info = {"what": "distinct runs of Greek script (12 characters or more) inside quoted lines, tested as exact substrings of the witness files", "runs": len(runs), "found_exactly": found, "not_found_exactly": len(runs) - found,
            "reading": "NOT a gate. A run not found exactly may be a lemma, a formula's gloss, an elided citation or two slices joined; this count does not say any quotation is wrong or right."}

    failed = [c["check"] for c in checks if not c["passed"]]
    return {
        "schema": P["book"]["check_schema"], "book": P["book"]["code"],
        "document": {"name": P["book"]["doc_name"], "sha256": sha(doc_bytes), "bytes": len(doc_bytes), "lines": doc_bytes.count(b"\n")},
        "generator": {"name": "gen_scholar_record.py", "sha256": sha((HERE / "gen_scholar_record.py").read_bytes())},
        "checker": {"name": "check_scholar_record.py", "sha256": sha(Path(__file__).resolve().read_bytes())},
        "params": {"name": "book_params.v1.json", "sha256": params_sha},
        "tier": "MEASURED by this script on the pinned and landed bytes; the landed files themselves are what their readers REPORTED",
        "checks": checks, "checks_total": len(checks), "checks_passed": len(checks) - len(failed), "FAILED": failed, "VERDICT": "PASS" if not failed else "FAIL",
        "informational": {"greek_script_runs": info, "entry_numbers_outside_the_set": {"%s %s" % k: v for k, v in sorted(cl.unknown.items())}},
        "shared_with_the_generator": ["the digest-checked loader (Inputs)", "the substitution function (Cleaner.clean)", "the reference formatter (Refs)", "verdict_text and pair_line"],
        "what_a_pass_does_not_establish": [
            "It does not establish that any reader's sentence is true of the book. The checker traces sentences to files; it reads no Greek and weighs no boundary.",
            "It does not establish independence. Every reading at every stage names one provider's model family, so agreement between readings is one voice.",
            "The frame test proves that a line is an instance of a printed template; a value inserted into a template is not itself traced, except where another check recomputes it.",
            "The vocabulary test bans the classes listed here. A private term of a class not listed would pass; the list was measured, not proven complete.",
            "A vocabulary pattern listed under dead_patterns never occurs in this book's landed prose, so its zero in the body shows nothing.",
            "The substitution function is shared with the generator, so a substitution that distorts a sentence distorts it identically in the trace test.",
            "The files listed as landed whose bytes cannot be found are represented by name, digest and the list's own second-hand account only.",
            "The licence terms are those the book's own files state; this build did not open the distributions' licence files.",
            "The audit the record reports is a script's transcription of rulings; a PASS here is not a further review of the division."]}


def main():
    spec = importlib.util.spec_from_file_location("gen_scholar_record", str(HERE / "gen_scholar_record.py"))
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    a = gen.arguments("scholar record checker")
    P, params_sha = gen.load_params(a.params)
    rec = run(gen, P, params_sha, a.book_root, a.out_root)
    b = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    target = Path(a.out_root) / "scholar_record" / P["book"]["check_name"]
    if a.check:
        same = target.read_bytes() == b
        print("%s: %s; record on disk %s; %d/%d checks" % (rec["VERDICT"], "FAILED " + ", ".join(rec["FAILED"]) if rec["FAILED"] else "no failure", "IDENTICAL" if same else "DIFFERS", rec["checks_passed"], rec["checks_total"]))
        return 0 if (same and rec["VERDICT"] == "PASS") else 1
    target.write_bytes(b)
    print("%s %d/%d FAILED=%s record sha256 %s" % (rec["VERDICT"], rec["checks_passed"], rec["checks_total"], rec["FAILED"], sha(b)))
    return 0 if rec["VERDICT"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
