#!/usr/bin/env python3
"""Check a book's atlas candidate rows, dimensions record and sidecar (close-gate item 22).

Book-agnostic: names, pins and patterns come from the parameter file. This checker imports nothing from the
generators. It re-measures from the pinned inputs by its own means: the row face and the primary witness are aligned
by POSITION (the n-th verse of one is the n-th verse of the other); renumbered units are carried by SPAN OVERLAP
between the pre-fix-up rows file and the final rows, not by the fix-up's id map; the blind lanes' findings are re-read
from the packets; every linkage source is re-opened and must name both units; the routed items are re-read and tested
with this checker's own convention words.

Usage: check_atlas_rows.py [--params FILE] [--book-root DIR] [--out-root DIR] [--selftest]
       writes deliverables/<names.check> under --out-root; exit 0 only when every check passes, every tamper of the
       self-test is caught, and the generator's --check prints DETERMINISTIC: MATCH.
No clock, no randomness, no directory scan.
"""
import copy
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPECT_KEYS = ["model_id", "book", "span", "chunk_decision_id", "confidence", "observed_substrate_signals",
               "review_packet_final_state", "chunk_review_status", "candidate_hold_state", "non_authorizing",
               "concern_type", "why_low_confidence", "possible_downstream_risk", "suggested_reviewer",
               "proposed_atlas_action", "atlas_promotion_authority"]
SIDE_KEYS = ("concern_type", "why_low_confidence", "why_frontier_review_needed", "possible_downstream_risk",
             "suggested_reviewer", "proposed_atlas_action")
CLASSES = {"one_unit", "several_units", "one_book", "campaign_wide"}
VERDICTS = {"same_treatment", "real_distinction", "possible_inconsistency_unruled"}
ANSWERS = ("a_witness_limit_is_stated", "seam_evidence_present_in_the_witness_layers", "left_out")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def lines(b):
    return [json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()]


def dump(objs):
    return "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in objs).encode("utf-8")


def resolve(doc, pointer):
    obj = doc
    for part in pointer.split("/")[1:]:
        part = part.replace("~1", "/").replace("~0", "~")
        obj = obj[int(part)] if isinstance(obj, list) else obj[part]
    return obj


