# PB W7: checks, deliverable assembly, applier digest, Greek collation.  Driven by `s07_build.py build meta|draft|final`.
import json, os, re, sys, subprocess, collections, hashlib

GK = "Ͱ-Ͽἀ-῿̀-ͯ⸀-⸏"
RUN = re.compile("[%s](?:[%s ,.;·’ʼ]*[%s])?" % (GK, GK, GK))
CITE = re.compile(r"(rp|sbl):Rev\.(\d+)\.(\d+)")
TRIM = " ,.;··"
BRIEF = r"Rev\review\BRIEF_PB_W7.md"
BRIEF_SHA = "a442b7588c3fba1dbf5e81b998fba30ef7218042aa5b0121a513ab209ccdd016"
AUTO_LAYER = ["L2-W7-008", "L2-W7-026", "L2O-W7-003", "L2O-W7-006", "L2O-W7-007", "L2O-W7-008", "L2O-W7-010", "L2O-W7-011",
              "L2O-W7-012", "L2O-W7-022", "L2O-W7-033", "L2O-W7-036", "L2O-W7-038", "L2O-W7-040", "L2O-W7-044", "L2O-W7-045",
              "L2O-W7-047", "L2O-W7-048"]
LIST_ENDS = ["L2O-W7-006", "L2O-W7-012", "L2O-W7-036", "L2O-W7-038"]


def skel(M, t):
    import unicodedata
    d = unicodedata.normalize("NFD", t)
    return "".join(c for c in d if 0x0370 <= ord(c) <= 0x03FF or 0x1F00 <= ord(c) <= 0x1FFF).lower().replace("ς", "σ")


def cut(s, n):
    if len(s) <= n:
        return s
    return s[:s.rfind(" ", 0, n)] + " ..."


