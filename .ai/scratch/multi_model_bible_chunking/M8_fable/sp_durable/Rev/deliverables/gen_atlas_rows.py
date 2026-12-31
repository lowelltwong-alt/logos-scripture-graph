#!/usr/bin/env python3
"""Build a book's atlas candidate rows and the dimensions record the shared feed cannot hold (close-gate item 22).

Book-agnostic: every book-specific name, path, digest, pattern and vocabulary is in the parameter file
(book_params.v1.json beside this script by default). The script holds none. Two outputs, from pinned inputs only:

  <names.feed>   one row per final row graded low or medium_low, in the 16 fields of the shared atlas feed, nothing
                 added. Merging is the owner's act; this tool never reads or touches the shared feed.
  <names.dims>   four kinds of record, told apart by the field `record`:
                   header         the input digests and the measured counts
                   unit           one per final row (all of them), with MEASURED, DEPENDENCY and JUDGED kept apart
                   open_question  one per routed end-review item and per unresolved entry of a landed packet or
                                  ruling, each with a blast-radius class assigned by a stated rule
                   linkage        one per pair of units that a landed packet, ruling or routed item names together,
                                  with the two units' treatment compared and a statement on any difference

SELECTION IS MEASURED: a feed row exists exactly when the final row's recorded confidence is low or medium_low.
candidate_hold_state is the row's own field. review_packet_final_state is the final audit's verdict on that row,
mapped through the parameter file's final_state_map; a verdict the map does not hold is refused, never assumed.

PROSE IS TRANSCRIBED: why_low_confidence carries the row's own sentences, filtered so that no witness bytes, no
quotation mark, no internal code and no process talk travels. possible_downstream_risk is COMPOSED from measured
dependency facts and labelled composed.

LINKAGES ARE CO-MENTION ONLY: a linkage says that a named source names two units together. It asserts no
similarity. Harvest is by unit id (and by finding id, resolved to the finding's unit); a cross-reference written only
as chapter:verse is not harvested (a limit).

RENUMBERING: a packet whose rows_file is a pre-fix-up rows file named in id_maps has its unit ids carried to the final
ids through that fix-up's own id map.

Usage: gen_atlas_rows.py [--params FILE] [--book-root DIR] [--out-root DIR] [--check]
       --params     default book_params.v1.json beside this script
       --book-root  where inputs are read (default: the parent of this script's directory)
       --out-root   where outputs are written, under deliverables/ (default: the same as --book-root)
       --check      rebuilds and compares bytes only, writing nothing; prints DETERMINISTIC: MATCH
No clock, no randomness, no directory scan: every input is a named path or a path read from the manifest.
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
SELECT = ("low", "medium_low")
CLASS_ORDER = ("one_unit", "several_units", "one_book", "campaign_wide")
JUDGED_RULE = ("low confidence 2, medium_low 1; the paired blind lanes differ on whether the unit has a defect 1; a "
               "defect finding on the unit landed (corrected or ordered fixed by the controlling ruling) 1; the onset "
               "seam does not carry evidence on both faces 1; named by a routed open question 1; the span holds a "
               "verse where the witnesses number the text differently, or the unit's language differs from a "
               "neighbour's or is mixed 1; high at 4, medium at 2")
STATEMENT_RULE = ("applies only where the two units differ in recorded confidence or unit_type. "
                  "real_distinction/standing_after_controlling_ruling: a controlling ruling entry or routed item that "
                  "names at most %d units names both, and the difference stands in the final rows. "
                  "possible_inconsistency_unruled: no such entry, and a source that names both uses a word of "
                  "divergence. real_distinction/different_recorded_kind: only unit_type differs. "
                  "real_distinction/no_packet_alleges_inconsistency: grades differ, no source that names both uses a "
                  "word of divergence, and the final audit confirmed each row.")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def flat(o):
    return json.dumps(o, ensure_ascii=False, sort_keys=True)


def jl(b):
    return [json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()]


def dump(objs):
    return "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in objs).encode("utf-8")


def ptr(*parts):
    return "".join("/" + str(p).replace("~", "~0").replace("/", "~1") for p in parts)


def load_params(path):
    b = Path(path).read_bytes()
    p = json.loads(b.decode("utf-8"))
    p["_sha256"] = sha(b)
    return p


class Book:
    def __init__(self, params_path, book_root):
        self.P = P = load_params(params_path)
        self.root = Path(book_root)
        self.m8 = self.root.parent.parent
        self.ROW = re.compile(P["row_id"]["regex"])
        self.FIND = re.compile(P["finding_id_regex"])
        self.BAD = re.compile(P["prose"]["bad_bytes_regex"])
        self.TOKEN = re.compile(P["prose"]["token_regex"], re.I)
        self.CAMPAIGN = re.compile(P["blast"]["campaign_regex"], re.I)
        self.CONVENTION = re.compile(P["blast"]["convention_regex"], re.I)
        self.LIMIT = re.compile(P["blast"]["limit_regex"], re.I)
        self.FLAG = re.compile(P["blast"]["flag_regex"], re.I)
        self.SENT = re.compile(r"(?<=[.;])\s+")

    def pinned(self, rel):
        b = (self.root / rel).read_bytes()
        if sha(b) != self.P["pins"][rel]:
            raise SystemExit("REFUSED: %s moved since it was pinned" % rel)
        return b

    def sp_path(self, rel):
        return self.P["sp_rel_book"] + "/" + rel

    def norm(self, a, b):
        return self.P["row_id"]["format"] % (int(a), int(b))

    def clean_sentences(self, text, limit):
        """Sentences of the row's own prose that can travel. Returns (kept, filtered, capped, short).
        Sentences the row itself marks INFERRED are taken first, in their own order."""
        usable, filtered, short = [], 0, 0
        for s in self.SENT.split((text or "").replace("\n", " ")):
            s = s.strip()
            if not s:
                continue
            if self.BAD.search(s) or self.TOKEN.search(s):
                filtered += 1
                continue
            if len(s) < self.P["prose"]["min_sentence"]:
                short += 1
                continue
            usable.append(s if s[-1] in ".;" else s + ".")
        ordered = [s for s in usable if "INFERRED" in s] + [s for s in usable if "INFERRED" not in s]
        return ordered[:limit], filtered, max(0, len(ordered) - limit), short


def build(params_path, book_root):
    bk = Book(params_path, book_root)
    P, m8 = bk.P, bk.m8
    BOOK, NAMES, SP_BOOK = P["book"], P["names"], P["sp_rel_book"]
    SCHEMA = "%s_atlas_dimensions.v1" % NAMES["schema_prefix"]
    PAIR_CAP = P["blast"]["pair_cap"]
    I = P["inputs"]

    rows = jl(bk.pinned(I["rows"]))
    order = sorted(rows, key=lambda r: r["chunk_index_in_book"])
    known = {r["decision_id"] for r in rows}
    by_id = {r["decision_id"]: r for r in rows}
    cid = {r["decision_id"]: P["chunk_id_format"] % r["chunk_index_in_book"] for r in rows}

    # witnesses
    vrx = re.compile(P["witness"]["verse_line_regex"])

    def verse_words(b):
        out = []
        for line in b.decode("utf-8").splitlines():
            m = vrx.match(line)
            if m:
                out.append((m.group(1), len(m.group(2).split())))
        return out
    prim = verse_words(bk.pinned(I["primary"]))
    sec = verse_words(bk.pinned(I["secondary"]))
    web, ch = [], None
    brx, evx = re.compile(P["witness"]["english_banner_regex"]), re.compile(P["witness"]["english_verse_regex"])
    for line in bk.pinned(I["english"]).decode("utf-8").splitlines():
        m = brx.match(line)
        if m:
            ch = int(m.group(1))
            continue
        m = evx.match(line)
        if m and ch:
            web.append(P["witness"]["ref_format"] % (ch, int(m.group(1))))
    web_pos = {v: i for i, v in enumerate(web)}
    inv = json.loads(bk.pinned(I["inventory"]).decode("utf-8"))
    num = inv.get("numbering")
    num_text = num.get("statement") if isinstance(num, dict) else num
    if inv.get("numbering_face") != P["numbering"]["inventory_face"] or \
            not str(num_text or "").startswith(P["numbering"]["statement_prefix"]) or \
            P["numbering"]["row_face"] != P["numbering"]["inventory_face"]:
        raise SystemExit("REFUSED: the device inventory's numbering is not the one this parameter file declares")
    zone_home, zone_verses = {}, set()
    for z in (num.get("zones") if isinstance(num, dict) else None) or []:
        home = z.get(P["numbering"]["zone_home_field"]) or z.get("ref")
        zone_home[z["ref"]] = home if home in web_pos else z["ref"]
        if home in web_pos:
            zone_verses.add(home)
        if z.get("ref") in web_pos:
            zone_verses.add(z["ref"])

    def home(v):
        return v if v in web_pos else zone_home.get(v)
    prim_words, sec_words = {}, {}
    for v, n in prim:
        if home(v) is None:
            raise SystemExit("REFUSED: primary verse %s has no place on the row face" % v)
        prim_words[home(v)] = prim_words.get(home(v), 0) + n
    for v, n in sec:
        if home(v) is None:
            raise SystemExit("REFUSED: secondary verse %s has no place on the row face" % v)
        sec_words[home(v)] = sec_words.get(home(v), 0) + n

    # devices on the row face (control families excluded) and marks
    dev = {}
    for key in sorted(inv["formulae"]):
        f = inv["formulae"][key]
        if str(f.get("family", "")).endswith(P["devices"]["family_exclude_suffix"]):
            continue
        for lst in P["devices"]["verse_lists"]:
            for v in f.get(lst) or []:
                if home(v):
                    dev.setdefault(home(v), set()).add(key)
    pm = json.loads(bk.pinned(I["marks"]).decode("utf-8"))
    counted = {k: set(pm.get(k) or []) for k in P["marks"]["seam_marks_counted"]}
    recorded = {k: set(pm.get(k) or []) for k in P["marks"]["seam_marks_recorded_not_counted"]}

    # packets by manifest; rulings pinned; final audit pinned
    man = json.loads(bk.pinned(I["manifest"]).decode("utf-8"))
    prx, exr = re.compile(P["packets"]["path_regex"]), re.compile(P["packets"]["exclude_regex"])
    ruling_paths = {bk.sp_path(r): r for r in P["rulings"]}
    man_digest, packets = {}, []
    for o in sorted(man["outputs"], key=lambda o: (o["path"], o["sha256"])):
        man_digest.setdefault(o["path"], set()).add(o["sha256"])
    rulings_in_manifest_same_digest = sum(1 for p, rel in ruling_paths.items()
                                          if man_digest.get(p) == {P["pins"][rel]})
    for p in sorted(man_digest):
        if not prx.match(p) or exr.search(p) or p in ruling_paths:
            continue
        if len(man_digest[p]) != 1:
            raise SystemExit("REFUSED: %s carries more than one digest in the manifest" % p)
        d = next(iter(man_digest[p]))
        b = (m8 / p).read_bytes()
        if sha(b) != d:
            raise SystemExit("REFUSED: %s does not match the manifest of landed outputs" % p)
        packets.append((p.split("/")[-1], p, d, json.loads(b.decode("utf-8"))))
    fa_path = bk.sp_path(I["final_audit"])
    fa = json.loads(bk.pinned(I["final_audit"]).decode("utf-8"))
    packets.append((fa_path.split("/")[-1], fa_path, P["pins"][I["final_audit"]], fa))
    rulings = [(bk.sp_path(rel).split("/")[-1], bk.sp_path(rel), P["pins"][rel],
                json.loads(bk.pinned(rel).decode("utf-8"))) for rel in P["rulings"]]
    docs = {p: d for _n, p, _g, d in packets + rulings}
    routed = jl(bk.pinned(I["routed"]))

    # id maps (pre-fix-up rows file -> final ids)
    maps = {}
    for m in P["id_maps"]:
        mp = {}
        for e in docs[m["map_packet"]][m["map_field"]]:
            for old in (e.get("landed_ids") or [e.get("landed_id")]):
                mp.setdefault(old, set()).add(e["new_id"])
        maps[m["pre_rows_file"]] = {k: sorted(v) for k, v in mp.items()}
    mapped_hits = {"ids_carried_by_a_fixup_map": 0}

    def mapper(d):
        rf = d.get("rows_file")
        return maps.get(rf.get("path")) if isinstance(rf, dict) else None

    def ids_in(text, mp):
        out = set()
        for a, b in bk.ROW.findall(text):
            i = bk.norm(a, b)
            if mp and i in mp:
                mapped_hits["ids_carried_by_a_fixup_map"] += 1
                out.update(mp[i])
            else:
                out.add(i)
        return out & known

    # lens findings: finding id -> units; per-lane counts; reviewed sets
    pair_lanes = {l for pr in P["blind_lane_pairs"] for l in pr}
    later = set(P["later_lanes"])
    finding_rows, finding_meta = {}, {}
    reviewed = {l: set() for l in pair_lanes}
    lane_counts = {l: {} for l in pair_lanes | later}
    for name, path, _g, d in packets:
        lane = d.get("lane")
        if lane not in pair_lanes | later or not isinstance(d.get("findings"), list):
            continue
        mp = mapper(d)
        if lane in pair_lanes:
            for x in d.get("rows_reviewed") or []:
                reviewed[lane] |= ids_in(str(x), mp)
        for f in d["findings"]:
            rs = ids_in(str(f.get("row_id") or ""), mp)
            if f["id"] in finding_rows and finding_rows[f["id"]] != rs:
                raise SystemExit("REFUSED: finding id %s names two different units" % f["id"])
            finding_rows[f["id"]] = rs
            finding_meta[f["id"]] = (lane, f.get("kind"), f.get("tier"), path)
            for r in rs:
                c = lane_counts[lane].setdefault(r, {})
                c[f.get("kind")] = c.get(f.get("kind"), 0) + 1
    severity_fields = sum(1 for _n, _p, _g, d in packets if isinstance(d.get("findings"), list)
                          for f in d["findings"] if isinstance(f, dict) and "severity" in f)

    def units_of(obj, mp):
        t = flat(obj)
        explicit = ids_in(t, mp)
        via = set()
        for fid in bk.FIND.findall(t):
            via |= finding_rows.get(fid, set())
        return explicit, via - explicit

    # the final audit, by row
    FA = P["final_audit"]
    fa_row = {}
    for e in fa.get(FA["rows_key"]) or []:
        for r in ids_in(str(e.get(FA["row_key"])), None):
            fa_row[r] = e
    controlling = {r: FA["ruling_path_prefix"] + e[FA["ruling_key"]] for r, e in fa_row.items()}
    disp = {}
    for _n, path, _g, d in rulings:
        disp[path] = {e.get("finding_id"): e.get("disposition") for e in d.get("rulings") or [] if isinstance(e, dict)}

    # harvest: review items naming another unit
    item_links, packets_naming = [], {r: set() for r in known}
    for name, path, _g, d in packets + rulings:
        mp = mapper(d)
        for k, v in d.items():
            if not isinstance(v, list):
                continue
            for i, e in enumerate(v):
                if not isinstance(e, dict):
                    continue
                rs = set()
                for rk in P["item_row_keys"]:
                    if isinstance(e.get(rk), str):
                        rs |= ids_in(e[rk], mp)
                fid = e.get(P["item_finding_key"])
                if isinstance(fid, str):
                    rs |= finding_rows.get(fid, set())
                if not rs:
                    continue
                for r in rs:
                    packets_naming[r].add(name)
                others = ids_in(flat(e), mp) - rs
                fl = bool(bk.FLAG.search(flat(e)))
                for r in sorted(rs):
                    for x in sorted(others):
                        item_links.append((r, x, path, ptr(k, i), fl))

    # open questions
    questions, q_text = [], {}

    def blast(text, n_rows, routed_without_unit):
        camp = sorted({m.group(0).lower() for m in bk.CAMPAIGN.finditer(text)})
        conv = sorted({m.group(0).lower() for m in bk.CONVENTION.finditer(text)})
        if routed_without_unit:
            conv.append("routed item names no unit")
        if camp:
            cls = "campaign_wide"
        elif conv or n_rows == 0 or n_rows >= P["blast"]["one_book_at_units"]:
            cls = "one_book"
        elif n_rows >= 2:
            cls = "several_units"
        else:
            cls = "one_unit"
        return cls, camp, conv

    def question(qid, kind, path, locator, text, state, explicit, via, routed_item=False):
        named = sorted(explicit | via)
        cls, camp, conv = blast(text, len(named), routed_item and not named)
        first = bk.clean_sentences(text, 1)[0]
        q_text[qid] = text
        questions.append({
            "schema": SCHEMA, "record": "open_question", "question_id": qid, "kind": kind,
            "source": {"path": path, "locator": locator, "tier": "EXTRACTED"},
            "state": state, "text_sha256": sha(text.encode("utf-8")),
            "first_sentence_that_can_travel": first[0] if first else None,
            "measured": {"units_named": named, "units_named_count": len(named),
                         "units_named_only_through_a_finding_id": sorted(via),
                         "parents_named": sorted({by_id[r]["parent_collection"].split(" ")[0] for r in named}),
                         "convention_words": conv, "campaign_words": camp,
                         "states_a_witness_limit": bool(bk.LIMIT.search(text))},
            "blast_radius": {"class": cls, "tier": "JUDGED_BY_RULE",
                             "rule": "campaign_wide if a campaign word occurs; else one_book if a convention word "
                                     "occurs (a routed item that names no unit counts as one), or no unit is named, "
                                     "or %d or more are; else several_units if two or more units are named; else "
                                     "one_unit. A question with a convention word is never one_unit."
                                     % P["blast"]["one_book_at_units"],
                             "not_a_measurement": "The class is assigned by the stated rule over the measured "
                                                  "fields above. No one re-read the question to produce it."}})
        return named
    RT = P["routed"]
    routed_path = bk.sp_path(I["routed"])
    q_named = {}
    for it in routed:
        text = " ".join(str(it.get(k) or "") for k in RT["text_fields"]).strip()
        explicit = set()
        for x in it.get(RT["units_field"]) or []:
            explicit |= ids_in(str(x), None)
        explicit |= ids_in(text, None)
        via = set(finding_rows.get(it.get(RT["finding_field"]), set())) if it.get(RT["finding_field"]) else set()
        for fid in bk.FIND.findall(text):
            via |= finding_rows.get(fid, set())
        qid = "routed:" + it["id"]
        q_named[qid] = question(qid, "routed_end_review_item", routed_path, "id=" + it["id"], text,
                                "carried open to the end review (status on record: %s)" % it.get(RT["status_field"]),
                                explicit, via - explicit, routed_item=True)
    ruling_set = set(ruling_paths)
    for name, path, _g, d in packets + rulings:
        mp = mapper(d)
        for i, u in enumerate(d.get("unresolved_uncertainty") or []):
            text = " ".join(str(u.get(k) or "") for k in ("what", "why_it_matters")) if isinstance(u, dict) else str(u)
            qid = "%s#unresolved[%d]" % (name[:-5] if name.endswith(".json") else name, i)
            ex, via = units_of(u, mp)
            q_named[qid] = question(qid, "unresolved_in_ruling" if path in ruling_set else "unresolved_in_packet",
                                    path, ptr("unresolved_uncertainty", i), text,
                                    "raised as unresolved by its author; its later disposition is not derived here",
                                    ex, via)
    questions.sort(key=lambda q: q["question_id"])
    q_by_row = {r: [] for r in known}
    for q in questions:
        for r in q["measured"]["units_named"]:
            q_by_row[r].append(q)

    # controlling-ruling entries (for the statement rule and for linkage)
    ruled_sets = []  # (label, units named, path, text)
    skip = set(P["ruling_entry_skip_keys"])
    for name, path, _g, d in rulings:
        mp = mapper(d)
        for k, v in d.items():
            if k in skip:
                continue
            entries = [(ptr(k, i), e) for i, e in enumerate(v)] if isinstance(v, list) else [(ptr(k), v)]
            for loc, e in entries:
                if not isinstance(e, (dict, str)) or not e:
                    continue
                ex, via = units_of(e, mp)
                ruled_sets.append(("%s:%s" % (name[:-5], loc), sorted(ex | via), path, flat(e)))
    for it in routed:
        qid = "routed:" + it["id"]
        ruled_sets.append((qid, q_named[qid], routed_path, q_text[qid]))

    # linkages: co-mention only
    links = {}

    def link(a, b, kind, path, loc, flagged):
        if a == b:
            return
        k = tuple(sorted((a, b)))
        links.setdefault(k, {})[(kind, path, loc)] = flagged or links.get(k, {}).get((kind, path, loc), False)
    for r, x, path, loc, fl in item_links:
        link(r, x, "named_inside_a_review_item_on_the_other_unit", path, loc, fl)
    for q in questions:
        named = q["measured"]["units_named"]
        if 2 <= len(named) <= PAIR_CAP:
            fl = bool(bk.FLAG.search(q_text[q["question_id"]]))
            for i, a in enumerate(named):
                for b in named[i + 1:]:
                    link(a, b, "named_together_in_an_open_question", q["source"]["path"], q["question_id"], fl)
    for label, named, path, text in ruled_sets:
        if label.startswith("routed:"):
            continue
        if 2 <= len(named) <= PAIR_CAP:
            for i, a in enumerate(named):
                for b in named[i + 1:]:
                    link(a, b, "named_together_in_a_controlling_ruling", path, label, bool(bk.FLAG.search(text)))
    link_recs, partners = [], {r: set() for r in known}
    for (a, b) in sorted(links):
        ra, rb = by_id[a], by_id[b]
        srcs = [{"kind": k, "path": p, "locator": loc, "uses_a_word_of_divergence": fl, "tier": "EXTRACTED"}
                for (k, p, loc), fl in sorted(links[(a, b)].items())]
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
                  "final_audit_verdicts": [(fa_row.get(a) or {}).get(FA["verdict_key"]),
                                           (fa_row.get(b) or {}).get(FA["verdict_key"])]}
        st.update({"tier": "JUDGED_BY_RULE", "rule": STATEMENT_RULE % PAIR_CAP,
                   "not_a_measurement": "Assigned by the stated rule. No one re-read the two passages to produce it."})
        partners[a].add(b)
        partners[b].add(a)
        link_recs.append({
            "schema": SCHEMA, "record": "linkage", "pair": [a, b],
            "chunk_decision_ids": [cid[a], cid[b]], "spans": [ra["span"], rb["span"]],
            "asserts": "co-mention only: the sources below name both units; no similarity is asserted here",
            "sources": srcs,
            "treatment": {"confidence": [ra["confidence"], rb["confidence"]],
                          "unit_type": [ra["unit_type"], rb["unit_type"]],
                          "parent_collection": [ra["parent_collection"], rb["parent_collection"]],
                          "in_feed": [ra["confidence"] in SELECT, rb["confidence"] in SELECT], "tier": "MEASURED"},
            "treated_differently": bool(differs), "differs_in": differs, "statement": st})

    # units
    parent_n = {}
    for r in rows:
        parent_n[r["parent_collection"]] = parent_n.get(r["parent_collection"], 0) + 1
    ends = {}
    for r in order:
        a, _, b = r["span"].partition("-")
        if a not in web_pos or b not in web_pos:
            raise SystemExit("REFUSED: span %s is not on the row face" % r["span"])
        ends[r["decision_id"]] = (a, b)

    def seam(left_row, right_row):
        if left_row is None or right_row is None:
            return {"book_edge": True, "left_face": None, "right_face": None, "evidence_on_both_faces": None}
        lv, rv = ends[left_row["decision_id"]][1], ends[right_row["decision_id"]][0]
        left = {"verse": lv, "devices_at_verse": sorted(dev.get(lv, ())),
                "counted_marks_at_seam": sorted(k for k, s in counted.items() if rv in s)}
        right = {"verse": rv, "devices_at_verse": sorted(dev.get(rv, ()))}
        lo, ro = bool(left["devices_at_verse"] or left["counted_marks_at_seam"]), bool(right["devices_at_verse"])
        return {"book_edge": False, "left_face": left, "right_face": right,
                "marks_at_seam_recorded_not_counted": sorted(k for k, s in recorded.items() if rv in s),
                "evidence_on_left_face": lo, "evidence_on_right_face": ro, "evidence_on_both_faces": lo and ro}
    CK = P["challenge_kind"]
    LANDED = set(P["landed_dispositions"])
    feed, units = [], []
    stats = {"sentences_kept": 0, "filtered": 0, "capped": 0, "short": 0, "fallback": 0}
    for i, r in enumerate(order):
        rid, span = r["decision_id"], r["span"]
        prev_r, next_r = (order[i - 1] if i else None), (order[i + 1] if i + 1 < len(order) else None)
        w1, w2 = ends[rid]
        span_v = web[web_pos[w1]:web_pos[w2] + 1]
        zone_held = sorted(v for v in span_v if v in zone_verses)
        lang_seam = r["language"] == "mixed" or any(n is not None and n["language"] != r["language"]
                                                    for n in (prev_r, next_r))
        onset, close = seam(prev_r, r), seam(r, next_r)
        pairs, verdicts_differ = {}, False
        for a, b in P["blind_lane_pairs"]:
            both = rid in reviewed[a] and rid in reviewed[b]
            ca, cb = lane_counts[a].get(rid, {}), lane_counts[b].get(rid, {})
            chal = [ca.get(CK, 0) > 0, cb.get(CK, 0) > 0]
            differ = both and chal[0] != chal[1]
            verdicts_differ = verdicts_differ or differ
            pairs["%s|%s" % (a, b)] = {"reviewed_by_both": both, a: dict(sorted(ca.items())),
                                       b: dict(sorted(cb.items())), "lodged_a_defect": chal, "differ": differ}
        mine = sorted(f for f, rs in finding_rows.items() if rid in rs)
        kt, dcount, landed_defects, later_n = {}, {}, 0, 0
        ctrl = controlling.get(rid)
        for f in mine:
            lane, kind, tier, _p = finding_meta[f]
            if lane in later:
                later_n += 1
                continue
            k = "%s/%s" % (kind, tier)
            kt[k] = kt.get(k, 0) + 1
            dd = (disp.get(ctrl) or {}).get(f, "not_named_in_the_controlling_ruling")
            dcount[dd] = dcount.get(dd, 0) + 1
            if kind == CK and dd in LANDED:
                landed_defects += 1
        far = fa_row.get(rid) or {}
        qs = q_by_row[rid]
        routed_ids = [q["question_id"] for q in qs if q["kind"] == "routed_end_review_item"]
        limit_ids = [q["question_id"] for q in qs if q["measured"]["states_a_witness_limit"]]
        widest = max([CLASS_ORDER.index(q["blast_radius"]["class"]) for q in qs], default=None)
        if limit_ids:
            ans = "a_witness_limit_is_stated"
        elif onset["evidence_on_both_faces"] or (onset["book_edge"] and dev.get(span_v[0])):
            ans = "seam_evidence_present_in_the_witness_layers"
        else:
            ans = "left_out"
        feat = {"zone": bool(zone_held), "lang": lang_seam, "contested": verdicts_differ,
                "one_face": onset["evidence_on_both_faces"] is False, "routed": bool(routed_ids)}
        concern = ("numbering_zone_seam" if feat["zone"] else "language_seam" if feat["lang"] else
                   "contested_between_lanes" if feat["contested"] else
                   "seam_evidence_on_one_face_or_none" if feat["one_face"] else
                   "open_question_carried" if feat["routed"] else "reading_rests_on_prose")
        classes = []
        if zone_held:
            classes.append("numbering_zone")
        if lang_seam:
            classes.append("language_seam")
        if parent_n[r["parent_collection"]] > 1:
            classes.append("shared_frame")
        nb = [n["span"] for n in (prev_r, next_r) if n is not None]
        if nb:
            classes.append("shared_seam")
        if widest is not None and widest >= 2:
            classes.append("convention_reach")
        if partners[rid]:
            classes.append("linked_units")
        risk = []
        if zone_held:
            risk.append("This unit holds a verse where the witnesses number the text differently, so every reference "
                        "into it must name the witness whose numbering it uses.")
        if lang_seam:
            risk.append("It stands at a change of language, or holds one.")
        if len(nb) == 1:
            risk.append("It shares a seam with the adjacent unit at %s, so moving that boundary moves two units." % nb[0])
        elif nb:
            risk.append("It shares seams with the adjacent units at %s, so moving either boundary moves two units."
                        % " and ".join(nb))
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
        score = ({"low": 2, "medium_low": 1}.get(r["confidence"], 0) + (1 if verdicts_differ else 0)
                 + (1 if landed_defects else 0) + (1 if onset["evidence_on_both_faces"] is False else 0)
                 + (1 if routed_ids else 0) + (1 if (zone_held or lang_seam) else 0))
        in_feed = r["confidence"] in SELECT
        derivation = None
        if in_feed:
            fstate = P["final_state_map"].get(far.get(FA["verdict_key"]))
            if fstate is None:
                raise SystemExit("REFUSED: %s has final-audit verdict %r, which final_state_map does not hold"
                                 % (rid, far.get(FA["verdict_key"])))
            parts, filt_n, cap_n, short_n = bk.clean_sentences(r.get("device_notes"), P["prose"]["cap_device_notes"])
            n_notes = len(parts)
            alt, filt_a, cap_a, short_a = bk.clean_sentences(r.get("strongest_rejected_alternative"),
                                                             P["prose"]["cap_alternative"])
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
                "filter": "filtered means the sentence carries a witness-script codepoint, a critical sign, a double "
                          "quotation mark, an internal code or process talk (parameter file, prose); too short means "
                          "under %d characters; over cap means usable but past the limit of %d sentences from "
                          "device_notes and %d from strongest_rejected_alternative; sentences the row marks INFERRED "
                          "are taken first" % (P["prose"]["min_sentence"], P["prose"]["cap_device_notes"],
                                               P["prose"]["cap_alternative"])}
            feed.append({
                "model_id": P["model_id"], "book": BOOK, "span": span, "chunk_decision_id": cid[rid],
                "confidence": r["confidence"],
                "observed_substrate_signals": list(r.get("observed_substrate_signals") or []),
                "review_packet_final_state": fstate,
                "chunk_review_status": r["review_status"],
                "candidate_hold_state": r["candidate_hold_state"],
                "non_authorizing": True, "concern_type": concern, "why_low_confidence": why,
                "possible_downstream_risk": " ".join(risk) or None,
                "suggested_reviewer": ("human_owner" if feat["zone"] else
                                       "convergence" if (feat["contested"] or feat["routed"]) else
                                       "literary_form_reviewer"),
                "proposed_atlas_action": "consider_only", "atlas_promotion_authority": "none"})
        units.append({
            "schema": SCHEMA, "record": "unit", "chunk_decision_id": cid[rid],
            "internal_decision_id": rid, "writer_decision_id": r["writer_decision_id"], "span": span,
            "in_feed": in_feed,
            "measured": {
                "tier": "MEASURED by this tool over the pinned records, except where a field says REPORTED",
                "confidence_recorded": r["confidence"], "review_status_recorded": r["review_status"],
                "candidate_hold_state_recorded": r["candidate_hold_state"], "unit_type": r["unit_type"],
                "parent_collection": r["parent_collection"], "language": r["language"],
                "signals": list(r.get("observed_substrate_signals") or []),
                "verses": len(span_v), "words_primary": sum(prim_words.get(v, 0) for v in span_v),
                "words_secondary": sum(sec_words.get(v, 0) for v in span_v),
                "holds_a_verse_where_the_witnesses_number_differently": bool(zone_held),
                "numbering_zone_verses_held": zone_held, "at_or_holding_a_language_change": lang_seam,
                "contested_between_blind_lanes": {
                    "verdicts_differ": verdicts_differ, "pairs": pairs,
                    "rule": "for each pair of blind lanes that both reviewed the unit: one lodged a %s finding on it "
                            "and the other did not" % CK},
                "severities_landed": {
                    "severity_field": "the book's findings carry no severity field (%d findings do); kind and tier "
                                      "stand in for it" % severity_fields,
                    "blind_lane_findings_by_kind_and_tier": dict(sorted(kt.items())),
                    "dispositions_in_the_controlling_ruling": dict(sorted(dcount.items())),
                    "defects_landed": landed_defects,
                    "controlling_ruling": ctrl,
                    "controlling_ruling_tier": "REPORTED (the final audit names it)",
                    "later_lane_findings": later_n},
                "packets_naming_this_unit": sorted(packets_naming[rid]),
                "final_audit": {"verdict": far.get(FA["verdict_key"]), "ruling_verdict": far.get(FA["ruling_verdict_key"]),
                                "corrections_by_the_ruling": far.get(FA["corrections_key"]),
                                "late_changes": len(far.get(FA["late_key"]) or []), "tier": "REPORTED"},
                "seam_evidence": {"onset": onset, "close": close,
                                  "note": "presence of a counted paragraph mark at the seam or of a counted device "
                                          "at the verse (control families excluded); presence is not strength"},
                "answerable_from_the_witnesses": {
                    "value": ans, "open_questions_stating_a_witness_limit": limit_ids,
                    "left_out_means": "no packet states a witness limit for this unit and its onset seam does not "
                                      "carry evidence on both faces, so nothing here derives an answer; the rating "
                                      "is left out rather than guessed"},
            },
            "derivation": derivation,
            "dependency": {"classes": classes, "neighbour_spans": nb,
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
    routed_from_prefixup = sum(1 for it in routed if isinstance(it.get("source"), dict) and
                               mapper(docs.get("sp_durable/" + str(it["source"].get("path")), {}) or {}))
    header = {
        "schema": SCHEMA, "record": "header", "book": BOOK,
        "params_sha256": P["_sha256"],
        "inputs_sha256": dict(sorted(P["pins"].items())),
        "packets_read": [{"path": p, "sha256": g} for _n, p, g, _j in packets],
        "rulings_read": [{"path": p, "sha256": g} for _n, p, g, _j in rulings],
        "counts": {
            "final_rows": len(rows), "feed_rows": len(feed),
            "feed_rows_by_confidence": {c: sum(1 for f in feed if f["confidence"] == c) for c in SELECT},
            "feed_rows_by_final_state": {s: sum(1 for f in feed if f["review_packet_final_state"] == s)
                                         for s in sorted({f["review_packet_final_state"] for f in feed})},
            "feed_rows_held": sum(1 for f in feed if f["candidate_hold_state"] is not None),
            "packets_read": len(packets), "rulings_read": len(rulings),
            "rulings_in_manifest_with_the_pinned_digest": rulings_in_manifest_same_digest,
            "findings_in_lane_packets": len(finding_rows), "findings_carrying_a_severity_field": severity_fields,
            "ids_carried_by_a_fixup_map": mapped_hits["ids_carried_by_a_fixup_map"],
            "routed_items_sourced_from_a_prefixup_ruling": routed_from_prefixup,
            "units_contested_between_blind_lanes": sum(1 for u in units if u["measured"]["contested_between_blind_lanes"]["verdicts_differ"]),
            "units_with_a_defect_landed": sum(1 for u in units if u["measured"]["severities_landed"]["defects_landed"]),
            "onsets": {"both_faces": sum(1 for u in units if u["measured"]["seam_evidence"]["onset"]["evidence_on_both_faces"] is True),
                       "not_both": sum(1 for u in units if u["measured"]["seam_evidence"]["onset"]["evidence_on_both_faces"] is False),
                       "book_edge": sum(1 for u in units if u["measured"]["seam_evidence"]["onset"]["book_edge"])},
            "answerable": {v: sum(1 for u in units if u["measured"]["answerable_from_the_witnesses"]["value"] == v)
                           for v in ("a_witness_limit_is_stated", "seam_evidence_present_in_the_witness_layers", "left_out")},
            "units_in_a_numbering_zone": sum(1 for u in units if u["measured"]["holds_a_verse_where_the_witnesses_number_differently"]),
            "open_questions": len(questions),
            "open_questions_by_kind": {k: sum(1 for q in questions if q["kind"] == k)
                                       for k in ("routed_end_review_item", "unresolved_in_packet", "unresolved_in_ruling")},
            "open_questions_by_blast_radius": {c: sum(1 for q in questions if q["blast_radius"]["class"] == c) for c in CLASS_ORDER},
            "linkages": len(link_recs), "linkages_treated_differently": len(diff),
            "statements": {k: sum(1 for l in link_recs if l["statement"]["verdict"] + "/" + l["statement"].get("basis", "")[:40] == k)
                           for k in sorted({l["statement"]["verdict"] + "/" + l["statement"].get("basis", "")[:40] for l in link_recs})},
            "hardness": {h: sum(1 for u in units if u["judged"]["atlas_hardness"] == h) for h in ("high", "medium", "low")},
            "concern_types": {c: sum(1 for f in feed if f["concern_type"] == c) for c in sorted({f["concern_type"] for f in feed})},
            "why_low_confidence": stats},
        "tier": "MEASURED: every count is produced by this tool"}
    return feed, [header] + units + questions + link_recs, rows


def roots(argv):
    vals = {"--params": HERE / "book_params.v1.json", "--book-root": HERE.parent, "--out-root": None}
    for flag in vals:
        if flag in argv:
            vals[flag] = Path(argv[argv.index(flag) + 1])
    return vals["--params"], vals["--book-root"], (vals["--out-root"] or vals["--book-root"])


def main():
    params, book_root, out_root = roots(sys.argv)
    feed, dims, _rows = build(params, book_root)
    names = load_params(params)["names"]
    out_rows = out_root / "deliverables" / names["feed"]
    out_dim = out_root / "deliverables" / names["dims"]
    a, b = dump(feed), dump(dims)
    if "--check" in sys.argv:
        ok = True
        for p, data in ((out_rows, a), (out_dim, b)):
            try:
                on = sha(p.read_bytes())
            except FileNotFoundError:
                on = "ABSENT"
            ok = ok and on == sha(data)
            print("%-34s on_disk %s  rebuilt %s" % (p.name, on[:12], sha(data)[:12]))
        print("DETERMINISTIC: MATCH" if ok else "DIFFERS")
        sys.exit(0 if ok else 1)
    out_rows.write_bytes(a)
    out_dim.write_bytes(b)
    print(json.dumps(dims[0]["counts"]))
    print("%-34s %d bytes  sha256 %s" % (out_rows.name, len(a), sha(a)))
    print("%-34s %d bytes  sha256 %s" % (out_dim.name, len(b), sha(b)))


if __name__ == "__main__":
    main()