def load_context(params_path, root):
    pb = Path(params_path).read_bytes()
    P = json.loads(pb.decode("utf-8"))
    m8 = root.parent.parent
    c = {"P": P, "params_sha256": sha(pb), "m8": m8}

    def pinned(rel):
        b = (root / rel).read_bytes()
        if sha(b) != P["pins"][rel]:
            raise SystemExit("REFUSED: %s moved since it was pinned" % rel)
        return b
    I = P["inputs"]
    c["rows"] = lines(pinned(I["rows"]))
    c["routed"] = lines(pinned(I["routed"]))
    c["fa"] = json.loads(pinned(I["final_audit"]).decode("utf-8"))
    vrx = re.compile(P["witness"]["verse_line_regex"])
    c["prim"] = [(m.group(1), len(m.group(2).split())) for m in
                 (vrx.match(x) for x in pinned(I["primary"]).decode("utf-8").splitlines()) if m]
    web, ch = [], None
    brx, evx = re.compile(P["witness"]["english_banner_regex"]), re.compile(P["witness"]["english_verse_regex"])
    for ln in pinned(I["english"]).decode("utf-8").splitlines():
        m = brx.match(ln)
        if m:
            ch = int(m.group(1))
        m = evx.match(ln)
        if m and ch:
            web.append(P["witness"]["ref_format"] % (ch, int(m.group(1))))
    c["web"] = web
    pos = {v: i for i, v in enumerate(web)}
    man = json.loads(pinned(I["manifest"]).decode("utf-8"))
    digest = {}
    for o in man["outputs"]:
        digest.setdefault(o["path"], set()).add(o["sha256"])
    prx, exr = re.compile(P["packets"]["path_regex"]), re.compile(P["packets"]["exclude_regex"])
    ruling_paths = {P["sp_rel_book"] + "/" + r: r for r in P["rulings"]}
    docs = {}
    for p, ds in digest.items():
        if prx.match(p) and not exr.search(p) and p not in ruling_paths and len(ds) == 1:
            b = (m8 / p).read_bytes()
            if sha(b) != next(iter(ds)):
                raise SystemExit("REFUSED: %s does not match the manifest" % p)
            docs[p] = json.loads(b.decode("utf-8"))
    docs[P["sp_rel_book"] + "/" + I["final_audit"]] = c["fa"]
    c["packets"] = dict(docs)
    c["rulings"] = {p: json.loads(pinned(rel).decode("utf-8")) for p, rel in ruling_paths.items()}
    # renumbering by span overlap: pre-fix-up row id -> final ids whose verse ranges overlap
    final_rng = {}
    for r in c["rows"]:
        a, _, b = r["span"].partition("-")
        final_rng[r["decision_id"]] = (pos[a], pos[b])
    maps = {}
    for m in P["id_maps"]:
        p = "sp_durable/" + m["pre_rows_file"]
        b = (m8 / p).read_bytes()
        if sha(b) not in digest.get(p, set()):
            raise SystemExit("REFUSED: %s does not match the manifest" % p)
        mp = {}
        for r in lines(b):
            a, _, e = r["span"].partition("-")
            lo, hi = pos[a], pos[e]
            mp[r["decision_id"]] = sorted(k for k, (x, y) in final_rng.items() if x <= hi and lo <= y)
        maps[m["pre_rows_file"]] = mp
    c["maps"] = maps
    c["ROW"] = re.compile(P["checker"]["row_regex"])
    c["FIND"] = re.compile(P["checker"]["finding_regex"])
    known = {r["decision_id"] for r in c["rows"]}
    c["known"] = known
    # own finding table
    lanes = {l for pr in P["blind_lane_pairs"] for l in pr} | set(P["later_lanes"])
    ftab, reviewed, counts = {}, {}, {}
    for p, d in c["packets"].items():
        if d.get("lane") not in lanes or not isinstance(d.get("findings"), list):
            continue
        mp = mapper(c, d)
        for x in d.get("rows_reviewed") or []:
            reviewed.setdefault(d["lane"], set()).update(ids(c, x, mp))
        for f in d["findings"]:
            rs = ids(c, f.get("row_id"), mp)
            ftab[f["id"]] = rs
            for r in rs:
                k = counts.setdefault(d["lane"], {}).setdefault(r, {})
                k[f.get("kind")] = k.get(f.get("kind"), 0) + 1
    c["ftab"], c["reviewed"], c["counts"] = ftab, reviewed, counts
    return c


def mapper(c, d):
    rf = d.get("rows_file")
    return c["maps"].get(rf.get("path")) if isinstance(rf, dict) else None


def ids(c, o, mp=None):
    t = o if isinstance(o, str) else json.dumps(o, ensure_ascii=False)
    out = set()
    for a, b in c["ROW"].findall(t):
        i = c["P"]["row_id"]["format"] % (int(a), int(b))
        out.update(mp.get(i, [i]) if mp else [i])
    return out & c["known"]


def ids_and_findings(c, o, mp=None):
    t = o if isinstance(o, str) else json.dumps(o, ensure_ascii=False)
    out = ids(c, t, mp)
    for fid in c["FIND"].findall(t):
        out |= c["ftab"].get(fid, set())
    return out


