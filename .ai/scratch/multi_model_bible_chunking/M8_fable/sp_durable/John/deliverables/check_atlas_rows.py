#!/usr/bin/env python3
"""Check a book's atlas candidate rows, dimensions record and sidecar (close-gate item 22). BOOK-AGNOSTIC.

This checker imports nothing from the generators. It reads the same parameter file (data only) and re-measures
from the pinned inputs by its own means: the primary and English witnesses are aligned by POSITION; the blind lanes'
verdicts and the landed severities are re-read from the packets; the witness zones are re-derived from the
secondary witness's own lines; every linkage source is re-opened at its locator and must name both units; the
routed items are re-read and tested with this file's own convention words.

Usage: check_atlas_rows.py [--params FILE] [--book-root DIR] [--out-root DIR] [--selftest]
       writes the check record named in the parameter file under --out-root; exit 0 only when every check passes,
       every tamper of the self-test is caught, and both generators' --check print MATCH.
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
BAD_CODE = re.compile(r"\bW\d+-\d+\b|\bE\d{1,2}\b|\bCWO\b|FIXUP|\bP13\b|\bOW-\d+|\.json|\bPR-\d+", re.I)
MY_CONVENTION = re.compile(r"convention|\bclass\b|\brule\b|\bpolicy\b", re.I)
CLASSES = {"one_unit", "several_units", "one_book", "campaign_wide"}
VERDICTS = {"same_treatment", "real_distinction", "possible_inconsistency_unruled"}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def lines(b):
    return [json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()]


def ids_in(o):
    """Unit ids by this checker's own reading: Wn-a; Wn-a followed by ,b,c (same part); Wn-a..Wn-b (same part)."""
    t = o if isinstance(o, str) else json.dumps(o, ensure_ascii=False)
    out = set()
    for m in re.finditer(r"\bW([1-9])-(\d{1,3})", t):
        part, n = m.group(1), int(m.group(2))
        out.add("W%s-%03d" % (part, n))
        rest = t[m.end():]
        r = re.match(r"\s*\.\.\s*W" + part + r"-(\d{1,3})", rest)
        if r:
            out |= {"W%s-%03d" % (part, k) for k in range(n, int(r.group(1)) + 1)}
        while True:
            c = re.match(r"\s*,\s*(\d{1,3})\b(?!\s*[:.]\d)", rest)
            if not c:
                break
            out.add("W%s-%03d" % (part, int(c.group(1))))
            rest = rest[c.end():]
    return out


def load_context(params_path, root):
    pb = Path(params_path).read_bytes()
    p = json.loads(pb.decode("utf-8"))
    m8 = root.parent.parent

    def pinned(rel):
        b = (root / rel).read_bytes()
        if sha(b) != p["pins"][rel]:
            raise SystemExit("REFUSED: %s moved since it was pinned" % rel)
        return b
    c = {"p": p, "params_sha256": sha(pb), "m8": m8}
    c["rows"] = lines(pinned(p["inputs"]["rows"]))
    c["routed"] = lines(pinned(p["inputs"]["routed"]))
    refre = re.compile(p["witness_format"]["primary_ref_regex"])
    prim = []
    for ln in pinned(p["inputs"]["primary_witness"]).decode("utf-8").splitlines():
        k, _, t = ln.partition("\t")
        if refre.match(k):
            prim.append((k, len(t.split())))
    sec = []
    for ln in pinned(p["checker"]["secondary_witness"]).decode("utf-8").splitlines():
        k, _, t = ln.partition("\t")
        if refre.match(k):
            sec.append((k, t))
    eng, ch = [], None
    for ln in pinned(p["inputs"]["english_witness"]).decode("utf-8").splitlines():
        m = re.match(p["witness_format"]["english_heading_regex"], ln)
        if m:
            ch = int(m.group(1))
        m = re.match(p["witness_format"]["english_verse_regex"], ln)
        if m and ch:
            eng.append(p["witness_format"]["ref_format"] % (ch, int(m.group(1))))
    c["prim"], c["sec"], c["eng"] = prim, sec, eng
    man = json.loads(pinned(p["inputs"]["manifest"]).decode("utf-8"))
    lane_re = re.compile(r"/final_(%s)_c\d\d_e\d+\.json$" % "|".join(p["packet_kinds"]["blind_lane"]["lanes"]))
    later_re = re.compile(p["packet_kinds"]["later_round"]["name_regex"][1:])
    c["lane_re"] = lane_re
    docs = {}
    for o in man["outputs"]:
        name = o["path"].split("/")[-1]
        if "final_message" in o["path"]:
            continue
        if lane_re.search("/" + o["path"]) or later_re.match(name):
            b = (m8 / o["path"]).read_bytes()
            if sha(b) != o["sha256"]:
                raise SystemExit("REFUSED: %s differs from the landed manifest" % o["path"])
            docs[o["path"]] = json.loads(b.decode("utf-8"))
    fa = p["final_audit"]
    c["audit_path"] = p["record_prefix"] + fa["path"]
    docs[c["audit_path"]] = json.loads(pinned(fa["path"]).decode("utf-8"))
    c["packets"] = docs
    c["rulings"], c["ruling_label"] = {}, {}
    for r in p["rulings"]:
        path = p["record_prefix"] + r["path"]
        c["rulings"][path] = json.loads(pinned(r["path"]).decode("utf-8"))
        c["ruling_label"][r["label"]] = path
    c["routed_path"] = p["record_prefix"] + p["inputs"]["routed"]
    return c