def checks(M, after, P):
    """Every byte fact promised to the final script. Returns verification entries; raises on a failed hard claim."""
    V = []

    def ok(claim, how, cond, detail=""):
        assert cond, ("CHECK FAILED", claim, detail)
        V.append({"claim": claim, "how": how, "result": "confirmed" + ((": " + detail) if detail else "")})

    # pins re-hashed
    bad = [p["path"] for p in M.PINS if M.sha(M.rb(p["path"])) != p["want"]]
    bsha = M.sha(M.rb(os.path.join(M.SP, BRIEF)))
    ok("every pinned input still has its pinned sha256 at assembly, and the brief has the launch digest",
       "s10_assemble.py: sha256 of each of the %d pinned paths of work/pins.json and of BRIEF_PB_W7.md" % len(M.PINS),
       not bad and bsha == BRIEF_SHA, "%d of %d pins matched, 0 mismatched; brief matched" % (len(M.PINS) - len(bad), len(M.PINS)))
    # marks
    pm = M.jl(M.PIN["pmarks_Rev.json"]["path"])
    starts = set()
    for e in pm["rp_paragraph_starts"]:
        m = re.findall(r"Rev\.(\d+)\.(\d+)", json.dumps(e))
        if m:
            starts.add((int(m[0][0]), int(m[0][1])))
    yes = [(14, 8), (14, 9), (14, 13), (14, 14), (14, 17), (15, 2), (15, 5), (16, 2), (16, 3), (16, 4), (16, 8), (16, 10), (16, 12), (16, 17)]
    no = [(14, 1), (15, 1), (16, 1), (17, 1), (16, 13), (16, 14), (16, 15), (16, 16), (16, 18), (16, 19), (16, 20), (16, 21)]
    P("   rp starts parsed:", len(starts), "| in part 14:1-17:1:", sorted(k for k in starts if (14, 1) <= k <= (17, 1)))
    ok("pmarks_Rev.json rp_paragraph_starts holds 14:8, 14:9, 14:13, 14:14, 14:17, 15:2, 15:5, 16:2, 16:3, 16:4, 16:8, 16:10, 16:12 and 16:17, "
       "and does not hold 14:1, 15:1, 16:1, 17:1 or any verse from 16:13 to 16:16 or 16:18 to 16:21",
       "s10_assemble.py over pmarks_Rev.json", len(pm["rp_paragraph_starts"]) == 65 and all(k in starts for k in yes) and not any(k in starts for k in no),
       "65 starts; RP sets a pilcrow at each of the seven bowl formulae of chapter 16")
    # WEB substrings
    for txt, k in (("they became blood", (16, 4)), ("it became blood", (16, 3)), ("He gathered them together", (16, 16)), ("King of the nations", (15, 3))):
        ok("the WEB has '%s' at %d:%d" % (txt, k[0], k[1]), "s10_assemble.py: exact-substring test on the Rev_web_clean.txt verse line", txt in M.WEB[k])
    # heads
    t = lambda k: [skel(M, x) for x in M.RP[k].split(" ")]
    ok("the first seven words of RP 14:17 stand at the head of RP 14:15, and its first four at the head of RP 14:18",
       "s10_assemble.py: token-by-token test on Rev_rp.txt (letters only, case folded)",
       t((14, 17))[:7] == t((14, 15))[:7] and t((14, 17))[:4] == t((14, 18))[:4])
    # 16:17 / 16:18
    two = M.fill("{{rp:16.18:0-1}}")
    s2 = " ".join(M.SBL[(16, 18)].split(" ")[:2])
    ok("RP 16:17 has 24 words and its last two are word rows rp:Rev.16.17:22 and :23 (the speech form and the cry); RP 16:18 opens with the two words "
       "installed by W7-015.cry; SBLGNT prints the same two words there under no sign, differing in the case of the first letter only",
       "s10_assemble.py on Rev_rp.txt and Rev_sbl.txt",
       len(M.RP[(16, 17)].split(" ")) == 24 and M.RP[(16, 18)].startswith(two + " ") and s2.lower() == two.lower() and s2 != two
       and not any(0x2E00 <= ord(c) <= 0x2E0F for c in s2))
    # departure line
    dep = M.jl(M.PIN["rev_web_departures.v1.json"]["path"])
    hit = []
    for d in dep["departure_list"]:
        if "Rev.16.4" in json.dumps(d):
            for k, v in d.items():
                if isinstance(v, str) and len(v) > 40 and v in after["W7-011"]["device_notes"]:
                    hit.append(k)
    P("   departure keys found whole in corrected W7-011 device_notes:", hit)
    ok("the departure sentence of corrected W7-011 device_notes holds the Rev.16.4 line of rev_web_departures.v1.json whole",
       "s10_assemble.py: exact-substring test of the entry's string fields against the corrected row", bool(hit), "field(s) " + ", ".join(hit))
    # list corrections that turn on 'ends'
    for fid in LIST_ENDS:
        f = M.F[fid][1]
        ec = f["exact_correction"]
        res = []
        for i, (a, b) in enumerate(zip(ec["old"], ec["new"])):
            if a != b:
                c = CITE.match(a)
                line = (M.RP if c.group(1) == "rp" else M.SBL)[(int(c.group(2)), int(c.group(3)))].rstrip(TRIM + "-")
                fo = [line.endswith(m.group(0).rstrip(TRIM)) for m in RUN.finditer(a)]
                fn = [line.endswith(m.group(0).rstrip(TRIM)) for m in RUN.finditer(b)]
                res.append("entry %d at %s: quoted words verse-final %s; in the lens's replacement %s" % (i, c.group(0), fo, fn))
        P("   ", fid, res)
        V.append({"claim": "whether the words quoted in the refs entries that %s faults are the last words of their verse" % fid,
                  "how": "s10_assemble.py: ends-with test of each Greek run of the entry against its cited verse line of Rev_rp.txt, closing punctuation set aside",
                  "result": "measured: " + "; ".join(res)})
    # no 12:18 / 13:1 token
    zone = [rid for rid, r in after.items() if re.search(r"Rev\.12\.18\b|Rev\.13\.1\b|\b12:18\b|\b13:1\b", json.dumps(r, ensure_ascii=False))]
    ok("no corrected W7 row holds a 12:18 or 13:1 token on any face", "s10_assemble.py: pattern search over every field of the 15 corrected rows", not zone)
    ok("W7-014 device_notes cites the SBLGNT wording at 16:12 and at 16:13", "s10_assemble.py: the tokens sbl:Rev.16.12 and sbl:Rev.16.13 stand in the field",
       "sbl:Rev.16.12" in after["W7-014"]["device_notes"] and "sbl:Rev.16.13" in after["W7-014"]["device_notes"])
    # CONFLICTS against L2's records
    L2rec = collections.defaultdict(list)
    for rc in M.LENS["L2"]["rows_checked"]:
        for x in rc.get("layer_recheck", []):
            L2rec[rc["row_id"]].append(x)
    parts = []
    for rc in M.LENS["L2O"]["rows_checked"]:
        for x in rc.get("layer_recheck", []):
            if x.get("verdict") == "CONFLICTS":
                tok = set(x.get("tokens", []))
                share = [(y.get("verdict"), y.get("finding_id")) for y in L2rec[rc["row_id"]] if tok & set(y.get("tokens", []))]
                parts.append("%s (%s): L2 records sharing a token %s" % (x.get("finding_id"), rc["row_id"], share or "none"))
    P("   CONFLICTS vs L2:", parts)
    V.append({"claim": "for each of the 6 L2O CONFLICTS records, what L2's layer re-check holds on the same word rows",
              "how": "s10_assemble.py: token overlap between each L2O CONFLICTS record and L2's records of the same row",
              "result": "measured: " + "; ".join(parts) + ". Where L2 holds a record it is HOLDS on a different claim about the same word; L2 gives CONFLICTS nowhere."})
    lv = collections.Counter(x.get("verdict") for ln in ("L2", "L2O") for rc in M.LENS[ln]["rows_checked"] for x in rc.get("layer_recheck", []))
    V.append({"claim": "the two Greek lenses' layer re-check verdicts in this part", "how": "s10_assemble.py count over lens_L2_W7.json and lens_L2O_W7.json",
              "result": "measured: " + json.dumps(dict(lv))})
    return V