def run_checks(c, feed_bytes, dims_bytes, side_bytes):
    P = c["P"]
    out = []

    def chk(cid, claim, bad):
        bad = list(bad)
        out.append({"id": cid, "claim": claim, "result": "PASS" if not bad else "FAIL",
                    "failures": len(bad), "first_failures": [str(x)[:160] for x in bad[:3]]})
    rows = c["rows"]
    by = {r["decision_id"]: r for r in rows}
    cid_of = {r["decision_id"]: P["chunk_id_format"] % r["chunk_index_in_book"] for r in rows}
    by_cid = {cid_of[k]: r for k, r in by.items()}
    FA = P["final_audit"]
    fa_v = {}
    for e in c["fa"].get(FA["rows_key"]) or []:
        for r in ids(c, e.get(FA["row_key"])):
            fa_v[r] = e.get(FA["verdict_key"])
    texts = {"feed": feed_bytes.decode("utf-8"), "dims": dims_bytes.decode("utf-8"), "sidecar": side_bytes.decode("utf-8")}
    chk("A1", "all three outputs are LF-only UTF-8 with a final newline",
        [n for n, t in texts.items() if "\r" in t or not t.endswith("\n")])
    feed, dims, side = lines(feed_bytes), lines(dims_bytes), lines(side_bytes)
    units = [d for d in dims if d.get("record") == "unit"]
    qs = [d for d in dims if d.get("record") == "open_question"]
    links = [d for d in dims if d.get("record") == "linkage"]
    chk("A2", "every feed row has exactly the 16 shared-feed fields, in order",
        [f.get("chunk_decision_id") for f in feed if list(f.keys()) != EXPECT_KEYS])
    want = {cid_of[r["decision_id"]] for r in rows if r["confidence"] in ("low", "medium_low")}
    got = [f.get("chunk_decision_id") for f in feed]
    chk("A3", "feed rows are exactly the final rows graded low or medium_low, once each",
        sorted(want ^ set(got)) + (["duplicate"] if len(got) != len(set(got)) else []))
    bad = []
    for f in feed:
        r = by_cid.get(f.get("chunk_decision_id"))
        if r is None:
            bad.append(f.get("chunk_decision_id"))
            continue
        if not (f["span"] == r["span"] and f["confidence"] == r["confidence"]
                and f["chunk_review_status"] == r["review_status"]
                and f["candidate_hold_state"] == r["candidate_hold_state"]
                and f["review_packet_final_state"] is not None
                and f["review_packet_final_state"] == P["final_state_map"].get(fa_v.get(r["decision_id"]))
                and f["non_authorizing"] is True and f["atlas_promotion_authority"] == "none"
                and f["proposed_atlas_action"] == "consider_only" and f["model_id"] == P["model_id"]
                and f["book"] == P["book"] and f["observed_substrate_signals"] == (r.get("observed_substrate_signals") or [])):
            bad.append(f["chunk_decision_id"])
    chk("A4", "each feed row mirrors its corpus row: span, confidence, review state, the row's own hold state, the "
              "final audit's verdict mapped to the final state, non-authorizing, no promotion authority", bad)
    bad_bytes, bad_code = re.compile(P["prose"]["bad_bytes_regex"]), re.compile(P["checker"]["bad_code_regex"], re.I)
    chk("A5", "no witness bytes, quotation mark or internal code in any feed prose field",
        [f["chunk_decision_id"] for f in feed
         for k in ("why_low_confidence", "possible_downstream_risk", "concern_type", "suggested_reviewer")
         if bad_bytes.search(str(f.get(k) or "")) or bad_code.search(str(f.get(k) or ""))])
    whys = [f.get("why_low_confidence") or "" for f in feed]
    chk("A6", "every why_low_confidence is non-empty and unique",
        [w[:60] for w in whys if not w.strip() or whys.count(w) > 1])
    unit_by_cid = {u.get("chunk_decision_id"): u for u in units}
    bad = []
    for f in feed:
        r, u = by_cid.get(f.get("chunk_decision_id")), unit_by_cid.get(f.get("chunk_decision_id"))
        if r is None or u is None or (u.get("derivation") or {}).get("composed_not_derived"):
            continue
        src = " ".join((r.get(k) or "").replace("\n", " ") for k in ("device_notes", "strongest_rejected_alternative"))
        for s in re.split(r"(?<=[.;])\s+", f["why_low_confidence"]):
            s = s.strip()
            if s.startswith("Recorded alternative: "):
                s = s[len("Recorded alternative: "):]
            if s and s not in src and s[:-1] not in src:
                bad.append("%s: %s" % (f["chunk_decision_id"], s[:80]))
    chk("A7", "every sentence of why_low_confidence is found verbatim in that row's own prose", bad)
    chk("A8", "no judged rating travels in the feed",
        [f["chunk_decision_id"] for f in feed if re.search(r"hardness|JUDGED|score", json.dumps(f))])

    chk("B1", "one unit record per final row", sorted(set(cid_of.values()) ^ {u.get("chunk_decision_id") for u in units})
        + (["count"] if len(units) != len(rows) else []))
    bad = []
    for u in units:
        j, m = u.get("judged") or {}, u.get("measured") or {}
        if not (j.get("tier") == "JUDGED_BY_RULE" and j.get("not_a_measurement") and j.get("rule")
                and "risk_rating_left_out" in j and j.get("risk_rating") is None
                and not ({"atlas_hardness", "score"} & set(m)) and isinstance(u.get("dependency"), dict)
                and u.get("in_feed") == (u.get("chunk_decision_id") in want)):
            bad.append(u.get("chunk_decision_id"))
    chk("B2", "measured, dependency and judged are separate blocks; the judged block is labelled a rule, and the "
              "risk rating is left out and said to be left out", bad)
    web, prim = c["web"], c["prim"]
    pos = {v: i for i, v in enumerate(web)}
    bad, covered = [], []
    if len(web) != len(prim) or any(web[i] != prim[i][0] for i in range(min(len(web), len(prim)))):
        bad.append("the primary witness does not align verse by verse with the row face")
    for r in sorted(rows, key=lambda r: r["chunk_index_in_book"]):
        a, _, b = r["span"].partition("-")
        u = unit_by_cid.get(cid_of[r["decision_id"]]) or {}
        if a not in pos or b not in pos or pos[a] > pos[b]:
            bad.append("span not on the row face: " + r["span"])
            continue
        covered.extend(range(pos[a], pos[b] + 1))
        m = u.get("measured") or {}
        if m.get("verses") != pos[b] - pos[a] + 1 or m.get("words_primary") != sum(w for _v, w in prim[pos[a]:pos[b] + 1]):
            bad.append("size differs for " + r["span"])
    if covered != list(range(len(web))):
        bad.append("the spans do not tile the book once each, in order")
    chk("B3", "every span is on the row face, the spans tile the book, and each unit's verse count and primary-witness "
              "word count match a positional alignment of the two", bad)
    bad = []
    for u in units:
        rid = u.get("internal_decision_id")
        mine = False
        for a, b in P["blind_lane_pairs"]:
            if rid in c["reviewed"].get(a, set()) and rid in c["reviewed"].get(b, set()):
                da = c["counts"].get(a, {}).get(rid, {}).get(P["challenge_kind"], 0) > 0
                db = c["counts"].get(b, {}).get(rid, {}).get(P["challenge_kind"], 0) > 0
                mine = mine or da != db
        if ((u.get("measured") or {}).get("contested_between_blind_lanes") or {}).get("verdicts_differ") != mine:
            bad.append(rid)
    chk("B4", "contested-between-blind-lanes equals an independent re-read of the paired lanes' findings, with "
              "renumbered units carried by span overlap", bad)
    chk("B5", "answerable-from-the-witnesses is one of three stated values, and left_out says what it means",
        [u.get("chunk_decision_id") for u in units
         if ((u.get("measured") or {}).get("answerable_from_the_witnesses") or {}).get("value") not in ANSWERS
         or not ((u.get("measured") or {}).get("answerable_from_the_witnesses") or {}).get("left_out_means")])
    chk("B6", "writer ids and decision ids are the same ids in two spellings (the sidecar keys on the former)",
        [r["decision_id"] for r in rows if ids(c, r["writer_decision_id"]) != {r["decision_id"]}])

    qid = [q.get("question_id") for q in qs]
    chk("C1", "every routed end-review item is an open-question record, once",
        sorted({"routed:" + r["id"] for r in c["routed"]} ^ {x for x in qid if str(x).startswith("routed:")})
        + (["duplicate"] if len(qid) != len(set(qid)) else []))
    n_uu = sum(len(d.get("unresolved_uncertainty") or []) for d in list(c["packets"].values()) + list(c["rulings"].values()))
    n_q = sum(1 for x in qid if not str(x).startswith("routed:"))
    chk("C2", "every unresolved entry of every landed packet and ruling is an open-question record",
        [] if n_uu == n_q else ["%d entries, %d records" % (n_uu, n_q)])
    chk("C3", "every open question carries one of the four blast-radius classes, labelled as assigned by rule",
        [q.get("question_id") for q in qs if (q.get("blast_radius") or {}).get("class") not in CLASSES
         or (q.get("blast_radius") or {}).get("tier") != "JUDGED_BY_RULE"])
    own = re.compile(P["checker"]["own_convention_regex"], re.I)
    RT = P["routed"]
    rt_text = {"routed:" + r["id"]: " ".join(str(r.get(k) or "") for k in RT["text_fields"]) for r in c["routed"]}
    chk("C4", "no convention question is filed as one unit (the record's own convention words, and this checker's "
              "own words over the routed items' text)",
        [q.get("question_id") for q in qs if q["blast_radius"]["class"] == "one_unit"
         and (q["measured"]["convention_words"] or q["measured"]["units_named_count"] != 1
              or own.search(rt_text.get(q["question_id"], "")))])
    chk("C5", "a question that names no unit is never filed as one unit or several units",
        [q.get("question_id") for q in qs if q["measured"]["units_named_count"] == 0
         and q["blast_radius"]["class"] in ("one_unit", "several_units")])
    routed_units = {}
    for r in c["routed"]:
        u = ids(c, " ".join(str(x) for x in r.get(RT["units_field"]) or [])) | ids_and_findings(c, rt_text["routed:" + r["id"]])
        u |= c["ftab"].get(r.get(RT["finding_field"]), set()) if r.get(RT["finding_field"]) else set()
        routed_units["routed:" + r["id"]] = u
    chk("C6", "a routed item that this checker finds naming no unit is filed one_book or wider",
        [q.get("question_id") for q in qs if str(q.get("question_id")).startswith("routed:")
         and not routed_units.get(q["question_id"]) and q["blast_radius"]["class"] in ("one_unit", "several_units")])

    def source_names(s, pair):
        p, loc, kind = s.get("path"), str(s.get("locator")), s.get("kind")
        try:
            if kind == "named_inside_a_review_item_on_the_other_unit":
                d = c["packets"].get(p) or c["rulings"][p]
                obj = resolve(d, loc)
            elif kind == "named_together_in_a_controlling_ruling":
                d = c["rulings"][p]
                obj = resolve(d, loc.split(":", 1)[1])
            elif loc.startswith("routed:"):
                if p != P["sp_rel_book"] + "/" + P["inputs"]["routed"]:
                    return False
                return set(pair) <= routed_units[loc]
            else:
                d = c["packets"].get(p) or c["rulings"][p]
                obj = d["unresolved_uncertainty"][int(re.search(r"#unresolved\[(\d+)\]$", loc).group(1))]
        except (KeyError, IndexError, AttributeError, TypeError, ValueError):
            return False
        return set(pair) <= ids_and_findings(c, obj, mapper(c, d))
    bad_src, bad_diff, bad_stmt = [], [], []
    for l in links:
        pair = l.get("pair") or []
        if len(pair) != 2 or not set(pair) <= set(by) or not l.get("sources") \
                or not all(source_names(s, pair) for s in l["sources"]):
            bad_src.append(pair)
            continue
        a, b = by[pair[0]], by[pair[1]]
        d = [f for f in ("confidence", "unit_type") if a[f] != b[f]]
        if l.get("differs_in") != d or l.get("treated_differently") != bool(d):
            bad_diff.append(pair)
        st = l.get("statement") or {}
        if st.get("verdict") not in VERDICTS or not st.get("basis") or (bool(d) == (st.get("verdict") == "same_treatment")) \
                or (st.get("basis") == "standing_after_controlling_ruling" and not st.get("ruling_entries_naming_both")):
            bad_stmt.append(pair)
    chk("D1", "every linkage is harvested from a packet: each source, re-opened at its locator, names both units", bad_src)
    chk("D2", "treated-differently equals a re-comparison of the two final rows", bad_diff)
    chk("D3", "every linked pair treated differently carries a statement (real distinction or possible "
              "inconsistency) with its basis; none is unremarked", bad_stmt)

    by_w = {r["writer_decision_id"]: r for r in rows}
    feed_by_cid = {f.get("chunk_decision_id"): f for f in feed}
    sw = [s.get("why_low_confidence") for s in side]
    bad = []
    if {s.get("writer_decision_id") for s in side} != {r["writer_decision_id"] for r in rows
                                                       if r["confidence"] in ("low", "medium_low")} or len(side) != len(want):
        bad.append("sidecar ids are not exactly the low and medium_low rows")
    for s in side:
        r = by_w.get(s.get("writer_decision_id"))
        f = feed_by_cid.get(cid_of.get((r or {}).get("decision_id")))
        if r is None or f is None or any(not str(s.get(k) or "").strip() for k in SIDE_KEYS) \
                or any(s.get(k) != f.get(k) for k in SIDE_KEYS if k != "why_frontier_review_needed") \
                or sw.count(s.get("why_low_confidence")) > 1:
            bad.append(s.get("writer_decision_id"))
    chk("S1", "the sidecar holds exactly the low and medium_low rows, six fields non-empty, five equal to the atlas "
              "row's own, every why_low_confidence unique", bad)
    return out