def run_checks(c, feed_bytes, dims_bytes, side_bytes):
    p = c["p"]
    out = []

    def chk(cid, claim, bad):
        bad = list(bad)
        out.append({"id": cid, "claim": claim, "result": "PASS" if not bad else "FAIL",
                    "failures": len(bad), "first_failures": [str(x)[:160] for x in bad[:3]]})
    rows = c["rows"]
    sel = set(p["selection"])
    by = {r["decision_id"]: r for r in rows}
    cid_of = {r["decision_id"]: p["chunk_id_format"] % r["chunk_index_in_book"] for r in rows}
    by_cid = {cid_of[k]: r for k, r in by.items()}
    texts = {"feed": feed_bytes.decode("utf-8"), "dims": dims_bytes.decode("utf-8"), "sidecar": side_bytes.decode("utf-8")}
    chk("A1", "all three outputs are LF-only UTF-8 with a final newline",
        [n for n, t in sorted(texts.items()) if "\r" in t or not t.endswith("\n")])
    feed, dims, side = lines(feed_bytes), lines(dims_bytes), lines(side_bytes)
    units = [d for d in dims if d.get("record") == "unit"]
    qs = [d for d in dims if d.get("record") == "open_question"]
    links = [d for d in dims if d.get("record") == "linkage"]
    chk("A2", "every feed row has exactly the 16 shared-feed fields, in order",
        [f.get("chunk_decision_id") for f in feed if list(f.keys()) != EXPECT_KEYS])
    want = {cid_of[r["decision_id"]] for r in rows if r["confidence"] in sel}
    got = [f.get("chunk_decision_id") for f in feed]
    chk("A3", "feed rows are exactly the final rows graded in the selection, once each",
        sorted(want ^ set(got)) + (["duplicate"] if len(got) != len(set(got)) else []))
    bad = []
    fc = p["feed_constants"]
    for f in feed:
        r = by_cid.get(f.get("chunk_decision_id"))
        if r is None:
            bad.append(f.get("chunk_decision_id"))
            continue
        state = p["review_state_map"].get(r["review_status"]) if r["candidate_hold_state"] is None else "held_candidate"
        if not (f["span"] == r["span"] and f["confidence"] == r["confidence"]
                and f["chunk_review_status"] == r["review_status"]
                and f["candidate_hold_state"] == r["candidate_hold_state"]
                and state is not None and f["review_packet_final_state"] == state
                and f["non_authorizing"] is True and f["atlas_promotion_authority"] == fc["atlas_promotion_authority"]
                and f["proposed_atlas_action"] == fc["proposed_atlas_action"] and f["model_id"] == fc["model_id"]
                and f["book"] == p["book"] and f["observed_substrate_signals"] == (r.get("observed_substrate_signals") or [])):
            bad.append(f["chunk_decision_id"])
    chk("A4", "each feed row mirrors its corpus row: span, confidence, review status, the row's own hold state, the "
              "final state mapped from the row's own fields, non-authorizing, no promotion authority", bad)
    bad_bytes = re.compile(p["witness_script_regex"] + "|[\"“”]")
    chk("A5", "no witness-script byte, quotation mark or internal code in any feed prose field",
        [f["chunk_decision_id"] for f in feed
         for k in ("why_low_confidence", "possible_downstream_risk", "concern_type", "suggested_reviewer")
         if bad_bytes.search(str(f.get(k) or "")) or BAD_CODE.search(str(f.get(k) or ""))])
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

    # units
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
    eng, prim = c["eng"], c["prim"]
    pos = {v: i for i, v in enumerate(eng)}
    bad, covered = [], []
    if len(eng) != len(prim):
        bad.append("witness verse counts differ: %d vs %d" % (len(eng), len(prim)))
    for r in sorted(rows, key=lambda r: r["chunk_index_in_book"]):
        a, _, b = r["span"].partition("-")
        m = (unit_by_cid.get(cid_of[r["decision_id"]]) or {}).get("measured") or {}
        if a not in pos or b not in pos or pos[a] > pos[b]:
            bad.append("span not on the English face: " + r["span"])
            continue
        covered.extend(range(pos[a], pos[b] + 1))
        if (m.get("span_primary") != "%s-%s" % (prim[pos[a]][0], prim[pos[b]][0]) or m.get("verses") != pos[b] - pos[a] + 1
                or m.get("words_primary") != sum(w for _v, w in prim[pos[a]:pos[b] + 1])):
            bad.append("primary span or size differs for " + r["span"])
    if covered != list(range(len(eng))):
        bad.append("the spans do not tile the book once each, in order")
    chk("B3", "every span exists on both witnesses, the spans tile the book, and each unit's primary span and size "
              "match an independent positional alignment", bad)
    seen = {}
    for path, d in c["packets"].items():
        m = c["lane_re"].search("/" + path)
        if not m:
            continue
        for it in d.get("items") or []:
            k = sorted(ids_in(str(it.get("row_id"))))
            if k:
                seen.setdefault(k[0], {}).setdefault(m.group(1), set()).add(it.get("verdict"))
    bad = []
    for u in units:
        s = seen.get(u.get("internal_decision_id")) or {}
        vals = [frozenset(v) for v in s.values()]
        mine = len(vals) >= 2 and any(v != vals[0] for v in vals)
        if ((u.get("measured") or {}).get("contested_between_blind_lanes") or {}).get("verdicts_differ") != mine:
            bad.append(u.get("internal_decision_id"))
    chk("B4", "contested-between-blind-lanes equals an independent re-read of the lanes' verdicts", bad)
    chk("B5", "answerable-from-the-witnesses is one of three stated values, and left_out says what it means",
        [u.get("chunk_decision_id") for u in units
         if ((u.get("measured") or {}).get("answerable_from_the_witnesses") or {}).get("value")
         not in ("a_witness_limit_is_stated", "seam_evidence_present_in_the_witness_layers", "left_out")
         or not ((u.get("measured") or {}).get("answerable_from_the_witnesses") or {}).get("left_out_means")])
    chk("B6", "writer ids and decision ids are the same ids in two spellings (the sidecar keys on the former)",
        [r["decision_id"] for r in rows if ids_in(r["writer_decision_id"]) != {r["decision_id"]}])
    ck = p["checker"]
    sec_refs = {k for k, _t in c["sec"]}
    absent = {k for k, _w in prim} - sec_refs
    bracketed, inside = set(), False
    for k, t in c["sec"]:
        if ck["bracket_open"] in t:
            inside = True
        if inside:
            bracketed.add(k)
        if ck["bracket_close"] in t:
            inside = False
    bad = []
    for u in units:
        a, _, b = u["span"].partition("-")
        verses = [v for v, _w in prim[pos[a]:pos[b] + 1]]
        z = (u.get("measured") or {}).get("witness_zone_verses") or {}
        expect = {}
        if [v for v in verses if v in absent]:
            expect[ck["zone_absent_in_secondary"]] = [v for v in verses if v in absent]
        if [v for v in verses if v in bracketed]:
            expect[ck["zone_bracketed_in_secondary"]] = [v for v in verses if v in bracketed]
        if z != expect:
            bad.append("%s %s" % (u["internal_decision_id"], sorted(set(z) ^ set(expect))))
    chk("B7", "witness-zone verses equal a re-derivation from the secondary witness's own lines (verses it does not "
              "print; verses inside its double brackets)", bad)
    sev = {r: {"high": 0, "medium": 0, "low": 0} for r in by}
    for path, d in c["packets"].items():
        if c["lane_re"].search("/" + path):
            for it in d.get("items") or []:
                k = sorted(ids_in(str(it.get("row_id"))))
                if k and it.get("verdict") == "challenge" and it.get("severity") in sev[k[0]]:
                    sev[k[0]][it["severity"]] += 1
        elif path == c["audit_path"]:
            for it in d.get(p["final_audit"]["rows_key"]) or []:
                k = sorted(ids_in(str(it.get(p["final_audit"]["unit_field"]))))
                for f in it.get(p["final_audit"]["findings_key"]) or []:
                    if k and f.get("severity") in sev[k[0]]:
                        sev[k[0]][f["severity"]] += 1
    chk("B8", "severities landed equal an independent re-count of blind-lane challenges and final-audit findings",
        [u["internal_decision_id"] for u in units if (u.get("measured") or {}).get("severities_landed") != sev[u["internal_decision_id"]]])

    # open questions
    qid = [q.get("question_id") for q in qs]
    chk("C1", "every routed end-review item is an open-question record, once",
        sorted({"routed:" + r["id"] for r in c["routed"]} ^ {x for x in qid if str(x).startswith("routed:")})
        + (["duplicate"] if len(qid) != len(set(qid)) else []))
    n_open = sum(len(d.get(k) or []) for d in list(c["packets"].values()) + list(c["rulings"].values())
                 for k in p["open_item_keys"])
    n_rec = sum(1 for x in qid if not str(x).startswith("routed:"))
    chk("C2", "every open entry of every landed packet and ruling is an open-question record",
        [] if n_open == n_rec else ["%d entries, %d records" % (n_open, n_rec)])
    chk("C3", "every open question carries one of the four blast-radius classes, labelled as assigned by rule",
        [q.get("question_id") for q in qs if (q.get("blast_radius") or {}).get("class") not in CLASSES
         or (q.get("blast_radius") or {}).get("tier") != "JUDGED_BY_RULE"])
    rt = {"routed:" + r["id"]: " ".join(str(r.get(k) or "") for k in ("id", "order", "decision")) for r in c["routed"]}
    chk("C4", "no convention question is filed as one unit (the record's own convention words, and this checker's "
              "own words over the routed items' text)",
        [q.get("question_id") for q in qs if q["blast_radius"]["class"] == "one_unit"
         and (q["measured"]["convention_words"] or q["measured"]["units_named_count"] != 1
              or MY_CONVENTION.search(rt.get(q["question_id"], "")))])
    chk("C5", "a question that names no unit is never filed as one unit or several units",
        [q.get("question_id") for q in qs if q["measured"]["units_named_count"] == 0
         and q["blast_radius"]["class"] in ("one_unit", "several_units")])
    chk("C6", "a routed item whose id names no unit is filed one_book or wider",
        [q.get("question_id") for q in qs if str(q.get("question_id")).startswith("routed:")
         and not re.search(r"W\d-\d", q["question_id"]) and q["blast_radius"]["class"] in ("one_unit", "several_units")])

    # linkages
    def source_names(s, pair):
        pth, loc, kind = s.get("path"), str(s.get("locator")), s.get("kind")
        try:
            if kind in ("named_inside_a_review_item_on_the_other_unit", "named_together_in_a_later_round_finding"):
                m = re.match(r"(\w+)\[(\d+)\]$", loc)
                obj = c["packets"][pth][m.group(1)][int(m.group(2))]
            elif kind == "named_together_in_a_controlling_ruling":
                label, _, rid = loc.partition(":")
                if c["ruling_label"][label] != pth:
                    return False
                obj = [e for e in c["rulings"][pth]["rulings"] if str(e.get("id")) == rid][0]
            elif loc.startswith("routed:"):
                if pth != c["routed_path"]:
                    return False
                obj = [{k: r.get(k) for k in ("order", "decision")} for r in c["routed"] if "routed:" + r["id"] == loc][0]
            else:
                m = re.search(r"#(\w+)\[(\d+)\]$", loc)
                obj = (c["packets"].get(pth) or c["rulings"][pth])[m.group(1)][int(m.group(2))]
        except (KeyError, IndexError, AttributeError, TypeError):
            return False
        return set(pair) <= ids_in(obj)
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

    # sidecar
    feed_by = {f["chunk_decision_id"]: f for f in feed}
    wid = {r["writer_decision_id"] for r in rows if r["confidence"] in sel}
    sids = [s.get("writer_decision_id") for s in side]
    chk("E1", "the sidecar holds exactly the selected rows, once each, keyed by writer_decision_id",
        sorted(wid ^ set(sids)) + (["duplicate"] if len(sids) != len(set(sids)) else []))
    chk("E2", "every sidecar row has the six fields non-empty, and five of them equal the feed row's",
        [s.get("writer_decision_id") for s in side if any(not str(s.get(k) or "").strip() for k in SIDE_KEYS)
         or any(s.get(k) != (feed_by.get(s.get("chunk_decision_id")) or {}).get(k) for k in SIDE_KEYS if k != "why_frontier_review_needed")])
    sw = [s.get("why_low_confidence") for s in side]
    chk("E3", "every sidecar why_low_confidence is unique", [w[:60] for w in sw if sw.count(w) > 1])
    return out