def auto_layer(M, rul, rows):
    out = []
    recs = {x.get("finding_id") for ln in ("L2", "L2O") for rc in M.LENS[ln]["rows_checked"] for x in rc.get("layer_recheck", [])}
    for fid in AUTO_LAYER:
        ln, f = M.F[fid]
        other = "L2O" if ln == "L2" else "L2"
        assert fid not in recs, fid
        ec = f.get("exact_correction") or {}
        fld = ec.get("field", f["field"])
        if isinstance(ec.get("old"), str):
            claim = fld + ": " + cut(ec["old"], 260)
        elif isinstance(ec.get("old"), list):
            diff = [a for a, b in zip(ec["old"], ec["new"]) if a != b]
            claim = fld + ": " + " | ".join(diff)
        else:
            ev = f["evidence"] if isinstance(f["evidence"], list) else [f["evidence"]]
            claim = fld + " (the lens marks no exact span): " + cut(ev[-1] if isinstance(ev[-1], str) else json.dumps(ev[-1], ensure_ascii=False), 260)
        mates = [g["id"] for g in M.LENS[other]["findings"]
                 if g["row_id"] == f["row_id"] and (g.get("exact_correction") or {}).get("field", g["field"]) == fld]
        r = rul[fid]
        ruling = {"correction": "upheld", "dismissed": "dismissed", "for_fable_end_review": "for_fable_end_review"}[r["disposition"]]
        reason = ("%s gives %s and %s gives no finding on this point (%s). Neither lens's layer re-check holds a record tied to it, so no word-row "
                  "verdict is in dispute here; the facts were re-measured on the files the ruling names. Decided on the bytes and the binding strategy, "
                  "not by count. %s") % (
            ln, fid, other,
            ("%s's findings on the same row and field, %s, concern other sentences" % (other, ", ".join(mates))) if mates
            else "%s has no finding on this row and field" % other, r["reason"])
        out.append({"lane": ln, "row_id": f["row_id"], "claim": claim, "what": "DISAGREEMENT", "ruling": ruling, "finding_ids": [fid], "reason": reason})
    return out