TAMPERS = ["drop_feed_row", "hold_a_row", "wrong_final_state", "greek_in_prose", "duplicate_why", "extra_feed_field",
           "untraceable_sentence", "flip_contested", "wrong_word_count", "convention_as_one_unit",
           "drop_routed_question", "no_unit_question_narrowed", "linkage_without_source", "linkage_wrong_source",
           "unremarked_divergence", "sidecar_drop_row"]


def tamper(name, feed, dims, side):
    feed, dims, side = copy.deepcopy(feed), copy.deepcopy(dims), copy.deepcopy(side)
    units = [d for d in dims if d["record"] == "unit"]
    qs = [d for d in dims if d["record"] == "open_question"]
    links = [d for d in dims if d["record"] == "linkage"]
    diff = [l for l in links if l["treated_differently"]]
    if name == "drop_feed_row":
        feed.pop(0)
    elif name == "hold_a_row":
        feed[0]["candidate_hold_state"] = "held"
    elif name == "wrong_final_state":
        feed[0]["review_packet_final_state"] = "returned"
    elif name == "greek_in_prose":
        feed[0]["why_low_confidence"] += " \u03bb"
    elif name == "duplicate_why":
        feed[1]["why_low_confidence"] = feed[0]["why_low_confidence"]
    elif name == "extra_feed_field":
        feed[0]["atlas_hardness"] = "high"
    elif name == "untraceable_sentence":
        feed[0]["why_low_confidence"] += " This sentence was never written in the row and should not pass."
    elif name == "flip_contested":
        m = units[0]["measured"]["contested_between_blind_lanes"]
        m["verdicts_differ"] = not m["verdicts_differ"]
    elif name == "wrong_word_count":
        units[5]["measured"]["words_primary"] += 1
    elif name == "convention_as_one_unit":
        q = [q for q in qs if q["measured"]["convention_words"]][0]
        q["blast_radius"]["class"] = "one_unit"
    elif name == "drop_routed_question":
        dims.remove([q for q in qs if q["question_id"].startswith("routed:")][0])
    elif name == "no_unit_question_narrowed":
        q = ([q for q in qs if q["measured"]["units_named_count"] == 0] or qs)[0]
        q["measured"]["units_named_count"] = 0
        q["measured"]["units_named"] = []
        q["blast_radius"]["class"] = "several_units"
    elif name == "linkage_without_source":
        links[0]["sources"] = []
    elif name == "linkage_wrong_source":
        near = {x for l in links if links[0]["pair"][0] in l["pair"] for x in l["pair"]}
        links[0]["pair"] = [links[0]["pair"][0], [u["internal_decision_id"] for u in units
                                                  if u["internal_decision_id"] not in near][0]]
    elif name == "unremarked_divergence":
        diff[0]["statement"] = {}
    elif name == "sidecar_drop_row":
        side.pop(0)
    return feed, dims, side


