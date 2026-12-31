"""DF-1, DF-2, DF-3 of boss ruling rev_merged_close_boss_mb2_a1 applied to a copy of gen_scholar_record.py (exact, unique anchors)."""
import hashlib
src = "rec/df/gen/gen_scholar_record.installed.py"; t = open(src, encoding="utf-8", newline="").read()
assert hashlib.sha256(t.encode()).hexdigest().startswith("6ac8f4d3bb62") and "\r" not in t
R = []
# DF-1: placement of a revision-log change by the change itself
R.append(("""def place_id(inp, ns, rid):
    span = ns.map.get(rid)
    return place(inp, span) if span else []
""", """def place_id(inp, ns, rid):
    span = ns.map.get(rid)
    return place(inp, span) if span else []


def place_change(inp, d, ch):
    \"\"\"A revision-log change is placed by the change itself, never through a rows namespace (boss ruling
    rev_merged_close_boss_mb2_a1, DF-1): by its own span; else by the span of the entry of the log's id_map whose landed_id or
    landed_ids holds the change's row_id (the logs key each change by the row's id before the revision). [] if neither places it.\"\"\"
    if ch.get("span"):
        return place(inp, ch["span"])
    for e in d.get("id_map", []) or []:
        if ch.get("row_id") in (e.get("landed_ids") or [e.get("landed_id")]) and e.get("span"):
            return place(inp, e["span"])
    return []
"""))
R.append(("""        for ch in d.get("changes", []) or []:
            for rid in place_id(inp, ns, ch.get("row_id")):
                C["changes"][rid] += 1
""", """        for ch in d.get("changes", []) or []:
            pl = place_change(inp, d, ch)
            if not pl:
                C["unplaced"].append((rel, ch.get("row_id")))
                raise SystemExit("REFUSED: a change of %s (row %s) is placed on no entry, by its own span or by the log's id_map" % (rel, ch.get("row_id")))
            for rid in pl:
                C["changes"][rid] += 1
"""))
R.append(("""len({x for c in ch for x in place_id(inp, ns, c.get("row_id"))}),""",
          """len({x for c in ch for x in place_change(inp, d, c)}),"""))
# DF-2: an entry id after "landed id(s)" is read through the landed rows of its part
R.append(("""        self.ns = inp.final
        self.cache = {}
        self.table = self._build()
""", """        self.ns = inp.final
        self.cache = {}
        self.table = self._build()
        # An entry id after the words "landed id" or "landed ids" names a row of the rows a revision log took as input (found by
        # the log's rows_file_sha256), and is read through those rows, never through the quoting report's list (boss ruling
        # rev_merged_close_boss_mb2_a1, DF-2). Every other entry id is read as before.
        by_sha = {e["sha256"]: e["rel"] for e in inp.outputs if e["rel"] in inp.entries_files}
        self.landed_map = {}
        for _rel, d in inp.of_kind("change_log"):
            src = by_sha.get(d.get("rows_file_sha256"))
            if src:
                self.landed_map.update(NS(src, inp.entries_files[src]).map)
        e_rx = P["entry_id_regex"]
        self.landed_rx = re.compile(r"(\\blanded[ _]ids?\\b\\W*)((?:%s)(?:(?:\\s*,\\s*(?:and\\s+)?|\\s+and\\s+)(?:%s))*)" % (e_rx, e_rx))

    def _landed(self, m):
        return m.group(1) + re.sub(self.P["entry_id_regex"], lambda k: short_ref(self.P, self.landed_map[k.group(0)])
                                   if k.group(0) in self.landed_map else k.group(0), m.group(2))
"""))
R.append(("""        x = " ".join(str(s).split())
        for rx, rep, _d, _p in self.table:""", """        x = " ".join(str(s).split())
        if self.landed_map:
            x = self.landed_rx.sub(self._landed, x)
        for rx, rep, _d, _p in self.table:"""))
# DF-3: a finding named by a whole-book question report's note is not printed as unruled
R.append(("""            if not rs:
                oq = [i for i, it in enumerate(inp.routed, 1) if it.get("finding") == f.get("id")]
                A(T("No ruling on this finding stands in the reports this record reads.") + (T(" It is carried as open question %s.") % ", ".join(str(i) for i in oq) if oq else ""))
                A()
""", """            if not rs:
                oq = [i for i, it in enumerate(inp.routed, 1) if it.get("finding") == f.get("id")]
                # a whole-book question report that names the finding in a tested place's note ruled on it there (boss ruling
                # rev_merged_close_boss_mb2_a1, DF-3); the no-ruling sentence stands only where no report names it
                named = [(qrel, qd, n["note"]) for qrel, qd in inp.questions for an in (qd.get("answers", []) or []) if isinstance(an, dict)
                         for n in (an.get("places_tested", []) or []) if isinstance(n, dict) and isinstance(n.get("note"), str)
                         and re.search(r"(?<![\\w-])%s(?![\\w-])" % re.escape(str(f.get("id"))), n["note"])]
                for qrel, qd, note in named:
                    A(T("%s, in its answer to a question, ruled on this finding in this note:") % (lab(qrel)[0].upper() + lab(qrel)[1:]))
                    A()
                    q(note, inp.ns_of(qrel, qd))
                if named and oq:
                    A(T("It is carried as open question %s.") % ", ".join(str(i) for i in oq))
                    A()
                if not named:
                    A(T("No ruling on this finding stands in the reports this record reads.") + (T(" It is carried as open question %s.") % ", ".join(str(i) for i in oq) if oq else ""))
                    A()
"""))
for a, b in R:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, b)
compile(t, "g", "exec"); open("rec/df/gen/gen_scholar_record.py", "w", encoding="utf-8", newline="\n").write(t)
print("gen new", hashlib.sha256(t.encode()).hexdigest()[:12])