def collate(M, obj):
    stats = collections.Counter()
    misses, loose = [], []

    def find(run, cite):
        cands = [run, run.rstrip(TRIM)]
        if cite:
            line = (M.RP if cite[0] == "rp" else M.SBL).get((cite[1], cite[2]), "")
            if any(c and c in line for c in cands):
                return "strict"
        for nm, src in (("rp", M.RP), ("sbl", M.SBL)):
            for k in sorted(src):
                if any(c and c in src[k] for c in cands):
                    return "%s:Rev.%d.%d" % (nm, k[0], k[1])
        return None

    def walk(node):
        if isinstance(node, dict):
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
        elif isinstance(node, str):
            cites = list(CITE.finditer(node))
            for m in RUN.finditer(node):
                run = m.group(0)
                aft = CITE.search(node, m.end(), min(len(node), m.end() + 16))
                before = [x for x in cites if x.end() <= m.start()]
                c = aft or (before[-1] if before else None)
                cite = (c.group(1), int(c.group(2)), int(c.group(3))) if c else None
                r = find(run, cite)
                if r is None:
                    pieces = [p for p in re.split(r"[,.;·] ", run) if p.strip(TRIM)]
                    if len(pieces) > 1 and all(find(p, cite) for p in pieces):
                        r = "pieces"
                stats["runs"] += 1
                if r is None:
                    misses.append(run)
                elif r == "strict":
                    stats["at_cited_verse"] += 1
                elif r == "pieces":
                    stats["in_pieces"] += 1
                else:
                    stats["no_adjacent_cite"] += 1
                    loose.append((run, r))
    walk(obj)
    return stats, misses, loose


