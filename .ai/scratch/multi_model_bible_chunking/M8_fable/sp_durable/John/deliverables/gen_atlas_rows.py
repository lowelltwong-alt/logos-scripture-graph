#!/usr/bin/env python3
"""Build a book's atlas candidate rows and the dimensions record the shared feed cannot hold (close-gate item 22).

BOOK-AGNOSTIC. Every book-specific name, path, digest, count and pattern is read from the parameter file
(book_params.v1.json); this script holds none. Two outputs, from pinned inputs only (every input digest is a
constant in the parameter file and is verified here):

  feed        one row per final row whose recorded confidence is in the parameter file's selection, in the 16 fields
              of the shared atlas feed, nothing added. Merging is the owner's act; this tool never reads the shared
              feed (it is not a pinned input), so the 16 field names are held here as a campaign constant.
  dimensions  four kinds of record, told apart by the field `record`:
                header         the input digests and the measured counts
                unit           one per final row, with MEASURED, DEPENDENCY and JUDGED kept in separate blocks
                open_question  one per routed end-review item and per open entry of a landed packet or ruling, each
                               with a blast-radius class
                linkage        one per pair of units that a landed packet, ruling or routed item names together,
                               with the two units' treatment compared and a statement on any difference

SELECTION IS MEASURED. candidate_hold_state and review_packet_final_state come from the row's own landed fields
(review_packet_final_state through the parameter file's review_state_map; an unmapped state is refused).
PROSE IS TRANSCRIBED from the row's own sentences, filtered so that no witness-script byte, no double quotation
mark, no internal code and no process talk travels; possible_downstream_risk is COMPOSED from measured facts.
LINKAGES ARE CO-MENTION ONLY, harvested by unit id (a list `Wn-a,b,c` and a range `Wn-a..Wn-b` are read as the
ids they abbreviate); a cross-reference written only as chapter and verse is not harvested.

Usage: gen_atlas_rows.py [--params FILE] [--book-root DIR] [--out-root DIR] [--check]
       --params     default: book_params.v1.json beside this script
       --book-root  where inputs are read (default: the parent of this script's directory)
       --out-root   where outputs are written (default: the same as --book-root)
       --check      rebuilds and compares bytes only, writing nothing; prints DETERMINISTIC: MATCH
No clock, no randomness, no directory scan: every input is a named path or a path read from the landed manifest.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FEED_KEYS = ["model_id", "book", "span", "chunk_decision_id", "confidence", "observed_substrate_signals",
             "review_packet_final_state", "chunk_review_status", "candidate_hold_state", "non_authorizing",
             "concern_type", "why_low_confidence", "possible_downstream_risk", "suggested_reviewer",
             "proposed_atlas_action", "atlas_promotion_authority"]
QUOTE = re.compile("[\"“”]")
TOKEN = re.compile(r"\bW\d+-\d+\b|\bW\d+#\d+|\bE\d{1,2}\b|\bS\d-\d+|\bCWO\b|FIXUP|\bP13\b|\bOW-\d+|\.jsonl?\b|\bTRIAGE\b"
                   r"|\bPR-\d+|\bTF-\d+|\bCTL-\d+|\bBOSS_[A-Z]\b|end review|device item|fix-up|fixup|fix round", re.I)
SENT = re.compile(r"(?<=[.;])\s+")
MIN_SENTENCE = 40
UNITREF = re.compile(r"\bW([1-9])-(\d{1,3})((?:\s*,\s*\d{1,3}\b(?!\s*[:.]\d))*)(?:\s*\.\.\s*W\1-(\d{1,3}))?")
CAMPAIGN = (r"\bcampaign\b|method record|other books?\b|every book|cross-book|later books?\b|next book"
            r"|next generation|validator|toolkit|\bsuite\b|\bschema\b|shared feed|all books")
CONVENTION = (r"\bconvention|\bclass\b|\brules?\b|\bpolicy\b|\bstrategy\b|tier word|tier grammar"
              r"|vocabulary|every row|all rows|each row|\bcorpus\b|book-wide|whole book|\binventory\b"
              r"|unit_type|numbering|\bregister\b")
LIMIT = re.compile(r"single[- ]witness|no lemma|no morphology|NOT_TESTABLE|not testable"
                   r"|cannot be (?:settled|answered|decided|tested|verified|measured)"
                   r"|not (?:in|among) the pinned|outside the pinned|no second witness"
                   r"|witness(?:es)? (?:do|does) not|carries no (?:lemma|morphology|mark)", re.I)
FLAG = re.compile(r"inconsisten|differently|asymmetr|\bunlike\b|not the same|\buneven|\bwhereas\b", re.I)
PAIR_CAP = 6
CLASS_ORDER = ("one_unit", "several_units", "one_book", "campaign_wide")
JUDGED_RULE = ("low confidence 2, medium_low 1; the blind lanes' verdicts differ 1; any finding of severity medium or "
               "high landed 1; the onset seam does not carry evidence on both faces 1; named by a routed open "
               "question 1; span holds a verse of a witness zone, or the unit's language differs from a neighbour's "
               "or is mixed 1; high at 4, medium at 2")
STATEMENT_RULE = ("applies only where the two units differ in recorded confidence or unit_type. "
                  "real_distinction/standing_after_controlling_ruling: a controlling ruling entry or routed item that "
                  "names at most %d units names both, and the difference stands in the final rows. "
                  "possible_inconsistency_unruled: no such entry, and a source that names both uses a word of "
                  "divergence. real_distinction/different_recorded_kind: only unit_type differs. "
                  "real_distinction/no_packet_alleges_inconsistency: grades differ, no source that names both uses a "
                  "word of divergence, and the final audit's verdicts on the two rows are recorded beside it." % PAIR_CAP)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def jl(b):
    return [json.loads(l) for l in b.decode("utf-8").splitlines() if l.strip()]


def flat(o):
    return json.dumps(o, ensure_ascii=False, sort_keys=True)


def dump(objs):
    return "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in objs).encode("utf-8")


def norm_id(s):
    m = re.match(r"^W(\d+)-(\d{1,3})$", str(s or "").strip())
    return "W%s-%03d" % (m.group(1), int(m.group(2))) if m else None


def unit_ids(text, known):
    """Unit ids written in text: Wn-a, the list Wn-a,b,c and the range Wn-a..Wn-b, kept only if a final row has the id."""
    out = set()
    for m in UNITREF.finditer(text):
        part, first = m.group(1), int(m.group(2))
        nums = [first] + [int(x) for x in re.findall(r"\d{1,3}", m.group(3) or "")]
        if m.group(4):
            nums += list(range(first, int(m.group(4)) + 1))
        out |= {"W%s-%03d" % (part, n) for n in nums}
    return sorted(out & known)


def get_path(obj, path):
    """Values at a key path; '*' walks every key of a dict in sorted order and yields (key, value)."""
    found = [(None, obj)]
    for seg in path:
        nxt = []
        for name, o in found:
            if seg == "*":
                nxt += [(k, o[k]) for k in sorted(o)] if isinstance(o, dict) else []
            elif isinstance(o, dict) and seg in o:
                nxt.append((name, o[seg]))
        found = nxt
    return found


def refs_of(v):
    if isinstance(v, dict):
        return sorted(v)
    if isinstance(v, list):
        return [x for x in v if isinstance(x, str)]
    return []


class Book:
    def __init__(self, params_path, book_root):
        self.pb = Path(params_path).read_bytes()
        self.p = json.loads(self.pb.decode("utf-8"))
        self.root = Path(book_root)
        self.m8 = self.root.parent.parent
        p = self.p
        self.ref_re = re.compile(p["witness_format"]["primary_ref_regex"])
        self.script = re.compile(p["witness_script_regex"])
        self.campaign = re.compile("|".join([CAMPAIGN] + p.get("campaign_extra_words", [])), re.I)
        self.convention = re.compile("|".join([CONVENTION] + p.get("convention_extra_words", [])), re.I)
        self.select = set(p["selection"])

    def pinned(self, rel):
        b = (self.root / rel).read_bytes()
        if rel not in self.p["pins"] or sha(b) != self.p["pins"][rel]:
            raise SystemExit("REFUSED: %s moved since it was pinned (or is not pinned)" % rel)
        return b

    def rec(self, rel):
        return self.p["record_prefix"] + rel

    def vref(self, s):
        m = self.ref_re.match(s or "")
        return (int(m.group(1)), int(m.group(2))) if m else None

    def ref(self, cv):
        return self.p["witness_format"]["ref_format"] % cv

    def to_primary(self, cv):
        c, v = cv
        for z in self.p["numbering"]["english_to_primary"]:
            if c == z["chapter"] and z["verse_from"] <= v <= z["verse_to"]:
                return (z["to_chapter"], v + z["verse_offset"])
        return cv


def clean_sentences(bk, text, limit):
    """Sentences of the row's own prose that can travel. Returns (kept, filtered, capped, short).

    filtered: carries a witness-script character, a double quotation mark, an internal code or process talk.
    short: under MIN_SENTENCE characters. capped: usable but past this field's limit. Sentences the row marks
    INFERRED are taken first, in their own order."""
    usable, filtered, short = [], 0, 0
    for s in SENT.split((text or "").replace("\n", " ")):
        s = s.strip()
        if not s:
            continue
        if bk.script.search(s) or QUOTE.search(s) or TOKEN.search(s):
            filtered += 1
            continue
        if len(s) < MIN_SENTENCE:
            short += 1
            continue
        usable.append(s if s[-1] in ".;" else s + ".")
    ordered = [s for s in usable if "INFERRED" in s] + [s for s in usable if "INFERRED" not in s]
    return ordered[:limit], filtered, max(0, len(ordered) - limit), short


def blast(bk, text, n_rows, qid):
    camp = sorted({m.group(0).lower() for m in bk.campaign.finditer(text)})
    conv = sorted({m.group(0).lower() for m in bk.convention.finditer(text + " " + qid)})
    if qid.startswith("routed:") and not UNITREF.search(qid):
        conv.append("routed id names no unit")
    if camp:
        cls = "campaign_wide"
    elif conv or n_rows == 0 or n_rows >= 8:
        cls = "one_book"
    elif n_rows >= 2:
        cls = "several_units"
    else:
        cls = "one_unit"
    return cls, camp, conv


def open_text(u):
    if isinstance(u, dict) and isinstance(u.get("item"), dict):
        u = u["item"]
    if isinstance(u, dict):
        parts = [str(u.get(k) or "") for k in ("what", "why_it_matters") if u.get(k)]
        return " ".join(parts) if parts else flat(u)
    return str(u)


def build(bk):
    p = bk.p
    rows = jl(bk.pinned(p["inputs"]["rows"]))
    order = sorted(rows, key=lambda r: r["chunk_index_in_book"])
    known = {r["decision_id"] for r in rows}
    by_id = {r["decision_id"]: r for r in rows}
    cid = {r["decision_id"]: p["chunk_id_format"] % r["chunk_index_in_book"] for r in rows}
    schema_dim = "%s_atlas_dimensions.v1" % p["schema_prefix"]
    inv = json.loads(bk.pinned(p["inputs"]["inventory"]).decode("utf-8"))
    marks = json.loads(bk.pinned(p["inputs"]["marks"]).decode("utf-8"))
    src = {"inventory": inv, "marks": marks}
    nb = p["numbering"]
    stmt = [v for _n, v in get_path(inv, nb["statement_path"])]
    face = [v for _n, v in get_path(inv, nb["face_path"])]
    if not stmt or not str(stmt[0]).startswith(nb["statement_prefix"]) or face != [nb["face"]]:
        raise SystemExit("REFUSED: the device inventory's numbering sentence is not the one this tool converts by")

    # witnesses: the primary's words per verse, the English witness's verse order
    prim_words = {}
    for line in bk.pinned(p["inputs"]["primary_witness"]).decode("utf-8").splitlines():
        k, _, t = line.partition("\t")
        if bk.vref(k):
            prim_words[bk.vref(k)] = len(t.split())
    eng, ch = [], None
    for line in bk.pinned(p["inputs"]["english_witness"]).decode("utf-8").splitlines():
        m = re.match(p["witness_format"]["english_heading_regex"], line)
        if m:
            ch = int(m.group(1))
            continue
        m = re.match(p["witness_format"]["english_verse_regex"], line)
        if m and ch:
            eng.append((ch, int(m.group(1))))
    eng_pos = {cv: i for i, cv in enumerate(eng)}

    # device map, counted seam marks, recorded-only marks, witness zones (all on the primary face)
    dev = {}
    for spec in p["device_lists"]:
        for name, v in get_path(src[spec["source"]], spec["path"]):
            for r in refs_of(v):
                if bk.vref(r):
                    dev.setdefault(bk.vref(r), set()).add(spec["key"].format(name=name))
    def mark_sets(kind):
        out = []
        for spec in p["seam_marks"][kind]:
            s = set()
            for _n, v in get_path(src[spec["source"]], spec["path"]):
                s |= {bk.vref(r) for r in refs_of(v) if bk.vref(r)}
            out.append((spec["name"], spec["position"], s))
        return out
    counted_marks, other_marks = mark_sets("counted"), mark_sets("recorded_not_counted")
    zones = []
    for z in p["witness_zones"]:
        s = set()
        for _n, v in get_path(src[z["source"]], z["path"]):
            s |= {bk.vref(r) for r in refs_of(v) if bk.vref(r)}
        zones.append((z["name"], s))

    # packets, by manifest
    man = json.loads(bk.pinned(p["inputs"]["manifest"]).decode("utf-8"))
    kinds = p["packet_kinds"]
    packets = []
    for o in sorted(man["outputs"], key=lambda o: o["path"]):
        name = o["path"].split("/")[-1]
        kind = next((k for k in sorted(kinds) if re.match(kinds[k]["name_regex"], name)), None)
        if name.startswith("final_message") or kind is None:
            continue
        b = (bk.m8 / o["path"]).read_bytes()
        if sha(b) != o["sha256"]:
            raise SystemExit("REFUSED: %s does not match the manifest of landed outputs" % o["path"])
        packets.append((kind, name, o["path"], o["sha256"], json.loads(b.decode("utf-8"))))
    fa = p["final_audit"]
    audit_doc = json.loads(bk.pinned(fa["path"]).decode("utf-8"))
    packets.append(("final_audit", fa["path"].split("/")[-1], bk.rec(fa["path"]), p["pins"][fa["path"]], audit_doc))
    rulings = []
    for r in p["rulings"]:
        rulings.append(("ruling", r["label"], bk.rec(r["path"]), p["pins"][r["path"]],
                        json.loads(bk.pinned(r["path"]).decode("utf-8"))))
    routed = jl(bk.pinned(p["inputs"]["routed"]))
    routed_path = bk.rec(p["inputs"]["routed"])

    # per-unit packet measurements
    lanes_all = kinds["blind_lane"]["lanes"]
    prim = {r: {} for r in known}
    later = {r: {"findings_by_severity_word": {}, "changes_required_naming_it": 0} for r in known}
    audit = {}
    sev = {r: {"high": 0, "medium": 0, "low": 0} for r in known}
    item_links = []
    group_links = []
    not_carried = {k: 0 for k in sorted(p.get("open_item_keys_not_carried", {}))}

    def land(r, s):
        if s in ("high", "medium", "low"):
            sev[r][s] += 1

    def harvest(r, obj, path, loc):
        t = flat(obj)
        for x in unit_ids(t, known):
            if x != r:
                item_links.append((r, x, path, loc, bool(FLAG.search(t))))
    for kind, name, path, _d, d in packets:
        for k in not_carried:
            not_carried[k] += len(d.get(k) or [])
        if kind == "blind_lane":
            spec = kinds["blind_lane"]
            lane = re.match(spec["name_regex"], name).group(1)
            for i, it in enumerate(d.get(spec["items_key"]) or []):
                r = norm_id(it.get(spec["unit_field"]))
                if r not in known:
                    continue
                prim[r].setdefault(lane, []).append({"cluster": d.get("cluster"), "verdict": it.get("verdict"),
                                                     "severity": it.get("severity")})
                if it.get("verdict") == "challenge":
                    land(r, it.get("severity"))
                harvest(r, it, path, "%s[%d]" % (spec["items_key"], i))
        elif kind == "final_audit":
            for i, it in enumerate(d.get(fa["rows_key"]) or []):
                r = norm_id(it.get(fa["unit_field"]))
                if r not in known:
                    continue
                audit[r] = {"verdict": it.get("verdict"), "findings": len(it.get(fa["findings_key"]) or []),
                            "slice": it.get(fa["slice_field"])}
                for f in it.get(fa["findings_key"]) or []:
                    land(r, f.get("severity"))
                harvest(r, it, path, "%s[%d]" % (fa["rows_key"], i))
        elif kind == "later_round":
            spec = kinds["later_round"]
            for key in spec["finding_keys"]:
                for i, f in enumerate(d.get(key) or []):
                    named = unit_ids(flat(f), known)
                    for r in named:
                        w = str(f.get("severity"))
                        later[r]["findings_by_severity_word"][w] = later[r]["findings_by_severity_word"].get(w, 0) + 1
                    if 2 <= len(named) <= PAIR_CAP:
                        group_links.append((named, path, "%s[%d]" % (key, i), bool(FLAG.search(flat(f)))))
            for i, c in enumerate(d.get(spec["changes_key"]) or []):
                for r in unit_ids(flat(c), known):
                    later[r]["changes_required_naming_it"] += 1

    # open questions
    questions, q_named = [], {}

    def question(qid, kind, path, locator, text, state):
        named = unit_ids(text, known)
        cls, camp, conv = blast(bk, text, len(named), qid)
        first, _f, _c, _s = clean_sentences(bk, text, 1)
        questions.append({
            "schema": schema_dim, "record": "open_question", "question_id": qid, "kind": kind,
            "source": {"path": path, "locator": locator, "tier": "EXTRACTED"},
            "state": state, "text_sha256": sha(text.encode("utf-8")),
            "first_sentence_that_can_travel": first[0] if first else None,
            "measured": {"units_named": named, "units_named_count": len(named),
                         "parents_named": sorted({by_id[r]["parent_collection"].split(" ")[0] for r in named}),
                         "convention_words": conv, "campaign_words": camp,
                         "states_a_witness_limit": bool(LIMIT.search(text))},
            "blast_radius": {"class": cls, "tier": "JUDGED_BY_RULE",
                             "rule": "campaign_wide if a campaign word occurs; else one_book if a convention word "
                                     "occurs (a routed item whose id names no unit counts as one), or no unit is "
                                     "named, or eight or more are; else several_units if two or more units are "
                                     "named; else one_unit. A question with a convention word is never one_unit.",
                             "not_a_measurement": "The class is assigned by the stated rule over the measured "
                                                  "fields above. No one re-read the question to produce it."}})
        q_named[qid] = (named, text)
    for it in routed:
        text = " ".join(str(it.get(k) or "") for k in ("order", "decision"))
        question("routed:" + it["id"], "routed_end_review_item", routed_path, "id=" + it["id"], text,
                 "carried open to the end review (ruling word on record: %s; status on record: %s)"
                 % (it.get("ruling"), it.get("status")))
    for kind, name, path, _d, d in packets + rulings:
        stem = name[:-5] if name.endswith(".json") else name
        for key in p["open_item_keys"]:
            for i, u in enumerate(d.get(key) or []):
                question("%s#%s[%d]" % (stem, key, i), "open_in_ruling" if kind == "ruling" else "open_in_packet",
                         path, "%s[%d]" % (key, i), open_text(u),
                         "raised as open by its author; its later disposition is not derived here")
    questions.sort(key=lambda q: q["question_id"])
    q_by_row = {r: [] for r in known}
    for q in questions:
        for r in q["measured"]["units_named"]:
            q_by_row[r].append(q)

    # ruling entries (for the statement rule and for linkage)
    ruled_sets = []
    for _k, label, path, _d, d in rulings:
        for e in d.get("rulings") or []:
            ruled_sets.append(("%s:%s" % (label, e.get("id")), unit_ids(flat(e), known), path, flat(e)))
    for it in routed:
        ruled_sets.append(("routed:" + it["id"], q_named["routed:" + it["id"]][0], routed_path,
                           q_named["routed:" + it["id"]][1]))

    # linkages: co-mention only
    links = {}

    def link(a, b, kind, path, loc, flagged):
        if a == b:
            return
        k = tuple(sorted((a, b)))
        links.setdefault(k, {})[(kind, path, loc)] = flagged or links.get(k, {}).get((kind, path, loc), False)

    def pairs(named):
        return [(a, b) for i, a in enumerate(named) for b in named[i + 1:]]
    for r, x, path, loc, flagged in item_links:
        link(r, x, "named_inside_a_review_item_on_the_other_unit", path, loc, flagged)
    for named, path, loc, flagged in group_links:
        for a, b in pairs(named):
            link(a, b, "named_together_in_a_later_round_finding", path, loc, flagged)
    for q in questions:
        named = q["measured"]["units_named"]
        if 2 <= len(named) <= PAIR_CAP:
            fl = bool(FLAG.search(q_named[q["question_id"]][1]))
            for a, b in pairs(named):
                link(a, b, "named_together_in_an_open_question", q["source"]["path"], q["question_id"], fl)
    for label, named, path, text in ruled_sets:
        if label.startswith("routed:"):
            continue
        if 2 <= len(named) <= PAIR_CAP:
            for a, b in pairs(named):
                link(a, b, "named_together_in_a_controlling_ruling", path, label, bool(FLAG.search(text)))
    link_recs, partners = [], {r: set() for r in known}
    for (a, b) in sorted(links):
        ra, rb = by_id[a], by_id[b]
        srcs = [{"kind": k, "path": pth, "locator": loc, "uses_a_word_of_divergence": fl, "tier": "EXTRACTED"}
                for (k, pth, loc), fl in sorted(links[(a, b)].items())]
        differs = [f for f in ("confidence", "unit_type") if ra[f] != rb[f]]
        ruled_by = sorted(label for label, named, _p, _t in ruled_sets
                          if a in named and b in named and len(named) <= PAIR_CAP)
        flagged = any(s["uses_a_word_of_divergence"] for s in srcs)
        if not differs:
            st = {"verdict": "same_treatment", "basis": "recorded confidence and unit_type are equal"}
        elif ruled_by:
            st = {"verdict": "real_distinction", "basis": "standing_after_controlling_ruling",
                  "ruling_entries_naming_both": ruled_by,
                  "carried_to_end_review_under": [x for x in ruled_by if x.startswith("routed:")]}
        elif flagged:
            st = {"verdict": "possible_inconsistency_unruled",
                  "basis": "a source that names both units uses a word of divergence, and no controlling ruling "
                           "entry of %d units or fewer names both" % PAIR_CAP}
        elif differs == ["unit_type"]:
            st = {"verdict": "real_distinction", "basis": "different_recorded_kind"}
        else:
            st = {"verdict": "real_distinction", "basis": "no_packet_alleges_inconsistency",
                  "final_audit_verdicts": [audit.get(a, {}).get("verdict"), audit.get(b, {}).get("verdict")],
                  "final_audit_tier": "REPORTED"}
        st.update({"tier": "JUDGED_BY_RULE", "rule": STATEMENT_RULE,
                   "not_a_measurement": "Assigned by the stated rule. No one re-read the two passages to produce it."})
        partners[a].add(b)
        partners[b].add(a)
        link_recs.append({
            "schema": schema_dim, "record": "linkage", "pair": [a, b],
            "chunk_decision_ids": [cid[a], cid[b]], "spans": [ra["span"], rb["span"]],
            "asserts": "co-mention only: the sources below name both units; no similarity is asserted here",
            "sources": srcs,
            "treatment": {"confidence": [ra["confidence"], rb["confidence"]],
                          "unit_type": [ra["unit_type"], rb["unit_type"]],
                          "parent_collection": [ra["parent_collection"], rb["parent_collection"]],
                          "in_feed": [ra["confidence"] in bk.select, rb["confidence"] in bk.select], "tier": "MEASURED"},
            "treated_differently": bool(differs), "differs_in": differs, "statement": st})

    # units
    parent_n = {}
    for r in rows:
        parent_n[r["parent_collection"]] = parent_n.get(r["parent_collection"], 0) + 1
    ends = {}
    for r in order:
        a, _, b = r["span"].partition("-")
        ends[r["decision_id"]] = (bk.vref(a), bk.vref(b))

    def seam(left_row, right_row):
        if left_row is None or right_row is None:
            return {"book_edge": True, "left_face": None, "right_face": None, "evidence_on_both_faces": None}
        lv, rv = bk.to_primary(ends[left_row["decision_id"]][1]), bk.to_primary(ends[right_row["decision_id"]][0])
        at = sorted(n for n, pos, s in counted_marks if (rv if pos == "at_onset_verse" else lv) in s)
        other = sorted(n for n, pos, s in other_marks if (rv if pos == "at_onset_verse" else lv) in s)
        left = {"verse_primary": bk.ref(lv), "counted_marks_at_seam": at,
                "devices_at_verse": sorted(dev.get(lv, ()))}
        right = {"verse_primary": bk.ref(rv), "devices_at_verse": sorted(dev.get(rv, ()))}
        lo, ro = bool(at or left["devices_at_verse"]), bool(right["devices_at_verse"])
        return {"book_edge": False, "left_face": left, "right_face": right,
                "marks_at_seam_recorded_not_counted": other, "evidence_on_left_face": lo,
                "evidence_on_right_face": ro, "evidence_on_both_faces": lo and ro}
    feed, units = [], []
    stats = {"sentences_kept": 0, "filtered": 0, "capped": 0, "short": 0, "fallback": 0}
    rr = p["suggested_reviewer_rule"]
    for i, r in enumerate(order):
        rid, span = r["decision_id"], r["span"]
        prev_r, next_r = (order[i - 1] if i else None), (order[i + 1] if i + 1 < len(order) else None)
        (w1, w2) = ends[rid]
        span_eng = eng[eng_pos[w1]:eng_pos[w2] + 1]
        span_prim = [bk.to_primary(cv) for cv in span_eng]
        chapter_divergent = any(m[0] != w[0] for m, w in zip(span_prim, span_eng))
        offset_zone = any(m != w for m, w in zip(span_prim, span_eng))
        zone_hits = {n: [bk.ref(v) for v in span_prim if v in s] for n, s in zones}
        zone_hits = {n: v for n, v in zone_hits.items() if v}
        in_zone = bool(zone_hits) or chapter_divergent
        lang_seam = r["language"] == "mixed" or any(n is not None and n["language"] != r["language"]
                                                    for n in (prev_r, next_r))
        onset, close = seam(prev_r, r), seam(r, next_r)
        lanes = {k: v for k, v in sorted(prim[rid].items())}
        vsets = {k: tuple(sorted({x["verdict"] for x in v})) for k, v in lanes.items()}
        verdicts_differ = len(vsets) >= 2 and len(set(vsets.values())) > 1
        split = {}
        for v in vsets.values():
            for x in v:
                split[x] = split.get(x, 0) + 1
        qs = q_by_row[rid]
        routed_ids = [q["question_id"] for q in qs if q["kind"] == "routed_end_review_item"]
        limit_ids = [q["question_id"] for q in qs if q["measured"]["states_a_witness_limit"]]
        widest = max([CLASS_ORDER.index(q["blast_radius"]["class"]) for q in qs], default=None)
        if limit_ids:
            ans = "a_witness_limit_is_stated"
        elif onset["evidence_on_both_faces"] or (onset["book_edge"] and dev.get(span_prim[0])):
            ans = "seam_evidence_present_in_the_witness_layers"
        else:
            ans = "left_out"
        feat = {"zone": in_zone, "lang": lang_seam, "contested": verdicts_differ,
                "one_face": onset["evidence_on_both_faces"] is False, "routed": bool(routed_ids)}
        concern = ("witness_zone_seam" if feat["zone"] else "language_seam" if feat["lang"] else
                   "contested_between_lanes" if feat["contested"] else
                   "seam_evidence_on_one_face_or_none" if feat["one_face"] else
                   "open_question_carried" if feat["routed"] else "reading_rests_on_prose")
        classes = []
        if chapter_divergent:
            classes.append("numbering_chapter_divergence")
        elif offset_zone:
            classes.append("numbering_offset_zone")
        classes += ["witness_zone:" + n for n in sorted(zone_hits)]
        if lang_seam:
            classes.append("language_seam")
        if parent_n[r["parent_collection"]] > 1:
            classes.append("shared_frame")
        nbs = [n["span"] for n in (prev_r, next_r) if n is not None]
        if nbs:
            classes.append("shared_seam")
        if widest is not None and widest >= 2:
            classes.append("convention_reach")
        if partners[rid]:
            classes.append("linked_units")
        risk = []
        if chapter_divergent:
            risk.append("This unit holds a verse whose chapter differs between the two numberings, so every "
                        "reference into it must carry both witnesses' numbers.")
        elif offset_zone:
            risk.append("This unit lies where the two numberings differ by a verse offset, so every reference into "
                        "it must carry both witnesses' numbers.")
        if zone_hits:
            risk.append("It holds %d verse%s that the witnesses do not print alike (%s), so a boundary there rests "
                        "on one witness's text." % (sum(len(v) for v in zone_hits.values()),
                                                    "" if sum(len(v) for v in zone_hits.values()) == 1 else "s",
                                                    ", ".join(sorted(zone_hits)).replace("_", " ")))
        if lang_seam:
            risk.append("It stands at a change of language, or holds one.")
        if len(nbs) == 1:
            risk.append("It shares a seam with the adjacent unit at %s, so moving that boundary moves two units." % nbs[0])
        elif nbs:
            risk.append("It shares seams with the adjacent units at %s, so moving either boundary moves two units."
                        % " and ".join(nbs))
        n_sib = parent_n[r["parent_collection"]] - 1
        if n_sib:
            risk.append("It sits inside a frame shared with %d other unit%s of this book."
                        % (n_sib, "" if n_sib == 1 else "s"))
        if qs:
            risk.append("%d open question%s on record name%s it, the widest of them classed %s."
                        % (len(qs), "" if len(qs) == 1 else "s", "s" if len(qs) == 1 else "",
                           CLASS_ORDER[widest].replace("_", " ")))
        if partners[rid]:
            risk.append("The review record names it together with %d other unit%s."
                        % (len(partners[rid]), "" if len(partners[rid]) == 1 else "s"))
        sev_any_mh = bool(sev[rid]["high"] or sev[rid]["medium"])
        score = ({"low": 2, "medium_low": 1}.get(r["confidence"], 0) + (1 if verdicts_differ else 0)
                 + (1 if sev_any_mh else 0) + (1 if onset["evidence_on_both_faces"] is False else 0)
                 + (1 if routed_ids else 0) + (1 if (in_zone or lang_seam) else 0))
        in_feed = r["confidence"] in bk.select
        hold = r["candidate_hold_state"]
        if hold is None and r["review_status"] not in p["review_state_map"]:
            raise SystemExit("REFUSED: %s has review_status %s, which the parameter map does not name"
                             % (rid, r["review_status"]))
        final_state = p["review_state_map"][r["review_status"]] if hold is None else "held_candidate"
        derivation = None
        if in_feed:
            parts, filt_n, cap_n, short_n = clean_sentences(bk, r.get("device_notes"), 2)
            n_notes = len(parts)
            alt, filt_a, cap_a, short_a = clean_sentences(bk, r.get("strongest_rejected_alternative"), 1)
            if alt and alt[0] not in parts:
                parts.append("Recorded alternative: " + alt[0])
            why = " ".join(parts).strip()
            fallback = not why
            if fallback:
                why = ("Recorded at %s confidence for %s; every sentence of the row's own reason carries witness "
                       "bytes, a quotation or an internal code, which this deliverable does not transcribe."
                       % (r["confidence"], span))
            stats["sentences_kept"] += 0 if fallback else len(parts)
            stats["filtered"] += filt_n + filt_a
            stats["capped"] += cap_n + cap_a
            stats["short"] += short_n + short_a
            stats["fallback"] += fallback
            derivation = {
                "why_low_confidence_source_fields": [f for f, n in (("device_notes", n_notes),
                                                                    ("strongest_rejected_alternative",
                                                                     len(parts) - n_notes)) if n],
                "sentences_kept": 0 if fallback else len(parts),
                "sentences_filtered": filt_n + filt_a, "sentences_too_short_to_be_a_reason": short_n + short_a,
                "sentences_usable_but_over_cap": cap_n + cap_a, "composed_not_derived": fallback,
                "filter": "filtered means the sentence carries a witness-script character, a double quotation mark, "
                          "an internal code or process talk; too short means under %d characters; over cap means "
                          "usable but past the limit of 2 sentences from device_notes and 1 from "
                          "strongest_rejected_alternative; sentences the row marks INFERRED are taken first"
                          % MIN_SENTENCE}
            feed.append({
                "model_id": p["feed_constants"]["model_id"], "book": p["book"], "span": span,
                "chunk_decision_id": cid[rid], "confidence": r["confidence"],
                "observed_substrate_signals": list(r.get("observed_substrate_signals") or []),
                "review_packet_final_state": final_state,
                "chunk_review_status": r["review_status"],
                "candidate_hold_state": hold,
                "non_authorizing": True, "concern_type": concern, "why_low_confidence": why,
                "possible_downstream_risk": " ".join(risk) or None,
                "suggested_reviewer": (rr["zone"] if feat["zone"] else
                                       rr["contested_or_routed"] if (feat["contested"] or feat["routed"]) else
                                       rr["otherwise"]),
                "proposed_atlas_action": p["feed_constants"]["proposed_atlas_action"],
                "atlas_promotion_authority": p["feed_constants"]["atlas_promotion_authority"]})
        units.append({
            "schema": schema_dim, "record": "unit", "chunk_decision_id": cid[rid],
            "internal_decision_id": rid, "writer_decision_id": r["writer_decision_id"], "span": span,
            "in_feed": in_feed,
            "measured": {
                "tier": "MEASURED by this tool over the pinned records, except where a field says REPORTED",
                "confidence_recorded": r["confidence"], "review_status_recorded": r["review_status"],
                "candidate_hold_state_recorded": hold, "review_packet_final_state_derived": final_state,
                "unit_type": r["unit_type"], "parent_collection": r["parent_collection"], "language": r["language"],
                "signals": list(r.get("observed_substrate_signals") or []),
                "span_primary": "%s-%s" % (bk.ref(span_prim[0]), bk.ref(span_prim[-1])),
                "verses": len(span_eng), "words_primary": sum(prim_words[m] for m in span_prim),
                "holds_a_verse_whose_chapter_differs_between_numberings": chapter_divergent,
                "in_numbering_offset_zone": offset_zone, "witness_zone_verses": zone_hits,
                "at_or_holding_a_language_change": lang_seam,
                "contested_between_blind_lanes": {
                    "verdicts_differ": verdicts_differ, "lanes_reviewing": sorted(lanes),
                    "lanes_expected": lanes_all, "verdict_split_by_lane_count": dict(sorted(split.items())),
                    "lanes": lanes,
                    "note": "every lane ran on one model family, so a split is not a majority verdict and agreement "
                            "is one voice (OW-19)"},
                "severities_landed": dict(sev[rid]),
                "severities_landed_counts": "challenges by any blind lane and findings of the final audit, on the "
                                            "high/medium/low scale",
                "later_review_rounds": dict(later[rid], tier="MEASURED co-mention: a finding or change request "
                                            "whose text names the unit; its own severity word is kept and not "
                                            "mapped onto the high/medium/low scale"),
                "final_audit": dict(audit.get(rid) or {}, tier="REPORTED"),
                "seam_evidence": {"onset": onset, "close": close,
                                  "note": "a counted mark at the seam or a device the inventory counts at the verse; "
                                          "presence is not strength. " + p["seam_marks"].get("note", "")},
                "answerable_from_the_witnesses": {
                    "value": ans, "open_questions_stating_a_witness_limit": limit_ids,
                    "left_out_means": "no packet states a witness limit for this unit and its onset seam does not "
                                      "carry evidence on both faces, so nothing here derives an answer; the rating "
                                      "is left out rather than guessed"},
            },
            "derivation": derivation,
            "dependency": {"classes": classes, "neighbour_spans": nbs,
                           "units_sharing_this_frame": parent_n[r["parent_collection"]],
                           "open_questions_naming_this_unit": [q["question_id"] for q in qs],
                           "routed_open_questions_naming_this_unit": routed_ids,
                           "widest_blast_radius_class": CLASS_ORDER[widest] if widest is not None else None,
                           "linked_units": sorted(partners[rid]),
                           "composed_sentence_in_feed": (" ".join(risk) or None) if in_feed else None},
            "judged": {"tier": "JUDGED_BY_RULE", "atlas_hardness": "high" if score >= 4 else
                       "medium" if score >= 2 else "low", "score": score, "rule": JUDGED_RULE,
                       "risk_rating": None,
                       "risk_rating_left_out": "no packet rates risk for a unit, so no risk rating is derived here",
                       "not_a_measurement": "This rating is assigned by the stated rule over measured inputs. No "
                                            "one re-read the passage to produce it."}})
    diff = [l for l in link_recs if l["treated_differently"]]
    skey = lambda l: l["statement"]["verdict"] + "/" + l["statement"].get("basis", "")[:40]
    header = {
        "schema": schema_dim, "record": "header", "book": p["book"],
        "params_sha256": sha(bk.pb),
        "inputs_sha256": dict(sorted(p["pins"].items())),
        "packets_read": [{"path": pth, "sha256": d, "kind": k} for k, _n, pth, d, _j in packets],
        "counts": {
            "final_rows": len(rows), "feed_rows": len(feed),
            "feed_rows_by_confidence": {c: sum(1 for f in feed if f["confidence"] == c) for c in p["selection"]},
            "units_contested_between_blind_lanes": sum(1 for u in units if u["measured"]["contested_between_blind_lanes"]["verdicts_differ"]),
            "severities_landed_book_total": {s: sum(u["measured"]["severities_landed"][s] for u in units) for s in ("high", "medium", "low")},
            "onset_evidence_on_both_faces": {str(k): sum(1 for u in units if u["measured"]["seam_evidence"]["onset"]["evidence_on_both_faces"] is k) for k in (True, False, None)},
            "answerable_from_the_witnesses": {v: sum(1 for u in units if u["measured"]["answerable_from_the_witnesses"]["value"] == v) for v in ("a_witness_limit_is_stated", "seam_evidence_present_in_the_witness_layers", "left_out")},
            "units_in_a_witness_zone": sum(1 for u in units if u["measured"]["witness_zone_verses"]),
            "open_questions": len(questions),
            "open_questions_by_kind": {k: sum(1 for q in questions if q["kind"] == k)
                                       for k in ("routed_end_review_item", "open_in_packet", "open_in_ruling")},
            "open_questions_by_blast_radius": {c: sum(1 for q in questions if q["blast_radius"]["class"] == c) for c in CLASS_ORDER},
            "open_entries_not_carried": not_carried,
            "linkages": len(link_recs), "linkages_treated_differently": len(diff),
            "statements": {k: sum(1 for l in link_recs if skey(l) == k) for k in sorted({skey(l) for l in link_recs})},
            "hardness": {h: sum(1 for u in units if u["judged"]["atlas_hardness"] == h) for h in ("high", "medium", "low")},
            "concern_types_in_feed": {c: sum(1 for f in feed if f["concern_type"] == c) for c in sorted({f["concern_type"] for f in feed})},
            "why_low_confidence": stats},
        "tier": "MEASURED: every count is produced by this tool"}
    return feed, [header] + units + questions + link_recs, rows


def args(argv):
    def opt(flag, default):
        return Path(argv[argv.index(flag) + 1]) if flag in argv else default
    params = opt("--params", HERE / "book_params.v1.json")
    book_root = opt("--book-root", HERE.parent)
    out_root = opt("--out-root", book_root)
    return params, book_root, out_root


def main():
    params, book_root, out_root = args(sys.argv)
    bk = Book(params, book_root)
    feed, dims, _rows = build(bk)
    out_rows = out_root / bk.p["outputs"]["feed"]
    out_dim = out_root / bk.p["outputs"]["dimensions"]
    a, b = dump(feed), dump(dims)
    if "--check" in sys.argv:
        ok = True
        for pth, data in ((out_rows, a), (out_dim, b)):
            on = sha(pth.read_bytes()) if pth.is_file() else "ABSENT"
            ok = ok and on == sha(data)
            print("%-34s on_disk %s  rebuilt %s" % (pth.name, on[:12], sha(data)[:12]))
        print("DETERMINISTIC: MATCH" if ok else "DIFFERS")
        sys.exit(0 if ok else 1)
    out_rows.write_bytes(a)
    out_dim.write_bytes(b)
    print(json.dumps(dims[0]["counts"], sort_keys=True))
    print("%-34s %d bytes  sha256 %s" % (out_rows.name, len(a), sha(a)))
    print("%-34s %d bytes  sha256 %s" % (out_dim.name, len(b), sha(b)))


if __name__ == "__main__":
    main()
