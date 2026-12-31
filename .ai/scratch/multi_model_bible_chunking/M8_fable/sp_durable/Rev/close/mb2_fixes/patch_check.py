"""DF-4 of boss ruling rev_merged_close_boss_mb2_a1: three checks added to a copy of check_scholar_record.py (exact anchor)."""
import hashlib
src = "rec/df/gen/check_scholar_record.installed.py"; t = open(src, encoding="utf-8", newline="").read()
assert hashlib.sha256(t.encode()).hexdigest().startswith("7fc8da59a530") and "\r" not in t
anchor = "    # ---- informational, not gating: Greek runs against the two Greek witnesses\n"
add = '''    # ---- the revision logs, the landed ids and the no-ruling sentence: three checks that share no placement code with the
    # generator (boss ruling rev_merged_close_boss_mb2_a1, DF-4)
    def own_ext(s):
        m = re.fullmatch(r"[^.\\s]+\\.(\\d+)\\.(\\d+)(?:-[^.\\s]+\\.(\\d+)\\.(\\d+))?", str(s or "").strip())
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
        m = re.search(r"^Recorded changes to this entry in the revision logs: (\\d+)\\.$", entries[h], re.M)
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
    V = r"\\d+:\\d+(?:–\\d+(?::\\d+)?)?"
    subs = list(re.finditer(r"landed ids?", text))
    printed = []
    for m in subs:
        mm = re.match(r"\\s+(%s %s(?:(?:,\\s*(?:and\\s+)?|\\s+and\\s+)%s %s)*)" % (bl, V, bl, V), text[m.end():m.end() + 300])
        printed += re.findall(V, mm.group(1)) if mm else ["(no passage after the words)"]
    bad_landed = sorted({p for p in printed if p not in landed_refs})
    pairs = re.findall(r"%s (%s) \\((?:[^()]*?, )?landed id %s (%s)\\)" % (bl, V, bl, V), text)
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
        tok = re.compile(r"(?<![\\w-])%s(?![\\w-])" % re.escape(str(f.get("id"))))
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

'''
assert t.count(anchor) == 1; t = t.replace(anchor, add + anchor)
compile(t, "c", "exec"); open("rec/df/gen/check_scholar_record.py", "w", encoding="utf-8", newline="\n").write(t)
print("check new", hashlib.sha256(t.encode()).hexdigest()[:12])