TAMPERS = ["drop_feed_row", "hold_a_row", "script_in_prose", "duplicate_why", "extra_feed_field",
           "untraceable_sentence", "flip_contested", "wrong_primary_span", "drop_zone", "inflate_severity",
           "convention_as_one_unit", "drop_routed_question", "routed_process_item_narrowed", "linkage_without_source",
           "linkage_wrong_source", "unremarked_divergence", "sidecar_drop_row", "sidecar_empty_field"]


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
    elif name == "script_in_prose":
        feed[0]["why_low_confidence"] += " λόγος"
    elif name == "duplicate_why":
        feed[1]["why_low_confidence"] = feed[0]["why_low_confidence"]
    elif name == "extra_feed_field":
        feed[0]["atlas_hardness"] = "high"
    elif name == "untraceable_sentence":
        feed[0]["why_low_confidence"] += " This sentence was never written in the row and should not pass."
    elif name == "flip_contested":
        m = units[0]["measured"]["contested_between_blind_lanes"]
        m["verdicts_differ"] = not m["verdicts_differ"]
    elif name == "wrong_primary_span":
        units[5]["measured"]["span_primary"] = "X.1.1-X.1.1"
    elif name == "drop_zone":
        [u for u in units if u["measured"]["witness_zone_verses"]][0]["measured"]["witness_zone_verses"] = {}
    elif name == "inflate_severity":
        units[0]["measured"]["severities_landed"]["high"] += 1
    elif name == "convention_as_one_unit":
        q = [q for q in qs if q["measured"]["convention_words"]][0]
        q["blast_radius"]["class"] = "one_unit"
    elif name == "drop_routed_question":
        dims.remove([q for q in qs if q["question_id"].startswith("routed:")][0])
    elif name == "routed_process_item_narrowed":
        q = [q for q in qs if q["question_id"].startswith("routed:") and not re.search(r"W\d-\d", q["question_id"])][0]
        q["blast_radius"]["class"] = "several_units"
        q["measured"]["units_named_count"] = 2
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
    elif name == "sidecar_empty_field":
        side[0]["why_frontier_review_needed"] = ""
    return feed, dims, side


