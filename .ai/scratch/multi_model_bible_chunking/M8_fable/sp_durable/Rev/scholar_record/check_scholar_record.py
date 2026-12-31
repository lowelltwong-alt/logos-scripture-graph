#!/usr/bin/env python3
"""CHECKER for a book's scholar record (close-gate item 20, OW-17). Book-agnostic; ported in form from the Daniel
checker. Every book-specific value comes from the parameter file.

Item 20 asks that the checker pass on four things: every landed packet represented, every high-severity finding
present, every cross-lane disagreement surfaced, nothing asserted that is not in a packet. Each is a separate test
here, enumerated from the landed files by this script and not taken from the generator's own bookkeeping. The
build adds: every finding and the ruling on it present; every tested boundary with both cases; the open questions
present as open, with their count; the licence lines checked against the book's own files; byte-identical
regeneration.

"Nothing asserted that is not in a packet" is tested three ways, none of which reads the prose and judges it:
  (a) regeneration: the generator is re-run in memory twice and its bytes compared with the document on disk;
  (b) quotation trace: every quoted line must equal some string of a landed or pinned file after the printed
      substitution table is applied to it;
  (c) frame trace: every other line of the body must be an instance of a template the document itself prints.

The generator module is imported for its digest-checked loader, its substitution function, its reference and
placement helpers and its disagreement line formatter. Those are shared on purpose and disclosed in the record.

Usage: python -B check_scholar_record.py [--params FILE] [--book-root DIR] [--out-root DIR] [--check]
  --check  write nothing; recompute and compare with the check record on disk (exit 1 on a difference or FAIL)
"""
import argparse
import hashlib
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
EXPECTED_SECTIONS = ["What made this book difficult", "How the division was examined, and what that does and does not establish",
                     "The disputes", "What changed", "The whole-book readings, questions and audit",
                     "What remains open", "Provenance", "Licence and attribution", "Private terms replaced",
                     "The apparatus's own words"]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def template_regex(t):
    return re.compile(re.escape(t).replace("%d", r"\d+").replace("%s", r".*"), re.S)