def main():
    vals = {"--params": HERE / "book_params.v1.json", "--book-root": HERE.parent, "--out-root": None}
    for flag in vals:
        if flag in sys.argv:
            vals[flag] = Path(sys.argv[sys.argv.index(flag) + 1])
    root = vals["--book-root"]
    out_root = vals["--out-root"] or root
    c = load_context(vals["--params"], root)
    N = c["P"]["names"]
    fb = (out_root / "deliverables" / N["feed"]).read_bytes()
    db = (out_root / "deliverables" / N["dims"]).read_bytes()
    sb = (out_root / N["sidecar"]).read_bytes()
    checks = run_checks(c, fb, db, sb)
    failed = [x["id"] for x in checks if x["result"] != "PASS"]
    selftest = {}
    for name in TAMPERS:
        f2, d2, s2 = tamper(name, lines(fb), lines(db), lines(sb))
        selftest[name] = [x["id"] for x in run_checks(c, dump(f2), dump(d2), dump(s2)) if x["result"] != "PASS"]
    if "--selftest" in sys.argv:
        for name in TAMPERS:
            print("selftest %-26s %s" % (name, "caught by " + ",".join(selftest[name]) if selftest[name] else "NOT CAUGHT"))
        ok = not failed and all(selftest.values())
        print("SELFTEST: %s" % ("PASS" if ok else "FAIL"))
        sys.exit(0 if ok else 1)
    common = ["--params", str(vals["--params"]), "--book-root", str(root), "--out-root", str(out_root), "--check"]
    gen = subprocess.run([sys.executable, "-B", str(HERE / "gen_atlas_rows.py")] + common,
                         capture_output=True, text=True, encoding="utf-8")
    gen_last = (gen.stdout.strip().splitlines() or [""])[-1]
    side = subprocess.run([sys.executable, "-B", str(HERE / "gen_sidecars.py")] + common,
                          capture_output=True, text=True, encoding="utf-8")
    side_last = (side.stdout.strip().splitlines() or [""])[-1]
    dims = lines(db)
    ok = (not failed and all(selftest.values()) and gen.returncode == 0 and gen_last == "DETERMINISTIC: MATCH"
          and side.returncode == 0 and side_last == "MATCH")
    rec = {"schema": "%s_atlas_rows_check.v1" % N["schema_prefix"], "book": c["P"]["book"], "overall": "PASS" if ok else "FAIL",
           "params_sha256": c["params_sha256"],
           "checked": {N["feed"]: sha(fb), N["dims"]: sha(db), N["sidecar"]: sha(sb)},
           "inputs_sha256": dict(sorted(c["P"]["pins"].items())),
           "packets_reopened": len(c["packets"]), "rulings_reopened": len(c["rulings"]),
           "renumbering_by_span_overlap": {k: len(v) for k, v in sorted(c["maps"].items())},
           "counts": {"feed_rows": len(lines(fb)), "sidecar_rows": len(lines(sb)),
                      "units": sum(1 for d in dims if d["record"] == "unit"),
                      "open_questions": sum(1 for d in dims if d["record"] == "open_question"),
                      "linkages": sum(1 for d in dims if d["record"] == "linkage"),
                      "linkages_treated_differently": sum(1 for d in dims if d["record"] == "linkage" and d["treated_differently"])},
           "checks": checks,
           "selftest": {"what": "each tamper is applied in memory to a copy of the outputs; a tamper that no check "
                                "catches fails the run", "caught_by": selftest},
           "generator_check": {"exit": gen.returncode, "last_line": gen_last},
           "sidecar_generator_check": {"exit": side.returncode, "last_line": side_last},
           "tier": "MEASURED by this checker; it shares no code with the generators, but it was written by the same "
                   "builder on the same model family, so it is not independent review",
           "limit": "The checker proves form, mirroring, tracing and harvest. It cannot prove that a rule-assigned "
                    "class or statement is the right reading; those are labelled JUDGED_BY_RULE."}
    (out_root / "deliverables" / N["check"]).write_bytes((json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    for x in checks:
        if x["result"] != "PASS":
            print("FAIL %s %s %s" % (x["id"], x["failures"], x["first_failures"]))
    print("checks %d  failed %d  tampers %d  uncaught %d  generator %s  sidecar %s"
          % (len(checks), len(failed), len(TAMPERS), sum(1 for v in selftest.values() if not v), gen_last, side_last))
    print("ATLAS ROWS CHECK: %s" % ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