def dump(objs):
    return "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in objs).encode("utf-8")


def main():
    def opt(flag, default):
        return Path(sys.argv[sys.argv.index(flag) + 1]) if flag in sys.argv else default
    params = opt("--params", HERE / "book_params.v1.json")
    root = opt("--book-root", HERE.parent)
    out_root = opt("--out-root", root)
    c = load_context(params, root)
    o = c["p"]["outputs"]
    fb, db, sb = ((out_root / o[k]).read_bytes() for k in ("feed", "dimensions", "sidecar"))
    checks = run_checks(c, fb, db, sb)
    failed = [x["id"] for x in checks if x["result"] != "PASS"]
    selftest = {}
    for name in TAMPERS:
        f2, d2, s2 = tamper(name, lines(fb), lines(db), lines(sb))
        selftest[name] = [x["id"] for x in run_checks(c, dump(f2), dump(d2), dump(s2)) if x["result"] != "PASS"]
    if "--selftest" in sys.argv:
        for name in TAMPERS:
            print("selftest %-30s %s" % (name, "caught by " + ",".join(selftest[name]) if selftest[name] else "NOT CAUGHT"))
        ok = not failed and all(selftest.values())
        print("SELFTEST: %s" % ("PASS" if ok else "FAIL"))
        sys.exit(0 if ok else 1)
    gens = {}
    for script in ("gen_atlas_rows.py", "gen_sidecars.py"):
        g = subprocess.run([sys.executable, "-B", str(HERE / script), "--params", str(params), "--book-root", str(root),
                            "--out-root", str(out_root), "--check"], capture_output=True, text=True, encoding="utf-8")
        gens[script] = {"exit": g.returncode, "last_line": (g.stdout.strip().splitlines() or [""])[-1]}
    dims = lines(db)
    ok = (not failed and all(selftest.values())
          and all(g["exit"] == 0 and g["last_line"].endswith("MATCH") and "DIFFERS" not in g["last_line"] for g in gens.values()))
    rec = {"schema": "%s_atlas_rows_check.v1" % c["p"]["schema_prefix"], "book": c["p"]["book"],
           "overall": "PASS" if ok else "FAIL",
           "checked": {o["feed"]: sha(fb), o["dimensions"]: sha(db), o["sidecar"]: sha(sb)},
           "params_sha256": c["params_sha256"],
           "inputs_sha256": dict(sorted(c["p"]["pins"].items())),
           "packets_reopened": len(c["packets"]), "rulings_reopened": len(c["rulings"]),
           "counts": {"feed_rows": len(lines(fb)), "sidecar_rows": len(lines(sb)),
                      "units": sum(1 for d in dims if d["record"] == "unit"),
                      "open_questions": sum(1 for d in dims if d["record"] == "open_question"),
                      "linkages": sum(1 for d in dims if d["record"] == "linkage"),
                      "linkages_treated_differently": sum(1 for d in dims if d["record"] == "linkage" and d["treated_differently"])},
           "checks": checks,
           "selftest": {"what": "each tamper is applied in memory to a copy of the outputs; a tamper that no check "
                                "catches fails the run", "caught_by": selftest},
           "generator_checks": gens,
           "tier": "MEASURED by this checker; it shares no code with the generators, but it was written by the same "
                   "builder on the same model family, so it is not independent review",
           "limit": "The checker proves form, mirroring, tracing, zone and severity re-derivation, and harvest. It cannot "
                    "prove that a rule-assigned class, statement or hardness is the right reading; those are labelled "
                    "JUDGED_BY_RULE."}
    (out_root / o["check_record"]).write_bytes((json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    for x in checks:
        if x["result"] != "PASS":
            print("FAIL %s %s %s" % (x["id"], x["failures"], x["first_failures"]))
    print("checks %d  failed %d  tampers %d  uncaught %d  generators %s"
          % (len(checks), len(failed), len(TAMPERS), sum(1 for v in selftest.values() if not v),
             {k: v["last_line"] for k, v in gens.items()}))
    print("ATLAS ROWS CHECK: %s" % ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
