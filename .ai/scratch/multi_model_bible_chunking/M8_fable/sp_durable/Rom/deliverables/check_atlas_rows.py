#!/usr/bin/env python3
"""Check one book's atlas rows, dimensions record and sidecar (close-gate item 22). Book-agnostic: see the parameters.

This checker imports nothing from the generators. It takes paths, digests and file formats from the same parameter
file and re-measures by its own means: row ids are carried between numberings by verse sets, the blind lanes' defects
are re-counted from the lens files, every linkage source is re-opened at its locator and must name both units, the
routed items are re-read and tested with the checker's own convention words, and each packet's assigned id epoch is
tested against the places where that packet writes an id beside its span.

Usage: check_atlas_rows.py [--params FILE] [--book-root DIR] [--out-root DIR] [--check]
       default    writes the check record; exit 0 only when every check passes, every tamper is caught and both
                  generators' --check print MATCH
       --check    does the same work, writes nothing, compares the record's bytes; the last line is MATCH or DIFFERS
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
CLASSES = {"one_unit", "several_units", "one_book", "campaign_wide"}
VERDICTS = {"same_treatment", "real_distinction", "possible_inconsistency", "inconsistency_carried_to_the_end_review"}
SIX = ("concern_type", "why_low_confidence", "why_frontier_review_needed", "possible_downstream_risk",
       "suggested_reviewer", "proposed_atlas_action")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def lines(b):
    return [json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()]


def dump(objs):
    return "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in objs).encode("utf-8")


def walk(o):
    if isinstance(o, str):
        return [o]
    if isinstance(o, dict):
        return [s for v in o.values() for s in walk(v)]
    if isinstance(o, list):
        return [s for v in o for s in walk(v)]
    return []


class Context:
    def __init__(self, p, root):
        self.p, self.root = p, root

        def pinned(e):
            b = (root / e["path"]).read_bytes()
            if sha(b) != e["sha256"]:
                raise SystemExit("REFUSED: %s moved since it was pinned" % e["path"])
            return b
        inp = p["inputs"]
        self.rows = lines(pinned(inp["rows"]))
        self.by = {r["decision_id"]: r for r in self.rows}
        self.cid = {r["decision_id"]: p["chunk_id_format"] % r["chunk_index_in_book"] for r in self.rows}
        self.routed = lines(pinned(inp["routed"]))
        self.verse_list, self.at = [], {}
        for ln in pinned(inp["primary_witness"]).decode("utf-8").splitlines():
            if ln.startswith(p["book"] + ".") and "\t" in ln:
                self.at[ln.split("\t")[0]] = len(self.verse_list)
                self.verse_list.append(ln.split("\t")[0])
        self.second = {ln.split("\t")[0] for ln in pinned(inp["secondary_witness"]).decode("utf-8").splitlines()
                       if ln.startswith(p["book"] + ".") and "\t" in ln}
        self.sets = {k: self.cover(r["span"]) for k, r in self.by.items()}
        self.epoch = {}
        for name, files in p["id_epochs"].items():
            self.epoch[name] = {}
            for f in files:
                for r in lines(pinned(f)):
                    vs = self.cover(r["span"])
                    self.epoch[name][r["decision_id"]] = (vs, {k for k, s in self.sets.items() if s & vs})
        self.docs = {d["path"]: (d, json.loads(pinned(d).decode("utf-8"))) for d in p["packets"]}
        self.own_id = re.compile(p["checker"]["own_row_id"], re.M)

    def cover(self, span):
        a, _, b = span.partition("-")
        return set(range(self.at[a], self.at[b or a] + 1))

    def ids(self, o, epoch):
        out = set()
        for s in walk(o):
            for m in self.own_id.finditer(s):
                out |= self.epoch[epoch].get("W%s-%s" % (m.group(1), m.group(2)), (0, set()))[1]
            for a, b, c, d in re.findall(r"(?:^|(?<=[^\d:.]))(\d+):(\d+)/(\d+):(\d+)(?!\d)", s):
                u, v = ("%s.%s.%s" % (self.p["book"], x, y) for x, y in ((a, b), (c, d)))
                if u in self.at and self.at.get(v) == self.at[u] + 1:
                    out |= {k for k, st in self.sets.items() if st & {self.at[u], self.at[v]}}
        return out


def run_checks(c, feed_b, dims_b, side_b):
    p, out = c.p, []

    def chk(cid, claim, bad):
        bad = list(bad)
        out.append({"id": cid, "claim": claim, "result": "PASS" if not bad else "FAIL", "failures": len(bad),
                    "first_failures": [str(x)[:160] for x in bad[:3]]})
    texts = [b.decode("utf-8") for b in (feed_b, dims_b, side_b)]
    chk("A1", "the three files are LF-only UTF-8 with a final newline",
        [i for i, t in enumerate(texts) if "\r" in t or not t.endswith("\n")])
    feed, dims, side = lines(feed_b), lines(dims_b), lines(side_b)
    units = [d for d in dims if d.get("record") == "unit"]
    qs = [d for d in dims if d.get("record") == "open_question"]
    links = [d for d in dims if d.get("record") == "linkage"]
    by_cid = {c.cid[k]: r for k, r in c.by.items()}
    u_by = {u.get("chunk_decision_id"): u for u in units}
    chk("A2", "every feed row has exactly the 16 shared-feed fields, in order",
        [f.get("chunk_decision_id") for f in feed if list(f) != EXPECT_KEYS])
    want = {c.cid[k] for k, r in c.by.items() if r["confidence"] in ("low", "medium_low")}
    got = [f.get("chunk_decision_id") for f in feed]
    chk("A3", "feed rows are exactly the final rows graded low or medium_low, once each",
        sorted(want ^ set(got)) + (["duplicate"] if len(got) != len(set(got)) else []))
    aud = {}
    for d, o in c.docs.values():
        if d["role"] == "audit":
            aud = {r["row"]: r["verdict"] for r in o["rows"]}
    bad = []
    for f in feed:
        r = by_cid.get(f.get("chunk_decision_id"))
        if r is None:
            bad.append("unknown")
            continue
        held = r["candidate_hold_state"] is not None
        state = p["final_state"].get("%s|%s|%s" % (r["review_status"], r["candidate_hold_state"], aud.get(r["decision_id"])))
        if not (f["span"] == r["span"] and f["confidence"] == r["confidence"] and f["chunk_review_status"] == r["review_status"]
                and f["candidate_hold_state"] == r["candidate_hold_state"] and f["review_packet_final_state"] == state
                and (held or state == "accepted_candidate") and f["non_authorizing"] is True
                and f["atlas_promotion_authority"] == "none" and f["proposed_atlas_action"] == "consider_only"
                and f["model_id"] == r["model_id"] and f["book"] == r["book"]
                and f["observed_substrate_signals"] == (r.get("observed_substrate_signals") or [])):
            bad.append(f["chunk_decision_id"])
    chk("A4", "each feed row mirrors its final row (span, confidence, review state, hold state, signals) and takes its "
              "final state from that row's landed state and the audit record", bad)
    script, code, quote = (re.compile(x) for x in (p["patterns"]["witness_script"], p["checker"]["own_bad_code"], p["checker"]["own_bad_quote"]))
    prose = [(f["chunk_decision_id"], k, str(f.get(k) or "")) for f in feed + side
             for k in ("why_low_confidence", "possible_downstream_risk", "concern_type", "suggested_reviewer", "why_frontier_review_needed")]
    chk("A5", "no witness script, double quotation mark or internal code in any prose field of the feed or the sidecar",
        ["%s %s" % (a, k) for a, k, t in prose if script.search(t) or code.search(t) or quote.search(t)])
    whys = [f.get("why_low_confidence") or "" for f in feed]
    chk("A6", "every why_low_confidence is non-empty and unique", [w[:60] for w in whys if not w.strip() or whys.count(w) > 1])
    fields = ("boundary_rationale", "strongest_rejected_alternative", "device_notes")
    prefixes = [p["prose"]["rival_prefix"], p["prose"]["rival_remark_prefix"]] + [x[1] for x in p["prose"]["frontier_fields"]]

    def untraced(text, r):
        src = " ".join((r.get(k) or "").replace("\n", " ") for k in fields)
        for x in prefixes:
            text = text.replace(x, " ")
        return [s for s in (x.strip() for x in re.split(r"(?<=[.;])\s+", text)) if s and s not in src and s[:-1] not in src]
    bad = []
    for f in feed:
        r, u = by_cid.get(f["chunk_decision_id"]), u_by.get(f["chunk_decision_id"])
        if r and u and not u["derivation"]["composed_not_transcribed"]:
            bad += ["%s: %s" % (f["chunk_decision_id"], s[:80]) for s in untraced(f["why_low_confidence"], r)]
    chk("A7", "every sentence of a transcribed why_low_confidence is found verbatim in that row's own prose", bad)
    chk("A8", "no judged rating travels in the feed",
        [f["chunk_decision_id"] for f in feed if re.search(r"hardness|JUDGED|score", json.dumps(f))])

    chk("B1", "one unit record per final row", sorted(set(c.cid.values()) ^ set(u_by)) + (["count"] if len(units) != len(c.rows) else []))
    chk("B2", "measured, dependency and judged are separate blocks; the judged block is labelled a rule, and the risk "
              "rating is left out and said to be left out",
        [u.get("chunk_decision_id") for u in units
         if not (u["judged"].get("tier") == "JUDGED_BY_RULE" and u["judged"].get("not_a_measurement") and u["judged"].get("rule")
                 and u["judged"].get("risk_rating") is None and u["judged"].get("risk_rating_left_out")
                 and sum(u["judged"]["points"].values()) == u["judged"]["score"]
                 and not ({"atlas_hardness", "score"} & set(u["measured"])) and isinstance(u.get("dependency"), dict)
                 and u.get("in_feed") == (u.get("chunk_decision_id") in want))])
    covered = [i for r in sorted(c.rows, key=lambda r: r["chunk_index_in_book"]) for i in sorted(c.sets[r["decision_id"]])]
    chk("B3", "the final spans tile the primary witness once, in order, and each unit's verse count and the verses the "
              "secondary witness lacks match a re-count",
        ([] if covered == list(range(len(c.verse_list))) else ["tiling"]) +
        [u["internal_decision_id"] for u in units
         if u["measured"]["verses"] != len(c.sets[u["internal_decision_id"]])
         or u["measured"]["witness_relation"]["verses_absent_from_the_secondary_witness"]
         != [c.verse_list[i] for i in sorted(c.sets[u["internal_decision_id"]]) if c.verse_list[i] not in c.second]])
    defect, landed = {k: set() for k in c.by}, {k: 0 for k in c.by}
    gone = {(d["part"], x["finding_id"]) for d, o in c.docs.values() if d["role"] == "boss" and d["round"] == "first"
            for x in o["rulings"] if x["disposition"] == p["dismissed_word"]}
    for d, o in c.docs.values():
        if d["role"] == "lens":
            for x in o["findings"]:
                for k in c.epoch[d["epoch"]][x["row_id"]][1]:
                    if x["kind"] == "DEFECT":
                        defect[k].add(d["lane"])
                    landed[k] += (d["part"], x["id"]) not in gone
    chk("B4", "contested-between-blind-lanes equals a re-read of which lanes raised a defect, and the landed severities "
              "sum to the findings the first ruling did not dismiss",
        [u["internal_decision_id"] for u in units
         if u["measured"]["contested_between_blind_lanes"]["one_lane_alone_raised_a_defect"] != (len(defect[u["internal_decision_id"]]) == 1)
         or sum(u["measured"]["severities_landed"].values()) != landed[u["internal_decision_id"]]])
    chk("B5", "answerable-from-the-witnesses is one of three stated values, and left_out says what it means",
        [u["chunk_decision_id"] for u in units if u["measured"]["answerable_from_the_witnesses"]["value"] not in
         ("a_witness_limit_is_stated", "device_evidence_stands_on_both_faces_of_the_onset_seam", "left_out")
         or not u["measured"]["answerable_from_the_witnesses"]["left_out_means"]])
    bad = []
    for r in c.rows:
        w, n = r["writer_decision_id"].rsplit("-", 1)
        if c.epoch[p["writer_decision_id_epoch"]].get("%s-%03d" % (w, int(n)), (None,))[0] != c.sets[r["decision_id"]]:
            bad.append(r["decision_id"])
    chk("B6", "each row's writer_decision_id names the same verses in the numbering it was written in", bad)

    qid = [q["question_id"] for q in qs]
    chk("C1", "every routed end-review item is a question record, once, and its open flag equals its status",
        sorted({"routed:" + r["id"] for r in c.routed} ^ {x for x in qid if x.startswith("routed:")})
        + (["duplicate"] if len(qid) != len(set(qid)) else [])
        + [r["id"] for r in c.routed for q in qs if q["question_id"] == "routed:" + r["id"]
           and q["open"] != (r["status"] == p["routed_open_status"])])
    loc = {(q["source"]["path"], q["source"]["locator"]) for q in qs}
    also = {x for q in qs for x in q["source"]["also_listed_at"]}
    n_bad = []
    ledger = {(x["path"], x["position"]) for r in c.routed for x in (r["source"], r.get("earlier") or {}) if x.get("position")}
    for path, (d, o) in c.docs.items():
        n_bad += [(path, i) for i in range(len(o.get("unresolved_uncertainty") or [])) if (path, "unresolved_uncertainty[%d]" % i) not in loc]
        e = p["end_review_list"]
        n_bad += [(path, e, i) for i in range(len(o.get(e) or [])) if (path, "%s[%d]" % (e, i)) not in loc
                  and "%s %s[%d]" % (path, e, i) not in also and (p["ledger_path_prefix"] + path, i + 1) not in ledger]
    chk("C2", "every unresolved entry and every end-review entry of every packet read is a question record, or is the "
              "source of a routed item, or is listed as a duplicate of one", n_bad)
    chk("C3", "every question carries one of the four blast-radius classes, labelled as assigned by rule",
        [q["question_id"] for q in qs if q["blast_radius"]["class"] not in CLASSES or q["blast_radius"]["tier"] != "JUDGED_BY_RULE"])
    rt = {"routed:" + r["id"]: " ".join(str(r.get(k) or "") for k in ("what", "why")) for r in c.routed}
    mine = re.compile(p["checker"]["own_convention_words"], re.I)
    chk("C4", "no convention question is filed as one unit (the record's own convention words, and this checker's own "
              "words over the routed items' text)",
        [q["question_id"] for q in qs if q["blast_radius"]["class"] == "one_unit"
         and (q["measured"]["convention_words"] or q["measured"]["units_named_count"] != 1 or mine.search(rt.get(q["question_id"], "")))])
    chk("C5", "a question that names no unit is never filed as one unit or several units",
        [q["question_id"] for q in qs if not q["measured"]["units_named"] and q["blast_radius"]["class"] in ("one_unit", "several_units")])

    def opened(s):
        """The entry a linkage source points at, and the epoch its ids are written in."""
        path, where, kind = s["path"], str(s["locator"]), s["kind"]
        if where.startswith("routed:"):
            r = next(x for x in c.routed if "routed:" + x["id"] == where)
            sp = r["source"]["path"]
            d, o = c.docs.get(sp[len(p["ledger_path_prefix"]):], ({}, {})) if sp.startswith(p["ledger_path_prefix"]) else ({}, {})
            lst, n = o.get(p["end_review_list"]) or [], r["source"].get("position")
            src = lst[n - 1] if lst and n else {}
            fid, extra = r["source"].get("source_id"), set()
            for d2, o2 in c.docs.values():
                for x in o2.get("findings") or [] if d2["role"] == "lens" and d2["part"] == r.get("part") else []:
                    if x["id"] == fid:
                        extra |= c.epoch[d2["epoch"]][x["row_id"]][1]
                for x in ((o2.get("corrections_in_order") or []) + (o2.get("fixup_orders") or [])
                          if d2["role"] == "boss" and d2["part"] == r.get("part") else []):
                    if fid in (x.get("from_findings") or []):
                        extra |= c.epoch[d2["epoch"]].get(x["row_id"], (0, set()))[1]
            return [r["what"], r["why"], src.get("row_id") if isinstance(src, dict) else None], d.get("epoch", p["default_epoch"]), extra
        m = re.fullmatch(r"(?:.*#)?(\w+)\[(\d+)\]", where)
        d, o = c.docs[path]
        if not m:
            return next(e for lst in o.values() if isinstance(lst, list) for e in lst
                        if isinstance(e, dict) and where == "%s:%s" % (d["label"], e.get("question_id"))), d["epoch"], set()
        e, extra = o[m.group(1)][int(m.group(2))], set()
        ep = p["entry_epochs"].get("%s %s[%s]" % (path, m.group(1), m.group(2)), d["epoch"])
        if isinstance(e, dict):
            rid = e.get("row_id") or e.get("row")
            extra |= c.epoch[ep].get(rid, (0, set()))[1] if isinstance(rid, str) else set()
            if e.get("finding_id"):
                for d2, o2 in c.docs.values():
                    for x in (o2.get("findings") or []) if d2["role"] == "lens" and d2["part"] == d.get("part") else []:
                        if x["id"] == e["finding_id"]:
                            extra |= c.epoch[d2["epoch"]][x["row_id"]][1]
                    for x in ((o2.get("corrections_in_order") or []) + (o2.get("fixup_orders") or [])
                              if d2["role"] == "boss" and d2["part"] == d.get("part") else []):
                        if e["finding_id"] in (x.get("from_findings") or []):
                            extra |= c.epoch[d2["epoch"]].get(x["row_id"], (0, set()))[1]
        return e, ep, extra
    bad_src, bad_diff, bad_stmt = [], [], []
    for x in links:
        pair = x.get("pair") or []
        try:
            good = len(pair) == 2 and x["sources"] and set(pair) <= set(c.by)
            for s in x["sources"]:
                if s["kind"] == "named_divergence":
                    nd = [n for n in p["named_divergences"] if n["source"] == s["locator"] and sorted(pair) in [sorted(q) for q in n["pairs"]]]
                    e = opened(s)[0]
                    good = good and nd and all(any(a in t for t in walk(e)) for n in nd for a in n["anchors"])
                else:
                    e, ep, extra = opened(s)
                    good = good and set(pair) <= c.ids(e, ep) | extra
        except (KeyError, IndexError, StopIteration, TypeError, AttributeError) as err:
            good = False
            pair = pair + [repr(err)]
        if not good:
            bad_src.append(pair)
            continue
        a, b = c.by[pair[0]], c.by[pair[1]]
        d = [f for f in ("confidence", "unit_type") if a[f] != b[f]]
        named = [n["matter"] for n in p["named_divergences"] if sorted(pair) in [sorted(q) for q in n["pairs"]]]
        st = x.get("statement") or {}
        if x["differs_in"] != d + named or x["treated_differently"] != bool(d + named):
            bad_diff.append(pair)
        by = st.get("by_matter") or []
        if st.get("verdict") not in VERDICTS or [m["matter"] for m in by] != d + named or any(not m.get("basis") or not m.get("sources") for m in by) \
                or bool(by) == (st.get("verdict") == "same_treatment"):
            bad_stmt.append(pair)
    chk("D1", "every linkage is harvested from a packet: each source, re-opened at its locator, names both units", bad_src)
    chk("D2", "treated-differently equals a re-comparison of the two final rows plus the named divergences", bad_diff)
    chk("D3", "every linked pair treated differently carries a statement, per matter, with its basis and source; none is "
              "unremarked", bad_stmt)
    tr = p["treatment_ruling"]
    body = next(e for e in c.docs[tr["path"]][1][tr["list"]] if e[tr["key"]] == tr["id"])[tr["field"]]
    unlike = body.split(tr["unlike_from"])[1].split(tr["distinct_from"])[0]
    in_unlike, seen = c.ids(unlike, c.docs[tr["path"]][0]["epoch"]), set()
    for x in links:
        if x["statement"].get("verdict") == "inconsistency_carried_to_the_end_review":
            seen |= set(x["pair"])
    chk("D4", "every row the whole-book ruling names among like rows treated differently with no stated reason stands in "
              "a linkage that says so", sorted(in_unlike - seen))

    tested = []
    beside = re.compile(r"(?:^|[^\w-])(W\d-\d{3})(?: \(| spans | holds )(?:%s\.)?(\d+)[:.](\d+)[-–](?:%s\.)?(?:(\d+)[:.])?(\d+)" % (p["book"], p["book"]))
    worse = []
    for path, (d, o) in sorted(c.docs.items()):
        hits = {k: 0 for k in c.epoch}
        n = 0
        for s in walk(o):
            for rid, a, b, a2, b2 in beside.findall(s):
                u, v = "%s.%s.%s" % (p["book"], a, b), "%s.%s.%s" % (p["book"], a2 or a, b2)
                if u in c.at and v in c.at and len({json.dumps(sorted(c.epoch[k].get(rid, (set(),))[0])) for k in c.epoch}) > 1:
                    n += 1
                    for k in c.epoch:
                        hits[k] += c.epoch[k].get(rid, (None,))[0] == set(range(c.at[u], c.at[v] + 1))
        if n:
            tested.append({"path": path, "assigned_epoch": d["epoch"], "places_that_tell_the_numberings_apart": n, "agree": hits})
            if hits[d["epoch"]] < max(hits.values()):
                worse.append(path)
    chk("E1", "no packet's assigned id epoch agrees less often with the spans it writes beside its ids than another epoch "
              "does", worse)

    s_ids = [s.get("decision_id") for s in side]
    chk("F1", "the sidecar has exactly the low and medium_low rows, once each, keyed by that row's writer_decision_id",
        sorted({k for k, r in c.by.items() if c.cid[k] in want} ^ set(s_ids)) + (["duplicate"] if len(s_ids) != len(set(s_ids)) else [])
        + [s["decision_id"] for s in side if s["decision_id"] in c.by and s["writer_decision_id"] != c.by[s["decision_id"]]["writer_decision_id"]])
    chk("F2", "all six sidecar fields are present and non-empty, and five equal the atlas row's",
        [s.get("decision_id") for s in side if any(not str(s.get(k) or "").strip() for k in SIX)
         or any(s.get(k) != f.get(k) for f in feed if f["chunk_decision_id"] == s.get("chunk_decision_id") for k in SIX if k != "why_frontier_review_needed")])
    sw = [s.get("why_low_confidence") for s in side]
    chk("F3", "every sidecar why_low_confidence is unique", [str(w)[:60] for w in sw if sw.count(w) > 1])
    bad = []
    for s in side:
        t = s.get("why_frontier_review_needed") or ""
        if not t.startswith("Composed from measured facts: ") and s.get("decision_id") in c.by:
            bad += ["%s: %s" % (s["decision_id"], x[:80]) for x in untraced(t, c.by[s["decision_id"]])]
    chk("F4", "every transcribed why_frontier_review_needed is found verbatim in that row's own prose", bad)
    return out, tested


def tampers(p):
    """name -> function(feed, units, questions, linkages, side, dims) that breaks one thing in place."""
    script_char = next(chr(i) for i in range(0x80, 0x10000) if re.match(p["patterns"]["witness_script"], chr(i)) and chr(i).isalpha())

    def other(links, units):
        a = links[0]["pair"][0]
        near = {x for k in links if a in k["pair"] for x in k["pair"]}
        links[0]["pair"] = [a, next(u["internal_decision_id"] for u in units if u["internal_decision_id"] not in near)]

    def flip(u):
        m = u["measured"]["contested_between_blind_lanes"]
        m["one_lane_alone_raised_a_defect"] = not m["one_lane_alone_raised_a_defect"]
    diff = lambda L: next(x for x in L if x["treated_differently"])
    return {
        "drop_feed_row": lambda f, u, q, l, s, d: f.pop(0),
        "hold_a_row": lambda f, u, q, l, s, d: f[0].update(candidate_hold_state="held"),
        "assume_a_final_state": lambda f, u, q, l, s, d: f[0].update(review_packet_final_state="pending"),
        "witness_script_in_prose": lambda f, u, q, l, s, d: f[0].update(why_low_confidence=f[0]["why_low_confidence"] + " " + script_char),
        "duplicate_why": lambda f, u, q, l, s, d: f[1].update(why_low_confidence=f[0]["why_low_confidence"]),
        "extra_feed_field": lambda f, u, q, l, s, d: f[0].update(atlas_hardness="high"),
        "untraceable_sentence": lambda f, u, q, l, s, d: f[0].update(why_low_confidence=f[0]["why_low_confidence"] + " This sentence was never written in the row."),
        "flip_contested": lambda f, u, q, l, s, d: flip(u[0]),
        "wrong_landed_severity": lambda f, u, q, l, s, d: u[2]["measured"]["severities_landed"].update(invented=1),
        "rating_in_measured": lambda f, u, q, l, s, d: u[3]["measured"].update(atlas_hardness="high"),
        "convention_as_one_unit": lambda f, u, q, l, s, d: next(x for x in q if x["measured"]["convention_words"])["blast_radius"].update({"class": "one_unit"}),
        "no_unit_as_several": lambda f, u, q, l, s, d: next(x for x in q if not x["measured"]["units_named"])["blast_radius"].update({"class": "several_units"}),
        "drop_routed_question": lambda f, u, q, l, s, d: d.remove(next(x for x in q if x["question_id"].startswith("routed:"))),
        "drop_packet_question": lambda f, u, q, l, s, d: d.remove(next(x for x in q if not x["question_id"].startswith("routed:"))),
        "linkage_without_source": lambda f, u, q, l, s, d: l[0].update(sources=[]),
        "linkage_wrong_pair": lambda f, u, q, l, s, d: other(l, u),
        "unremarked_divergence": lambda f, u, q, l, s, d: diff(l).update(statement={}),
        "divergence_called_same": lambda f, u, q, l, s, d: diff(l).update(treated_differently=False, differs_in=[]),
        "drop_known_inconsistencies": lambda f, u, q, l, s, d: [d.remove(x) for x in l if x["statement"]["verdict"].startswith("inconsistency")],
        "drop_sidecar_row": lambda f, u, q, l, s, d: s.pop(),
        "empty_sidecar_field": lambda f, u, q, l, s, d: s[0].update(suggested_reviewer=""),
        "untraceable_frontier": lambda f, u, q, l, s, d: s[0].update(why_frontier_review_needed="This sentence stands in no row of the book."),
    }


def main():
    got = {"--params": HERE / "book_params.v1.json", "--book-root": HERE.parent, "--out-root": HERE.parent}
    for k in got:
        if k in sys.argv:
            got[k] = Path(sys.argv[sys.argv.index(k) + 1])
    pb = got["--params"].read_bytes()
    p, out_root = json.loads(pb.decode("utf-8")), got["--out-root"]
    c = Context(p, got["--book-root"])
    names = [p["outputs"][k] for k in ("feed", "dimensions", "sidecar")]
    data = [(out_root / n).read_bytes() for n in names]
    checks, tested = run_checks(c, *data)
    failed = [x["id"] for x in checks if x["result"] != "PASS"]
    caught = {}
    for name, fn in tampers(p).items():
        feed, dims, side = (lines(b) for b in data)
        feed, dims, side = copy.deepcopy(feed), copy.deepcopy(dims), copy.deepcopy(side)
        kinds = {k: [d for d in dims if d["record"] == k] for k in ("unit", "open_question", "linkage")}
        fn(feed, kinds["unit"], kinds["open_question"], kinds["linkage"], side, dims)
        caught[name] = [x["id"] for x in run_checks(c, dump(feed), dump(dims), dump(side))[0] if x["result"] != "PASS"]
    gens = {}
    for s in ("gen_atlas_rows.py", "gen_sidecars.py"):
        r = subprocess.run([sys.executable, "-B", str(HERE / s), "--params", str(got["--params"]), "--book-root", str(got["--book-root"]),
                            "--out-root", str(out_root), "--check"], capture_output=True, text=True, encoding="utf-8")
        gens[s] = {"exit": r.returncode, "last_line": (r.stdout.strip().splitlines() or [""])[-1]}
    ok = not failed and all(caught.values()) and all(g == {"exit": 0, "last_line": "MATCH"} for g in gens.values())
    dims = lines(data[1])
    rec = {"schema": p["schemas"]["check"], "book": p["book"], "overall": "PASS" if ok else "FAIL",
           "checked": {n: sha(b) for n, b in zip(names, data)}, "params_sha256": sha(pb), "packets_reopened": len(c.docs),
           "counts": {"feed_rows": len(lines(data[0])), "sidecar_rows": len(lines(data[2])),
                      "units": sum(d["record"] == "unit" for d in dims), "questions": sum(d["record"] == "open_question" for d in dims),
                      "linkages": sum(d["record"] == "linkage" for d in dims),
                      "linkages_treated_differently": sum(d["record"] == "linkage" and d["treated_differently"] for d in dims)},
           "checks": checks, "id_epoch_evidence": tested,
           "selftest": {"what": "each tamper is applied in memory to a copy of the outputs; a tamper that no check catches "
                                "fails the run", "caught_by": caught},
           "generator_checks": gens,
           "tier": "MEASURED by this checker. It shares no code with the generators, but it takes the same parameter file "
                   "and was written by the same builder on the same model family, so it is not independent review.",
           "limit": "The checker proves form, mirroring, tracing, id resolution and harvest. It cannot prove that a "
                    "rule-assigned class or statement is the right reading; those are labelled JUDGED_BY_RULE."}
    body = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    for x in checks:
        if x["result"] != "PASS":
            print("FAIL %s %s %s" % (x["id"], x["failures"], x["first_failures"]))
    print("checks %d  failed %d  tampers %d  uncaught %s  generators %s" % (
        len(checks), len(failed), len(caught), [k for k, v in caught.items() if not v], [g["last_line"] for g in gens.values()]))
    target = out_root / p["outputs"]["check"]
    if "--check" in sys.argv:
        try:
            same = target.read_bytes() == body
        except FileNotFoundError:
            same = False
        print("MATCH" if same and ok else "DIFFERS")
        sys.exit(0 if same and ok else 1)
    target.write_bytes(body)
    print("ATLAS ROWS CHECK: %s" % rec["overall"])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