def run(params, book_root, out_root):
    spec = importlib.util.spec_from_file_location("gen_scholar_record", str(HERE / "gen_scholar_record.py"))
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    inp = gen.Inputs(params, book_root)
    P = inp.P
    doc_bytes = (Path(out_root) / "scholar_record" / P["doc_name"]).read_bytes()
    text = doc_bytes.decode("utf-8")
    checks = []

    def check(name, passed, **detail):
        checks.append({"check": name, "passed": bool(passed), "detail": detail})

    # ---- regeneration
    b1, _ = gen.build(params, book_root)
    b2, _ = gen.build(params, book_root)
    check("regeneration_is_byte_identical", sha(b1) == sha(doc_bytes) and sha(b1) == sha(b2),
          on_disk=sha(doc_bytes), rebuilt_first=sha(b1), rebuilt_second=sha(b2), bytes=len(doc_bytes))
    check("lf_line_endings_only", b"\r" not in doc_bytes, carriage_returns=doc_bytes.count(b"\r"))

    # ---- sections
    heads = re.findall(r"^## (\d+)\. (.+)$", text, re.M)
    check("sections_present_in_order", [h for _n, h in heads] == EXPECTED_SECTIONS and [int(n) for n, _h in heads] == list(range(1, len(heads) + 1)),
          found=[h for _n, h in heads])
    m_prov = re.search(r"^## (\d+)\. Provenance$", text, re.M)
    if not m_prov:
        raise SystemExit("no provenance heading: the vocabulary test has no defined scope")
    body = text[:m_prov.start()]

    def section(n):
        m = re.search(r"^## %d\. .+$" % n, text, re.M)
        m2 = re.search(r"^## %d\. .+$" % (n + 1), text, re.M)
        return text[m.start():m2.start() if m2 else len(text)]

    cl = gen.Cleaner(inp)
    rank = P["grade_rank"]

    # ---- own enumeration of the readings
    finds = []  # (lane, f, ns, placed)
    reviewed = defaultdict(set)
    counts = Counter()
    for e in inp.outputs:
        counts["kind:" + e["kind"]] += 1
    for rel in sorted(inp.landed):
        if gen.classify(P, rel) != "reading":
            continue
        d = inp.landed[rel]
        lane, _part = gen.lens_of(P, rel)
        ns = inp.ns_of(rel, d)
        for rid in d.get("rows_reviewed", []) or []:
            reviewed[lane].update(gen.place_id(inp, ns, rid))
        for f in d.get("findings", []) or []:
            counts["findings"] += 1
            counts["findings:" + str(f.get(P["grade_field"]))] += 1
            finds.append((lane, f, ns, gen.place_id(inp, ns, f.get("row_id"))))
    rulings = [(rel, inp.landed[rel]) for rel in sorted(inp.landed) if gen.classify(P, rel) == "ruling"] + inp.extra
    ruled = defaultdict(list)
    layer, boundary = [], []
    for rel, d in rulings:
        ns = inp.ns_of(rel, d)
        for it in d.get("rulings", []) or []:
            ruled[it.get("finding_id")].append((it, ns))
            counts["rulings"] += 1
        for it in d.get("layer_rulings", []) or []:
            layer.append((it, ns, gen.place_id(inp, ns, it.get("row_id"))))
        for it in d.get("boundary_rulings", []) or []:
            pl = []
            for x in it.get("rows", []) or []:
                pl += [r for r in gen.place_id(inp, ns, x) if r not in pl]
            boundary.append((it, ns, pl))
    raised = set()
    for _l, _f, _ns, pl in finds:
        raised.update(pl)
    for _it, _ns, pl in layer + boundary:
        raised.update(pl)
    open_at = defaultdict(list)
    open_unplaced = 0
    for i, it in enumerate(inp.routed, 1):
        m = re.fullmatch(r"(\d+):(\d+)(?:\s*[-/–]\s*(?:(\d+):)?(\d+))?", str(it.get("verses") or "").strip())
        pl = gen.place(inp, "%s.%s.%s-%s.%s.%s" % (P["osis"], m.group(1), m.group(2), P["osis"], m.group(3) or m.group(1), m.group(4) or m.group(2))) if m else []
        open_unplaced += not pl
        for rid in pl:
            open_at[rid].append(i)
    raised.update(open_at)

    # ---- entries of section 3
    s3 = section(3)
    entries = {}
    for blk in re.split(r"(?m)^(?=### )", s3)[1:]:
        entries[blk.split("\n", 1)[0]] = blk
    ref_of = {r["decision_id"]: gen.full_ref(P, r["span"]) for r in inp.rows}
    entry_of = {}
    for rid, ref in ref_of.items():
        hits = [h for h in entries if h.startswith("### " + ref + " — ")]
        if len(hits) == 1:
            entry_of[rid] = hits[0]
    lines_of = {rid: set(entries[h].split("\n")) for rid, h in entry_of.items()}
    quiet_blk = [entries[h] for h in entries if h.startswith("### Passages on which")]
    quiet_refs = set()
    if quiet_blk:
        mq = re.search(r"names them: (.*)\.\n", quiet_blk[0])
        quiet_refs = set(mq.group(1).split("; ")) - {"none"} if mq else set()
    placed_once = all((rid in entry_of) != (ref_of[rid] in quiet_refs) for rid in ref_of)
    check("every_unit_placed_exactly_once", placed_once and len(entry_of) + len(quiet_refs) == len(inp.rows),
          units=len(inp.rows), dispute_entries=len(entry_of), quiet=len(quiet_refs))
    check("every_raised_passage_has_an_entry", raised <= set(entry_of), raised=len(raised), entries=len(entry_of),
          missing=sorted(ref_of[x] for x in raised - set(entry_of)))

    # ---- item 20: every landed packet represented
    prov = section(7)
    missing = [e["path"] for e in inp.outputs if ("| %s | " % e["rel"]) not in prov or e["sha256"] not in prov]
    pin_missing = [rel for rel in P["pinned"] if ("| %s | %s |" % (rel, P["pinned"][rel])) not in prov]
    quote_lines = [l[2:] for l in text[:re.search(r"^## 9\. ", text, re.M).start()].split("\n") if l.startswith("> ")]
    quote_set = set(quote_lines)
    S = set()
    unquoted = []
    reps = sorted(inp.reports)
    for rel in reps:
        d = inp.reports[rel]
        ns = inp.ns_of(rel, d)
        own = {cl.clean(x, ns) for x in gen.leaves(d)}
        S |= own
        if not (own & quote_set):
            unquoted.append(rel)
    check("every_landed_packet_represented", not missing and not unquoted and not pin_missing,
          manifest_outputs=len(inp.outputs), named_in_provenance=len(inp.outputs) - len(missing), missing=missing,
          opened_and_quoted=len(inp.landed), further_reports_quoted=len(reps) - len(inp.landed), reports_with_no_line_quoted=unquoted,
          pinned_listed=len(P["pinned"]) - len(pin_missing), pinned_missing=pin_missing,
          by_kind={k[5:]: counts[k] for k in sorted(counts) if k.startswith("kind:")},
          note="files marked not opened (closing messages and preparatory or tooling outputs) are named with the manifest's digest only")

    # ---- item 20: every high-severity finding present (and every finding, with its rulings)
    hi_name = P["grade_name"][str(rank[P["high_grade"]])]
    hi_bad, all_bad, rule_bad, unplaced = [], [], [], []
    n_hi = 0
    for lane, f, ns, pl in finds:
        if not pl:
            unplaced.append(f.get("id"))
            continue
        ev = [cl.clean(x, ns) for x in gen.leaves(f.get("evidence"))]
        ev = [x for x in ev if x]
        high = f.get(P["grade_field"]) == P["high_grade"]
        n_hi += high
        for rid in pl:
            ls = lines_of.get(rid, set())
            if high and (rid not in entry_of or not entry_of[rid].endswith(hi_name) or any(("> " + x) not in ls for x in ev)):
                hi_bad.append("%s @ %s" % (f.get("id"), ref_of[rid]))
            if ev and ("> " + ev[0]) not in ls:
                all_bad.append("%s @ %s" % (f.get("id"), ref_of[rid]))
            for it, rns in ruled.get(f.get("id"), []):
                rr = cl.clean(it.get("reason", ""), rns)
                if rr and ("> " + rr) not in ls:
                    rule_bad.append("%s @ %s" % (f.get("id"), ref_of[rid]))
    check("every_high_severity_finding_present", not hi_bad and not unplaced, high_grade=P["high_grade"],
          findings_of_that_grade=n_hi, missing=hi_bad[:20], missing_count=len(hi_bad), unplaced=unplaced,
          note="high severity is the readers' own higher grade, the one their instructions define as the entry shown wrong; every line of its evidence must stand in the entry of every passage it touches")
    check("every_finding_present_with_its_rulings", not all_bad and not rule_bad, findings=len(finds),
          finding_missing=all_bad[:20], finding_missing_count=len(all_bad), ruling_reason_missing=rule_bad[:20], ruling_reason_missing_count=len(rule_bad),
          findings_with_no_ruling=sorted(f.get("id") for _l, f, _n, _p in finds if f.get("id") not in ruled))

    # ---- item 20: every cross-lane disagreement surfaced
    grade = defaultdict(dict)
    for lane, f, ns, pl in finds:
        for rid in pl:
            k = (lane, gen.fbase(f.get("field")))
            grade[rid][k] = max(grade[rid].get(k, 0), rank.get(f.get(P["grade_field"]), 0))
    pairs, pair_missing, wrong_none = [], [], []
    T = lambda s: s
    for r in inp.rows:
        rid = r["decision_id"]
        mine = []
        for a, b, label in P["lane_pairs"]:
            if rid in reviewed[a] and rid in reviewed[b]:
                for fld in sorted({fl for (l, fl) in grade[rid] if l in (a, b)}):
                    ga, gb = grade[rid].get((a, fld), 0), grade[rid].get((b, fld), 0)
                    if ga != gb:
                        mine.append((label, fld, a, b, ga, gb))
        pairs += [(rid, x) for x in mine]
        for x in mine:
            if gen.pair_line(inp, cl, T, x) not in lines_of.get(rid, set()):
                pair_missing.append("%s: %s" % (ref_of[rid], x[1]))
        if not mine and rid in entry_of and "The paired readings did not disagree on any part of this entry." not in lines_of[rid]:
            wrong_none.append(ref_of[rid])
    layer_missing = []
    for it, ns, pl in layer:
        rr = cl.clean(it.get("reason", ""), ns)
        for rid in pl:
            if rr and ("> " + rr) not in lines_of.get(rid, set()):
                layer_missing.append("%s: %s" % (ref_of[rid], it.get("what")))
    check("every_cross_reading_disagreement_surfaced", not pair_missing and not layer_missing and not wrong_none,
          definition="a finding one reading of a pair gives and the other does not on the same entry and part of it, or the two grade it differently; and every ruling on a claim tested against the word-by-word parsing, including the disagreements of the two language readings",
          pair_disagreements=len(pairs), by_pair=dict(Counter(x[0] for _r, x in pairs)), pair_missing=pair_missing[:20],
          parsing_rulings=len(layer), parsing_rulings_by_kind=dict(Counter(str(it.get("what")) for it, _n, _p in layer)),
          parsing_rulings_missing=layer_missing[:20], entries_wrongly_marked_without_disagreement=wrong_none)

    # ---- tested boundaries carry both cases
    b_bad = []
    for it, ns, pl in boundary:
        want = [cl.clean(x, ns) for x in gen.leaves([it.get("case_for"), it.get("case_against")])]
        for rid in pl:
            if any(w and ("> " + w) not in lines_of.get(rid, set()) for w in want):
                b_bad.append("%s %s" % (ref_of[rid], it.get("boundary")))
    check("every_tested_boundary_carries_both_cases", not b_bad, boundaries=len(boundary), missing=b_bad)

    # ---- the open questions
    s6 = section(6)
    oq = [b for b in re.split(r"(?m)^(?=### )", s6)[1:] if b.startswith("### Open question ")]
    bad = []
    for i, it in enumerate(inp.routed, 1):
        blk = oq[i - 1] if i <= len(oq) else ""
        src = (it.get("source") or {}).get("path") or ""
        srel = src[len(P["packet_prefix"]):] if src.startswith(P["packet_prefix"]) else src
        ns = inp.ns_of(srel, inp.reports[srel]) if srel in inp.reports else inp.final
        want = [cl.clean(x, ns) for x in gen.leaves([it.get("what"), it.get("why")])]
        if not blk.startswith("### Open question %d\n" % i) or "\nStatus: open.\n" not in blk or any(w and ("> " + w) not in blk.split("\n") for w in want):
            bad.append(it.get("id"))
    link_bad = [ref_of[rid] for rid, ns_ in sorted(open_at.items())
                if ("Open questions of section 6 whose verses touch this passage: %s." % ", ".join(str(i) for i in ns_)) not in lines_of.get(rid, set())]
    check("every_open_question_linked_to_its_passage", not link_bad and ("%d of them name verses in a form this record cannot place on a passage; those are listed only here, not under a passage in section 3." % open_unplaced) in s6,
          passages_with_open_questions=len(open_at), links=sum(len(v) for v in open_at.values()), not_placeable=open_unplaced, missing=link_bad)
    exp = P["expected"]["open_questions"]
    prov_keys = sum(1 for i, it in enumerate(inp.routed, 1) if ("| %d | %s | " % (i, it.get("id"))) in prov)
    check("open_questions_present_as_open", len(inp.routed) == exp == len(oq) and not bad and ("%d questions are carried open." % exp) in s6
          and len(re.findall(r"(?m)^Status: open\.$", s6)) == len(oq) and prov_keys == exp,
          expected=exp, in_routed_file=len(inp.routed), status_open_in_routed_file=sum(1 for it in inp.routed if it.get("status") == "open"),
          in_document=len(oq), not_fully_rendered=bad, key_rows_in_provenance=prov_keys)

    # ---- nothing asserted that is not in a packet: quotation trace and frame trace
    for it in inp.routed:
        src = (it.get("source") or {}).get("path") or ""
        srel = src[len(P["packet_prefix"]):] if src.startswith(P["packet_prefix"]) else src
        ns = inp.ns_of(srel, inp.reports[srel]) if srel in inp.reports else inp.final
        S |= {cl.clean(x, ns) for x in gen.leaves(it)}
    for v in (inp.rows, inp.rows_manifest, inp.pmarks, inp.inventory, inp.audit):
        S |= {cl.clean(x) for x in gen.leaves(v)}
    S |= {" ".join(l.split()) for l in inp.text(P["inputs"]["strategy"]).splitlines()}
    S |= {" ".join(x.split()) for x in gen.leaves([inp.pmarks, inp.inventory])}
    untraced = [q for q in quote_lines if q not in S]
    check("every_quoted_line_traces_to_a_landed_or_pinned_string", not untraced, quoted_lines=len(quote_lines),
          distinct=len(quote_set), untraced=len(untraced), first_untraced=[u[:160] for u in untraced[:5]])
    tmpl = [l[2:] for l in section(10).split("\n") if l.startswith("- ")]
    rx = [template_regex(t) for t in tmpl]
    tset = set(tmpl)
    frame = [l for l in text[:re.search(r"^## 9\. ", text, re.M).start()].split("\n") if l and not l.startswith("> ") and not l.startswith("|")]
    off = [l for l in frame if l not in tset and not any(r.fullmatch(l) for r in rx)]
    table_in_body = sum(1 for l in body.split("\n") if l.startswith("|"))
    check("every_other_line_is_an_instance_of_a_printed_template", not off and table_in_body == 0, frame_lines=len(frame),
          templates_printed=len(tmpl), off_template=len(off), first_off=[u[:160] for u in off[:5]], table_lines_in_body=table_in_body)

    # ---- vocabulary
    raw = "\n".join(x for rel in reps for x in gen.leaves(inp.reports[rel]))
    vocab, total = [], 0
    for pat, what in P["vocab"]:
        hits = re.findall(pat, body)
        total += len(hits)
        vocab.append({"pattern": pat, "class": what, "hits_in_body": len(hits), "first": [str(h)[:40] for h in hits[:3]],
                      "positive_control_hits_in_landed_prose": len(re.findall(pat, raw))})
    check("body_is_free_of_campaign_vocabulary", total == 0, body_chars=len(body), patterns=len(P["vocab"]), hits=total, by_pattern=vocab,
          dead_patterns=[v["pattern"] for v in vocab if v["positive_control_hits_in_landed_prose"] == 0])

    # ---- disclosure tables and the licence section
    sub_rows = [l for l in section(9).split("\n") if l.startswith("| `")]
    check("substitution_table_and_template_list_present", len(sub_rows) == len(cl.table) and len(tmpl) > 0,
          substitution_rows=len(sub_rows), substitutions_in_generator=len(cl.table), templates=len(tmpl))
    s8 = section(8)
    lic_q = [l[2:] for l in s8.split("\n") if l.startswith("> ")]
    books = " ".join(" ".join(inp.text(rel).split()) for rel in P["licence"]["search_files"])
    not_in_books = [l for l in lic_q if l not in books and l not in {" ".join(x.split()) for x in gen.leaves([inp.pmarks, inp.inventory])}]
    check("licence_and_attribution_present_and_checked_against_the_books_files",
          all(k in s8 for k in P["licence"]["check_strings"]) and lic_q and not not_in_books,
          required=P["licence"]["check_strings"], absent=[k for k in P["licence"]["check_strings"] if k not in s8],
          quoted_licence_lines=len(lic_q), quoted_lines_not_found_in_the_books_files=not_in_books)

    # ---- the revision logs, the landed ids and the no-ruling sentence: three checks that share no placement code with the
    # generator (boss ruling rev_merged_close_boss_mb2_a1, DF-4)
    def own_ext(s):
        m = re.fullmatch(r"[^.\s]+\.(\d+)\.(\d+)(?:-[^.\s]+\.(\d+)\.(\d+))?", str(s or "").strip())
        if not m:
            return None
        a = (int(m.group(1)), int(m.group(2)))
        return a, ((int(m.group(3)), int(m.group(4))) if m.group(3) else a)

    def own_hits(s):
        x = own_ext(s)
        return [] if x is None else [r["decision_id"] for r in inp.rows if own_ext(r["span"])[0] <= x[1] and own_ext(r["span"])[1] >= x[0]]

    def own_short(s):
        (a, b), (c, d) = own_ext(s)
        return "%d:%d" % (a, b) if (a, b) == (c, d) else ("%d:%d–%d" % (a, b, d) if a == c else "%d:%d–%d:%d" % (a, b, c, d))

    want, ch_total, ch_unplaced = Counter(), 0, []
    for rel, d in inp.of_kind("change_log"):
        by_landed = {}
        for e in d.get("id_map", []) or []:
            for lid in (e.get("landed_ids") or [e.get("landed_id")]):
                by_landed.setdefault(lid, e.get("span"))
        for ch in d.get("changes", []) or []:
            ch_total += 1
            h = own_hits(ch.get("span") or by_landed.get(ch.get("row_id")))
            if not h:
                ch_unplaced.append([rel, ch.get("row_id")])
            for rid in h:
                want[rid] += 1
    got = {}
    for rid, h in entry_of.items():
        m = re.search(r"^Recorded changes to this entry in the revision logs: (\d+)\.$", entries[h], re.M)
        got[rid] = int(m.group(1)) if m else None
    wrong = sorted("%s: printed %s, falls there %d" % (ref_of[r], got.get(r, 0), want.get(r, 0)) for r in ref_of if got.get(r, 0) != want.get(r, 0))
    check("revision_log_changes_counted_where_each_change_falls", not wrong and not ch_unplaced and sum(v or 0 for v in got.values()) == ch_total,
          changes=ch_total, placed=sum(want.values()), unplaced=ch_unplaced, printed_sum=sum(v or 0 for v in got.values()),
          wrong=wrong[:20], wrong_count=len(wrong),
          rule="each change falls on the entries its own span overlaps, or, without a span, where its log's id_map puts the row that carries its landed id")
    by_sha = {e["sha256"]: e["rel"] for e in inp.outputs if e["rel"] in inp.entries_files}
    landed_refs = set()
    for _rel, d in inp.of_kind("change_log"):
        for r in inp.entries_files.get(by_sha.get(d.get("rows_file_sha256")), []) or []:
            landed_refs.add(own_short(r["span"]))
    bl = re.escape(gen.short_ref(P, inp.rows[0]["span"]).rsplit(" ", 1)[0])
    V = r"\d+:\d+(?:–\d+(?::\d+)?)?"
    subs = list(re.finditer(r"landed ids?", text))
    printed = []
    for m in subs:
        mm = re.match(r"\s+(%s %s(?:(?:,\s*(?:and\s+)?|\s+and\s+)%s %s)*)" % (bl, V, bl, V), text[m.end():m.end() + 300])
        printed += re.findall(V, mm.group(1)) if mm else ["(no passage after the words)"]
    bad_landed = sorted({p for p in printed if p not in landed_refs})
    pairs = re.findall(r"%s (%s) \((?:[^()]*?, )?landed id %s (%s)\)" % (bl, V, bl, V), text)
    unequal = sorted({"%s / %s" % p for p in pairs if p[0] != p[1]})
    check("every_landed_id_names_a_landed_row_and_its_own_passage", not bad_landed and not unequal,
          mentions=len(subs), passages_after_them=len(printed), not_a_landed_row=bad_landed, paired_forms=len(pairs), paired_unequal=unequal[:20],
          landed_rows=len(landed_refs), rule="landed rows are the rows each revision log took as input, found by its rows_file_sha256")
    keyed = set()
    for _rel, d in rulings:
        for lst in ("rulings", "dismissed", "for_fable_end_review"):
            keyed.update(it.get("finding_id") for it in d.get(lst, []) or [])
    notes = [(qrel, qd, n["note"]) for qrel, qd in inp.questions for an in (qd.get("answers", []) or []) if isinstance(an, dict)
             for n in (an.get("places_tested", []) or []) if isinstance(n, dict) and isinstance(n.get("note"), str)]
    named_bad, named, unnamed_places = [], [], 0
    for _l, f, _ns, pl in finds:
        if f.get("id") in keyed:
            continue
        tok = re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(str(f.get("id"))))
        hits = [(qrel, qd, n) for qrel, qd, n in notes if tok.search(n)]
        if hits:
            named.append(f.get("id"))
        else:
            unnamed_places += len(pl)
        for rid in pl:
            for qrel, qd, n in hits:
                if ("> " + cl.clean(n, inp.ns_of(qrel, qd))) not in lines_of.get(rid, set()):
                    named_bad.append("%s @ %s" % (f.get("id"), ref_of[rid]))
    n_sentence = section(3).count("No ruling on this finding stands in the reports this record reads.")
    check("no_finding_called_unruled_while_a_report_names_it", not named_bad and n_sentence == unnamed_places,
          findings_with_no_keyed_ruling_named_by_a_report_note=named, their_note_missing=named_bad, sentence_printed=n_sentence,
          sentence_expected=unnamed_places)

    # ---- informational, not gating: Greek runs against the two Greek witnesses
    wit = inp.text(P["inputs"]["primary"]) + "\n" + inp.text(P["inputs"]["secondary"])
    runs = set()
    for q in quote_lines:
        for m in re.finditer(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f ]*[\u0370-\u03ff\u1f00-\u1fff]", q):
            if len(m.group(0)) >= 12 and " " in m.group(0):
                runs.add(m.group(0))
    found = sum(1 for r in runs if r in wit)
    info = {"what": "distinct runs of Greek script (12 characters or more, at least two words) inside quoted lines, tested as exact substrings of the primary and secondary witness files",
            "runs": len(runs), "found_exactly": found, "not_found_exactly": len(runs) - found,
            "reading": "NOT a gate. A run not found exactly may be elided, respaced, unaccented or joined across verses; this count does not say any quotation is wrong or right."}

    failed = [c["check"] for c in checks if not c["passed"]]
    return {
        "schema": "scholar_record_check.v1",
        "book": P["book"],
        "document": {"name": P["doc_name"], "sha256": sha(doc_bytes), "bytes": len(doc_bytes), "lines": doc_bytes.count(b"\n")},
        "generator": {"name": "gen_scholar_record.py", "sha256": sha((HERE / "gen_scholar_record.py").read_bytes())},
        "checker": {"name": "check_scholar_record.py", "sha256": sha(Path(__file__).resolve().read_bytes())},
        "params": {"name": Path(params).name, "sha256": sha(inp.params_bytes)},
        "tier": "MEASURED by this script on the pinned and landed bytes; the landed files themselves are what their readers REPORTED",
        "counts": {k: counts[k] for k in sorted(counts)},
        "checks": checks,
        "checks_total": len(checks),
        "checks_passed": len(checks) - len(failed),
        "FAILED": failed,
        "VERDICT": "PASS" if not failed else "FAIL",
        "informational": {"greek_script_runs": info, "entry_numbers_outside_their_reports_list": sum(cl.unknown_ids.values()),
                          "manifest_duplicate_paths": inp.duplicate_paths},
        "shared_with_the_generator": ["the digest-checked loader (Inputs, ns_of)", "the substitution function (Cleaner.clean)",
                                      "the reference and placement helpers (full_ref, place_id, lens_of, fbase, classify)", "the disagreement line formatter (pair_line)"],
        "what_a_pass_does_not_establish": [
            "It does not establish that any reader's sentence is true of the book. The checker traces sentences to files; it reads no Greek and weighs no boundary.",
            "It does not establish independence. Every reading came from models of one provider's family; two models of that family agreeing is corroboration, not cross-provider evidence.",
            "The vocabulary test bans the classes listed here. A private term of a class not listed would pass; the list was measured, not proven complete.",
            "The substitution function and the placement of entry numbers are shared with the generator, so a substitution or placement that distorts a sentence distorts it identically in the trace test.",
            "Files the manifest lists but this build did not open (closing messages, and preparatory, tooling or checking outputs) are represented by name and listed digest only.",
            "The licence lines are checked against the book's own files; the English version's licence term is not stated there, and the record says so.",
            "The audit's verdict is reported as it was given; a PASS here is not a pass of that audit or of any boundary.",
        ],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--params", default=str(HERE / "book_params.v1.json"))
    ap.add_argument("--book-root", default=str(HERE.parent))
    ap.add_argument("--out-root", default=None)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    out_root = a.out_root or a.book_root
    rec = run(a.params, a.book_root, out_root)
    b = (json.dumps(rec, ensure_ascii=False, indent=1, sort_keys=False) + "\n").encode("utf-8")
    target = Path(out_root) / "scholar_record" / json.loads(Path(a.params).read_bytes().decode("utf-8"))["check_name"]
    if a.check:
        same = target.read_bytes() == b
        print("%s: %s; record on disk %s; %d/%d checks" % (rec["VERDICT"], "FAILED " + ", ".join(rec["FAILED"]) if rec["FAILED"] else "no failure",
                                                           "IDENTICAL" if same else "DIFFERS", rec["checks_passed"], rec["checks_total"]))
        return 0 if (same and rec["VERDICT"] == "PASS") else 1
    target.write_bytes(b)
    print("%s %d/%d FAILED=%s record sha256 %s" % (rec["VERDICT"], rec["checks_passed"], rec["checks_total"], rec["FAILED"], sha(b)))
    return 0 if rec["VERDICT"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