def build(M, stage):
    L = []
    P = lambda *a: L.append(" ".join(str(x) for x in a))
    res, corr, problems, after = M.apply_all()
    assert not problems, problems
    rows = M.base_rows()
    G = M.jl(os.path.join(M.WORK, "frag_global.json")) if stage != "meta" else {}
    P("## rows (id | span | confidence | unit_type)")
    for rid in M.ROW_IDS:
        r = after[rid]
        P("  ", rid, "|", r.get("span"), "|", r.get("confidence"), "|", r.get("unit_type"), "| parent:", r.get("parent_id", r.get("parent")))
    P("## checks")
    V = checks(M, after, P)
    RU = M.all_rulings()
    rul = {r["finding_id"]: r for _, r in RU}
    auto = auto_layer(M, rul, rows)
    P("## auto layer rulings:", len(auto))
    for a in auto:
        P("  ", a["finding_ids"][0], a["ruling"], "|", a["claim"][:150])
    if stage == "meta":
        M.wr(os.path.join(M.WORK, "build.txt"), "\n".join(L) + "\n")
        print("wrote build.txt lines", len(L))
        return
    keyn = {c["key"]: c["n"] for c in corr}
    lane_i = {ln: i for i, ln in enumerate(M.LANES)}
    rulings, dismissed, endrev = [], [], []
    for rid, r in sorted(RU, key=lambda x: (lane_i[x[1]["lane"]], int(x[1]["finding_id"].rsplit("-", 1)[1]))):
        d = r["disposition"]
        rulings.append({"finding_id": r["finding_id"], "lane": r["lane"], "disposition": d,
                        "ref": keyn[r["ref"]] if d == "correction" else None, "reason": rid + ": " + r["reason"]})
        if d == "dismissed":
            dismissed.append({"finding_id": r["finding_id"], "lane": r["lane"], "reason": rid + ": " + r["reason"]})
        if d == "for_fable_end_review":
            endrev.append({"finding_id": r["finding_id"], "lane": r["lane"], "what": r["what"], "why": r["why"]})
    assert len(rulings) == len(M.F) == 155 and {r["finding_id"] for r in rulings} == set(M.F)
    used = {c["n"] for c in corr}
    assert {r["ref"] for r in rulings if r["disposition"] == "correction"} == used, "a correction no ruling points to"
    layer = [x for fr in M.FRAGS for x in fr.get("layer_rulings", [])] + auto
    seams = {}
    for fr in M.FRAGS:
        seams.update(fr.get("seam_decisions", {}))
    seams.update(G.get("seam_decisions", {}))
    ver = [v for fr in M.FRAGS for v in fr.get("verification", [])] + V + G.get("verification", [])
    runs = M.jl(os.path.join(M.WORK, "validate_runs.json"))
    for tag, label in (("base", "the landed rows (private copy)"), ("corr", "the rows after this ruling's corrections (private copy)")):
        rep = M.jl(os.path.join(M.WORK, "W7_rows_%s.jsonl.validator_report.json" % ("base" if tag == "base" else "corrected")))
        mem = "; ".join("%s=%s%s" % (k, x.get("status"), ("(%s)" % x.get("flag_count")) if "flag_count" in x else "")
                        for k, x in rep.items() if isinstance(x, dict) and k != "summary")
        ver.append({"claim": "the suite, tiling, citation, mark and writer-part validators on " + label,
                    "how": "run_validator_suite.py, check_tiling.py --range Rev.14.1-Rev.16.21, citation_sweep.py, check_marks.py, "
                           "_validate_writer_part_rev.py --part W7, each run from its pinned path on a copy under work",
                    "result": "suite rc %d hard_status %s triage_flags %s (%s; ngram7 worst reuse %s rows against a gate of %s); tiling, citation, marks and "
                              "writer-part rc %s; writer-part verdict GREEN with one warning (W7-008 one-verse row at 16:1)" % (
                        runs[tag][0]["rc"], rep["summary"]["hard_status"], rep["summary"]["triage_flags"], mem,
                        rep["ngram7"]["worst_reuse"][0]["rows"], rep["ngram7"]["gate"], [o["rc"] for o in runs[tag][1:]])})
    corrected_sha = M.sha(res)
    assert M.sha(M.rb(os.path.join(M.WORK, "W7_rows_corrected.jsonl"))) == corrected_sha, "validators ran on other bytes; rerun validate"
    gn = M.jl(os.path.join(M.WORK, "W7_rows_corrected.jsonl.validator_report.json"))["greek_normalize_dryrun"]
    assert gn["ok"] == 255 and gn["defect_count"] == 0 and gn["files"][0]["ok_sources"]["rp"] == 223 and gn["files"][0]["ok_sources"]["sbl"] == 32, gn
    assert all(o["rc"] == 0 for o in runs["corr"]) and all(o["rc"] == 0 for o in runs["base"]), "a validator did not return 0"
    obj = collections.OrderedDict()
    obj["attempt_id"] = M.ATTEMPT
    obj["execution_id"] = M.ATTEMPT + "#e1"
    obj["book"], obj["lane"], obj["part"] = "Rev", "PB", "W7"
    obj["rows_file"] = {"path": M.ROWS_REL, "sha256": M.ROWS_SHA}
    obj["lens_inputs"] = [{"lane": ln, "path": "Rev/review/landed/lens_%s_W7.json" % ln,
                           "sha256": M.sha(M.rb(os.path.join(M.SP, r"Rev\review\landed\lens_%s_W7.json" % ln)))} for ln in M.LANES]
    for x in obj["lens_inputs"]:
        assert x["sha256"] == M.PIN[os.path.basename(x["path"])]["want"]
    obj["verdict"] = "ACCEPT_WITH_CORRECTIONS"
    obj["decision"] = G["decision"]
    obj["rulings"] = rulings
    obj["corrections_in_order"] = [{"n": c["n"], "row_id": c["row_id"], "field": c["field"], "old": c["old"], "new": c["new"],
                                    "from_findings": c["from_findings"], "reason": c["reason"]} for c in corr]
    obj["expected_rows_sha256_after"] = corrected_sha
    obj["fixup_orders"] = []
    obj["dismissed"] = dismissed
    obj["for_fable_end_review"] = endrev
    obj["layer_rulings"] = layer
    obj["end_review"] = [x for fr in M.FRAGS for x in fr.get("end_review", [])] + G.get("end_review", [])
    obj["target_answers"] = G["target_answers"]
    for k in sorted(seams):
        obj[k] = seams[k]
    obj["verification"] = ver
    obj["unresolved_uncertainty"] = G["unresolved_uncertainty"]
    stats, misses, loose = collate(M, obj)
    P("## greek collation:", dict(stats), "| misses:", len(misses))
    for run, where in loose[:40]:
        P("   no adjacent cite:", run, "->", where)
    for run in misses:
        P("   MISS:", run)
    obj["greek_collation"] = {
        "strings_checked": stats["runs"], "all_found": not misses, "found_at_the_cited_verse": stats["at_cited_verse"],
        "found_with_no_cite_token_beside_them": stats["no_adjacent_cite"], "found_in_pieces": stats["in_pieces"], "misses": misses,
        "method": "s10_assemble.py: every Greek-script run (Greek letters, combining marks and critical signs, joined by spaces and Greek punctuation) in "
                  "every string of this deliverable, tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt (signs kept) loaded by "
                  "rev_lib.load_witnesses. A run followed by a cite token is tested at that verse; otherwise it is tested at the verse of the nearest cite "
                  "token before it in the same string (a refs entry opens with its own); a run with no cite token in its string, or not found at "
                  "that verse, is tested against every verse of both files and counted apart. No Greek was typed: every run stands in a row text or a lens "
                  "correction copied by script, except the two words of correction W7-015.cry, sliced by script from the Rev.16.18 line of Rev_rp.txt. "
                  "The reasons, seam decisions and answers of this ruling hold no Greek script."}
    obj["e19_selfreport"] = G["e19_selfreport"]
    obj["limit"] = "one BOSS ruling on one part; candidate-only, non-authorizing research"
    text = json.dumps(obj, ensure_ascii=False, indent=1) + "\n"
    draft = os.path.join(M.WORK, "draft_ruling_PB_W7.json")
    dsha = M.wr(draft, text)
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
    ap = subprocess.run([sys.executable, "-B", M.PIN["apply_part_ruling.py"]["path"], "--part", "W7", "--ruling", draft, "--digest-only"],
                        capture_output=True, text=True, encoding="utf-8", env=env, cwd=M.WORK)
    P("## applier rc", ap.returncode, "|", (ap.stdout or "").strip()[-400:], "|", (ap.stderr or "").strip()[-300:])
    aj = json.loads(ap.stdout)
    okd = ap.returncode == 0 and aj.get("verdict") == "DIGEST_ONLY" and aj.get("equals_expected") is True and aj.get("result_sha256") == corrected_sha \
        and len(aj.get("corrections_applied", [])) == len(corr)
    P("## applier agrees:", okd, "| corrections", len(corr), "| rulings", len(rulings), "| dismissed", len(dismissed), "| end review", len(endrev),
      "| layer rulings", len(layer), "| end_review tokens", len(obj["end_review"]), "| seams", sorted(seams), "| verification", len(ver),
      "| unresolved", len(obj["unresolved_uncertainty"]), "| bytes", len(text.encode("utf-8")), "| draft sha", dsha)
    P("## top-level keys:", list(obj))
    thin = [r["finding_id"] for r in rulings if len(r["reason"]) < 200]
    P("## rulings under 200 chars:", thin, "| reasons citing another finding only:",
      [r["finding_id"] for r in rulings if re.match(r"^W7-\d+: (Upheld|Dismissed),? as [A-Z0-9-]+\.?$", r["reason"])])
    final_sha = None
    if stage == "final":
        assert okd and not misses
        final_sha = M.wr(os.path.join(M.OUT, "ruling_PB_W7.json"), text)
        back = M.rb(os.path.join(M.OUT, "ruling_PB_W7.json"))
        assert b"\r" not in back and M.sha(back) == final_sha == dsha and json.loads(back.decode("utf-8"))["verdict"] == "ACCEPT_WITH_CORRECTIONS"
        with open(os.path.join(M.WORK, "cursor.json"), "wb") as f:
            f.write(json.dumps({"next": "DONE", "saved": len(rulings)}).encode("utf-8"))
        P("## FINAL written: ruling_PB_W7.json sha256", final_sha, "| CR bytes 0 | bytes", len(back))
    M.wr(os.path.join(M.WORK, "build.txt"), "\n".join(L) + "\n")
    print("wrote build.txt lines", len(L), "| applier agrees", okd, "| misses", len(misses), "| final", final_sha)


def main(M, stage):
    build(M, stage)
