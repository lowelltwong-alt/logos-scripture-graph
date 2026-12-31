#!/usr/bin/env python3
"""Build one book's atlas candidate rows and the dimensions record the shared feed cannot hold (close-gate item 22).

This script is book-agnostic. Every name, path, digest, count, word list and reading order that belongs to a book is
in the parameter file (default: book_params.v1.json beside this script). Every input is a path that file names, with
its sha256; a moved input is a refusal. Nothing is discovered by scanning a directory.

Outputs, named by the parameter file:
  feed        one row per final row whose recorded confidence is in `select_confidence`, in the shared feed's fields
  dimensions  records told apart by `record`: header, unit (every final row), open_question, linkage

MEASURED, DEPENDENCY and JUDGED stay in separate blocks. A judged value is assigned by a rule printed beside it.

ROW IDS HAVE EPOCHS. A fix-up that merges or splits rows renumbers its part, so one id can mean different passages in
two packets. Each packet carries its `epoch` in the parameter file, each epoch names the row files it numbers by, and
an id is resolved to final rows by span overlap, never by its spelling. A seam written chapter:verse/chapter:verse is
resolved by its verses. A finding id that contains a row-like string (a lane prefix before it) is never a row id.

LINKAGES ARE CO-MENTION ONLY: a linkage says that a named packet entry names two units. It asserts no similarity.

Usage: gen_atlas_rows.py [--params FILE] [--book-root DIR] [--out-root DIR] [--check]
       --book-root  where inputs are read (default: the parent of this script's directory)
       --out-root   where outputs are written (default: the same parent)
       --check      rebuilds, compares bytes, writes nothing; the last line is MATCH (exit 0) or DIFFERS (exit 1)
No clock, no randomness, no directory scan.
"""
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLASS_ORDER = ("one_unit", "several_units", "one_book", "campaign_wide")
FEED_KEYS = ("model_id", "book", "span", "chunk_decision_id", "confidence", "observed_substrate_signals",
             "review_packet_final_state", "chunk_review_status", "candidate_hold_state", "non_authorizing",
             "concern_type", "why_low_confidence", "possible_downstream_risk", "suggested_reviewer",
             "proposed_atlas_action", "atlas_promotion_authority")
SEAM = re.compile(r"(?<![\d:.])(\d{1,3}):(\d{1,3})/(\d{1,3}):(\d{1,3})(?!\d)")
BLAST_RULE = ("campaign_wide if a campaign word occurs; else one_book if a convention word occurs, or no unit is "
              "named, or at least `wide_at` units are; else several_units if two or more units are named; else "
              "one_unit. A question with a convention word is never one_unit.")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def jl(b):
    return [json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()]


def dump(objs):
    return "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in objs).encode("utf-8")


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for k in sorted(o):
            yield from strings(o[k])
    elif isinstance(o, list):
        for x in o:
            yield from strings(x)


def text_of(o):
    return "\n".join(strings(o))


def plural(n, word):
    return "%d %s%s" % (n, word, "" if n == 1 else "s")


def tally(xs):
    out = {}
    for x in xs:
        out[x] = out.get(x, 0) + 1
    return dict(sorted(out.items()))


def letters(s):
    """Words as bare letters: no accent, point, sign, elision mark or case."""
    words = ["".join(c for c in w if unicodedata.category(c) in ("Lu", "Ll", "Lo")).casefold()
             for w in unicodedata.normalize("NFD", s).split()]
    return [w for w in words if w]


class Book:
    """The pinned inputs of one book, opened through its parameter file."""

    def __init__(self, params, root):
        self.p, self.root, self.code = params, root, params["book"]
        p, inp = params, params["inputs"]
        self.manifest = {o["path"]: o["sha256"] for o in json.loads(self.pin(inp["manifest"]).decode("utf-8"))["outputs"]}
        self.rows = jl(self.pin(inp["rows"]))
        self.order = sorted(self.rows, key=lambda r: r["chunk_index_in_book"])
        self.by_id = {r["decision_id"]: r for r in self.rows}
        self.cid = {r["decision_id"]: p["chunk_id_format"] % r["chunk_index_in_book"] for r in self.rows}
        self.primary = self.verses(inp["primary_witness"])
        self.secondary = self.verses(inp["secondary_witness"])
        self.order_v = list(self.primary)
        self.pos = {v: i for i, v in enumerate(self.order_v)}
        self.english = self.english_verses(inp["english_witness"])
        self.span = {k: self.parse_span(r["span"]) for k, r in self.by_id.items()}
        self.unit_at = {}
        for k in sorted(self.span):
            a, b = self.span[k]
            for v in self.order_v[self.pos[a]:self.pos[b] + 1]:
                if v in self.unit_at:
                    raise SystemExit("REFUSED: %s is in two final rows" % self.ref(v))
                self.unit_at[v] = k
        if len(self.unit_at) != len(self.order_v):
            raise SystemExit("REFUSED: the final rows do not cover every verse")
        self.rowref = re.compile(p["patterns"]["row_id"])
        self.epochs = {name: self.epoch_map(files) for name, files in sorted(p["id_epochs"].items())}
        self.docs = {d["path"]: dict(d, data=json.loads(self.pin(d).decode("utf-8"))) for d in p["packets"]}

    def pin(self, entry):
        b = (self.root / entry["path"]).read_bytes()
        if sha(b) != entry["sha256"]:
            raise SystemExit("REFUSED: %s moved since it was pinned" % entry["path"])
        if entry.get("in_manifest") and \
                self.manifest.get(self.p["manifest_path_prefix"] + entry["path"]) != entry["sha256"]:
            raise SystemExit("REFUSED: %s is not in the manifest of landed outputs at this digest" % entry["path"])
        return b

    def parse_ref(self, s):
        m = re.fullmatch(re.escape(self.code) + r"\.(\d+)\.(\d+)", s or "")
        return (int(m.group(1)), int(m.group(2))) if m else None

    def ref(self, v):
        return "%s.%d.%d" % (self.code, v[0], v[1])

    def parse_span(self, s):
        a, _, b = s.partition("-")
        a, b = self.parse_ref(a), self.parse_ref(b or a)
        if a not in self.pos or b not in self.pos or self.pos[a] > self.pos[b]:
            raise SystemExit("REFUSED: span %s is not on the primary witness" % s)
        return a, b

    def verses(self, entry):
        out = {}
        for line in self.pin(entry).decode("utf-8").splitlines():
            k, _, t = line.partition("\t")
            if self.parse_ref(k):
                out[self.parse_ref(k)] = t
        return out

    def english_verses(self, entry):
        ch, out, pat = None, [], self.p["patterns"]
        for line in self.pin(entry).decode("utf-8").splitlines():
            m = re.match(pat["english_chapter"], line)
            if m:
                ch = int(m.group(1))
                continue
            m = re.match(pat["english_verse"], line)
            if m and ch and re.sub(pat["english_note"], "", m.group(2)).strip():
                out.append((ch, int(m.group(1))))
        return out

    def epoch_map(self, files):
        out = {}
        for f in files:
            for r in jl(self.pin(f)):
                a, b = self.parse_span(r["span"])
                out[r["decision_id"]] = sorted({self.unit_at[v] for v in self.order_v[self.pos[a]:self.pos[b] + 1]})
        return out

    def resolve(self, rid, epoch):
        return self.epochs[epoch].get(rid, [])

    def named(self, text, epoch):
        """{final row id: sorted forms that name it}. A form is an id as written, or a seam as written."""
        out = {}
        for m in self.rowref.finditer(text):
            for k in self.resolve(m.group(0), epoch):
                out.setdefault(k, set()).add(m.group(0))
        for m in SEAM.finditer(text):
            a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
            if a in self.pos and b in self.pos and self.pos[b] == self.pos[a] + 1:
                for v in (a, b):
                    out.setdefault(self.unit_at[v], set()).add("seam " + m.group(0))
        return {k: sorted(v) for k, v in sorted(out.items())}

    @staticmethod
    def pairs(names):
        """Pairs of units, leaving out a pair that only one split row id produced."""
        ks = sorted(names)
        return [(a, b) for i, a in enumerate(ks) for b in ks[i + 1:]
                if not (len(names[a]) == 1 and names[a] == names[b] and not names[a][0].startswith("seam "))]


class Prose:
    """Chooses sentences of a row's own prose that can travel. Nothing is rewritten."""

    def __init__(self, q):
        self.q = q
        self.bar = [re.compile(v, re.I if k in q["ignore_case"] else 0) for k, v in sorted(q["filters"].items())]
        self.rank = [re.compile(x, re.I) for x in q["reason_ranks"]]
        self.split = [re.compile(x) for x in q["sentence_splits"]]

    def usable(self, text, splitter):
        kept, stats = [], {"filtered": 0, "short": 0}
        for s in splitter.split((text or "").replace("\n", " ")):
            s = s.strip()
            if not s:
                continue
            if any(r.search(s) for r in self.bar):
                stats["filtered"] += 1
            elif len(s) < self.q["min_sentence"]:
                stats["short"] += 1
            else:
                kept.append(s)
        return kept, stats

    def grade(self, s):
        for i, r in enumerate(self.rank):
            if r.search(s):
                return i
        return len(self.rank)

    def choose(self, row, fields, limit, taken=(), first=None):
        """Best-ranked sentences over [field, worst rank allowed] pairs, by rank, then field, then written order.

        `first` is a pattern whose matches come before everything else.
        The first split (whole sentences) is used if it leaves anything; a later, finer split only if it does not."""
        total = {"filtered": 0, "short": 0, "over_cap": 0}
        for n, sp in enumerate(self.split):
            pool = []
            for fi, (f, worst) in enumerate(fields):
                kept, st = self.usable(row.get(f), sp)
                if n == 0:
                    total["filtered"] += st["filtered"]
                    total["short"] += st["short"]
                pool += [(0 if first and first.match(s) else 1, self.grade(s), fi, i, f, s) for i, s in enumerate(kept)
                         if self.grade(s) <= worst and not any(s in t or t in s for t in taken)]
            if pool:
                pool.sort()
                total["over_cap"] = max(0, len(pool) - limit)
                return [(f, s if s[-1] in ".;" else s + ".", g) for _p, g, _a, _b, f, s in pool[:limit]], total
        return [], total


def build(params, root):
    p, bk, prose = params, Book(params, root), Prose(params["prose"])
    by_id, order, cid = bk.by_id, bk.order, bk.cid
    known, rules, voc = sorted(by_id), p["rules"], p["vocabulary"]
    camp_re, conv_re = re.compile(voc["campaign"], re.I), re.compile(voc["convention"], re.I)
    limit_re, strip_re = re.compile(voc["witness_limit"], re.I), re.compile(voc["strip_before_matching"], re.I)
    field_re = {k: re.compile(v, re.I) for k, v in sorted(voc["field_words"].items())}
    cap, select, er_list = rules["pair_cap"], p["select_confidence"], p["end_review_list"]

    # the witnesses, the marks and the devices
    if bk.english != bk.order_v:
        raise SystemExit("REFUSED: the English witness does not number the same verses as the primary")
    differ_v = {v for v in bk.secondary if v in bk.primary and letters(bk.primary[v]) != letters(bk.secondary[v])}
    absent_v = {v for v in bk.primary if v not in bk.secondary}
    for name, got in (("primary_verses", len(bk.primary)), ("secondary_verses", len(bk.secondary)),
                      ("differing_verses", len(differ_v)), ("final_rows", len(by_id))):
        if p["expected_counts"][name] != got:
            raise SystemExit("REFUSED: %s is %d, the parameter file expects %d" % (name, got, p["expected_counts"][name]))
    marks = json.loads(bk.pin(p["inputs"]["marks"]).decode("utf-8"))
    mark_at = {bk.parse_ref(v) for v in marks[p["marks"]["primary_starts"]]}
    sign_at = {bk.parse_ref(v) for v in marks[p["marks"]["secondary_signs"]]}
    inv, dk = json.loads(bk.pin(p["inputs"]["inventory"]).decode("utf-8")), p["devices"]
    roles, members = inv[dk["constants"]][dk["roles"]], inv[dk["constants"]][dk["members"]]
    dev = {}
    for fam in sorted(roles):
        for key in members[fam]:
            for side in (dk["primary_key"], dk["secondary_key"]):
                for v in inv[dk["formulae"]][key].get(side) or []:
                    dev.setdefault(bk.parse_ref(v), {}).setdefault(fam, set()).add(side)

    def devices(v):
        return [{"family": f, "inventory_role": roles[f], "in": sorted(dev[v][f])} for f in sorted(dev.get(v, {}))]

    # per-unit packet measurements, and the entries a linkage can come from
    lanes_of = p["blind_lanes"]
    found = {k: {x: [] for x in lanes_of} for k in known}
    boss = {k: {"corrections_ordered": 0, "fixup_orders": 0, "row_changes_of_the_whole_book_ruling": 0} for k in known}
    targets, audit, f_rows, f_disp, links = {k: {} for k in known}, {}, {}, {}, {}
    skipped = []

    def link(a, b, kind, path, loc, na, nb):
        if a > b:
            a, b, na, nb = b, a, nb, na
        links.setdefault((a, b), {})[(kind, path, loc)] = (list(na), list(nb))

    def entry_links(kinds, doc, loc, entry, own):
        names = bk.named(text_of(entry), doc["epoch"])
        if len(set(names) | set(own)) > cap:
            skipped.append((doc["path"], loc))
            return
        for a in own:
            for b in sorted(names):
                if b not in own:
                    link(a, b, kinds[0], doc["path"], loc, ["the entry's own row"], names[b])
        for a, b in bk.pairs(names):
            if (a in own) == (b in own):
                link(a, b, kinds[1], doc["path"], loc, names[a], names[b])

    ordered_docs = [bk.docs[x] for x in sorted(bk.docs)]
    for doc in ordered_docs:
        d, ep = doc["data"], doc["epoch"]
        if doc["role"] == "lens":
            for i, it in enumerate(d["findings"]):
                rows_ = bk.resolve(it["row_id"], ep)
                if not rows_:
                    raise SystemExit("REFUSED: %s findings[%d] names no known row" % (doc["path"], i))
                f_rows[(doc["part"], it["id"])] = list(rows_)
                for k in rows_:
                    found[k][doc["lane"]].append((doc["part"], it["id"], it["kind"], it["tier"], it["field"]))
        elif doc["role"] == "boss":
            for name, key in (("corrections_in_order", "corrections_ordered"), ("fixup_orders", "fixup_orders")):
                for it in d.get(name) or []:
                    for k in bk.resolve(it["row_id"], ep):
                        boss[k][key] += 1
                        for f in it.get("from_findings") or []:
                            have = f_rows.setdefault((doc["part"], f), [])
                            if not f.startswith(tuple(lanes_of)) and k not in have:
                                have.append(k)
            for it in d["rulings"]:
                f_disp.setdefault((doc["part"], it["finding_id"]), {})[doc["round"]] = it["disposition"]
        elif doc["role"] == "whole_book":
            for it in d.get("row_changes_requested") or []:
                for k in bk.resolve(it["row_id"], ep):
                    boss[k]["row_changes_of_the_whole_book_ruling"] += 1
        elif doc["role"] == "audit":
            for it in d["rows"]:
                for k in bk.resolve(it["row"], ep):
                    audit[k] = {"verdict": it["verdict"], "covering_ruling": it["ruling"],
                                "ruling_verdict": it["ruling_verdict"]}
        for it in d.get("target_answers") or []:
            for r in it.get("rows") or []:
                for k in bk.resolve(r, ep):
                    targets[k].setdefault(it["target"], {})[doc["label"]] = it.get("follows_disposition")
    if sorted(audit) != known:
        raise SystemExit("REFUSED: the audit record does not cover every final row")
    for doc in ordered_docs:
        for name in p["linkage_lists"].get(doc["role"], []):
            for i, it in enumerate(doc["data"].get(name) or []):
                own = []
                if isinstance(it, dict):
                    if it.get("row_id") or it.get("row"):
                        own = bk.resolve(it.get("row_id") or it.get("row"), doc["epoch"])
                    elif it.get("finding_id"):
                        own = f_rows.get((doc.get("part"), it["finding_id"]), [])
                entry_links(("named_inside_a_review_entry_on_the_other_unit", "named_together_in_a_review_entry")
                            if doc["role"] in ("lens", "boss", "audit") else
                            ("named_inside_a_whole_book_entry_on_the_other_unit",
                             "named_together_in_a_class_or_whole_book_ruling"), doc, "%s[%d]" % (name, i), it, own)

    # open questions
    questions, q_text = [], {}

    def question(qid, kind, path, locator, text, names, state, is_open, also=(), asked=None):
        t = strip_re.sub(" ", text)
        camp = sorted({m.group(0).lower() for m in camp_re.finditer(strip_re.sub(" ", asked or text))})
        conv = sorted({m.group(0).lower() for m in conv_re.finditer(t)})
        n = len(names)
        cls = ("campaign_wide" if camp else "one_book" if conv or n == 0 or n >= rules["wide_at"]
               else "several_units" if n >= 2 else "one_unit")
        first = prose.usable(text, prose.split[0])[0]
        q_text[qid] = text
        questions.append({
            "schema": p["schemas"]["dimensions"], "record": "open_question", "question_id": qid, "kind": kind,
            "source": {"path": path, "locator": locator, "also_listed_at": list(also), "tier": "EXTRACTED"},
            "state": state, "open": is_open, "text_sha256": sha(text.encode("utf-8")),
            "first_sentence_that_can_travel": first[0] if first else None,
            "measured": {"units_named": sorted(names), "named_as": names, "units_named_count": n,
                         "chunk_decision_ids": [cid[k] for k in sorted(names)],
                         "parents_named": sorted({by_id[k]["parent_collection"].split(" ")[0] for k in names}),
                         "convention_words": conv, "campaign_words": camp,
                         "states_a_witness_limit": bool(limit_re.search(text)), "tier": "MEASURED"},
            "blast_radius": {"class": cls, "tier": "JUDGED_BY_RULE", "rule": BLAST_RULE, "wide_at": rules["wide_at"],
                             "not_a_measurement": "The class is assigned by the stated rule over the measured fields "
                                                  "above. No one re-read the question to produce it."}})

    def main_text(e):
        if isinstance(e, dict):
            e = next((str(e[k]) for k in ("question", "item", "what") if e.get(k)), text_of(e))
        return re.sub(r"\s+", " ", e).strip()

    def ledger_doc(path):
        pre = p["ledger_path_prefix"]
        return bk.docs.get(path[len(pre):]) if path.startswith(pre) else None
    routed = jl(bk.pin(p["inputs"]["routed"]))
    covered = {(s["path"], s["position"]) for it in routed for s in (it["source"], it.get("earlier") or {}) if s.get("position")}
    extras = {}
    for doc in ordered_docs:
        for i, e in enumerate(doc["data"].get(er_list) or []):
            if (p["ledger_path_prefix"] + doc["path"], i + 1) not in covered:
                extras.setdefault(main_text(e), []).append((doc, i, e))
    for it in routed:
        doc = ledger_doc(it["source"]["path"])
        text = " ".join(str(it.get(k) or "") for k in ("what", "why"))
        src = doc["data"].get(er_list) if doc else None
        src = src[it["source"]["position"] - 1] if src and it["source"].get("position") else None
        if isinstance(src, dict) and src.get("row_id"):  # the ledger leaves this field of the source entry out
            text += " [" + str(src["row_id"]) + "]"
        names = bk.named(text, doc["epoch"] if doc else p["default_epoch"])
        sid = it["source"].get("source_id")
        for k in f_rows.get((it.get("part"), sid), []):  # an item that points at a finding is about that finding's row
            names.setdefault(k, []).append("finding " + sid)
        is_open = it["status"] == p["routed_open_status"]
        question("routed:" + it["id"], "routed_end_review_item", p["inputs"]["routed"]["path"], "id=" + it["id"], text,
                 dict(sorted(names.items())),
                 "carried open to the end review" if is_open else it["status"].replace("_", " "), is_open,
                 ["%s %s[%d]" % (d["path"], er_list, i) for d, i, _e in extras.pop(main_text(str(it["what"])), [])],
                 main_text(str(it["what"])))
    for key in sorted(extras):
        (doc, i, e), rest = extras[key][0], extras[key][1:]
        text = text_of(e)
        question("%s#%s[%d]" % (doc["label"], er_list, i), "end_review_entry_not_in_the_routed_list", doc["path"],
                 "%s[%d]" % (er_list, i), text, bk.named(text, doc["epoch"]),
                 "listed for the end review by its author; no routed item carries its text or position; its later "
                 "disposition is not derived here", True, ["%s %s[%d]" % (d["path"], er_list, j) for d, j, _e in rest], key)
    for doc in ordered_docs:
        for i, u in enumerate(doc["data"].get("unresolved_uncertainty") or []):
            text = text_of(u)
            question("%s#unresolved_uncertainty[%d]" % (doc["label"], i),
                     "unresolved_in_packet" if doc["role"] == "lens" else "unresolved_in_ruling", doc["path"],
                     "unresolved_uncertainty[%d]" % i, text,
                     bk.named(text, p["entry_epochs"].get("%s unresolved_uncertainty[%d]" % (doc["path"], i), doc["epoch"])),
                     "raised as unresolved by its author; its later disposition is not derived here", True, (), main_text(u))
    questions.sort(key=lambda q: q["question_id"])
    q_by = {k: [] for k in known}
    for q in questions:
        names = q["measured"]["named_as"]
        for k in names:
            q_by[k].append(q)
        if 2 <= len(names) <= cap:
            for a, b in bk.pairs(names):
                link(a, b, "named_together_in_an_open_question", q["source"]["path"], q["question_id"], names[a], names[b])

    # what the whole-book ruling and the open items say about like rows treated differently
    tr = p["treatment_ruling"]
    tdoc = bk.docs[tr["path"]]
    body = next(e for e in tdoc["data"][tr["list"]] if e[tr["key"]] == tr["id"])[tr["field"]]
    for mk in (tr["unlike_from"], tr["distinct_from"], tr["end"], tr["calibration_sentence"]):
        if body.count(mk) != 1:
            raise SystemExit("REFUSED: marker not found once in the treatment ruling: %s" % mk)
    cut = [body.index(tr[x]) for x in ("unlike_from", "distinct_from", "end")]

    def clauses(text, epoch):
        """(units named by row id, treatment fields spoken of) per clause; a clause with no field word keeps the last
        one's. A seam does not count here: naming a seam is not weighing the rows on its two sides."""
        out, last = [], []
        for c in re.split(r"[;.]\s+|\s(?=\([a-z]\)\s)", text):
            last = [f for f in sorted(field_re) if field_re[f].search(c)] or last
            names = {k: [x for x in v if not x.startswith("seam ")] for k, v in bk.named(c, epoch).items()}
            out.append(({k: v for k, v in names.items() if v}, last))
        return out
    carried, say, tsrc = "inconsistency_carried_to_the_end_review", [], "%s:%s" % (tdoc["label"], tr["id"])
    for names, fs in clauses(body[cut[1]:cut[2]], tdoc["epoch"]):
        say.append(("real_distinction", "the_whole_book_ruling_weighed_the_two_rows_and_found_a_stated_reason", names, fs, tsrc))
    for names, fs in clauses(body[cut[0]:cut[1]], tdoc["epoch"]):
        say.append((carried, "the_whole_book_ruling_names_the_two_as_like_rows_treated_differently_with_no_stated_reason",
                    names, fs, tsrc))
    for it in routed:
        if it["status"] == p["routed_open_status"]:
            doc = ledger_doc(it["source"]["path"])
            for names, fs in clauses(str(it["what"]), doc["epoch"] if doc else p["default_epoch"]):
                say.append((carried, "an_open_end_review_item_asks_whether_the_two_should_be_treated_alike", names, fs,
                            "routed:" + it["id"]))
    src_path = {"routed:" + it["id"]: p["inputs"]["routed"]["path"] for it in routed}
    for _v, _b, names, fs, src in say:
        if fs and 2 <= len(names) <= cap:
            for a, b in bk.pairs(names):
                link(a, b, "named_together_in_one_clause_on_like_treatment", src_path.get(src, tdoc["path"]), src, names[a], names[b])
    other = {}
    for x in p["named_divergences"]:
        if x["source"] in q_text:
            hay, path = q_text[x["source"]], p["inputs"]["routed"]["path"]
        else:
            hay, path = text_of(next(e for e in bk.docs[x["path"]]["data"][x["list"]] if e[x["key"]] == x["id"])), x["path"]
        for anchor in x["anchors"]:
            if anchor not in hay:
                raise SystemExit("REFUSED: anchor not in %s: %s" % (x["source"], anchor))
        for a, b in x["pairs"]:
            other.setdefault(tuple(sorted((a, b))), []).append(
                {"matter": x["matter"], "verdict": x["verdict"], "basis": x["basis"], "sources": [x["source"]],
                 "anchors": x["anchors"], "tier": "JUDGED: read by the builder in the named entry"})
            link(a, b, "named_divergence", path, x["source"], x["anchors"], x["anchors"])

    link_recs, partners = [], {k: set() for k in known}
    worst = ("same_treatment", "real_distinction", "possible_inconsistency", carried)
    for a, b in sorted(links):
        ra, rb = by_id[a], by_id[b]
        stm = []
        for f in [f for f in p["treatment_fields"] if ra[f] != rb[f]]:
            hits = [s for s in say if a in s[2] and b in s[2] and f in s[3]]
            srcs = [tsrc]
            if hits:
                v, basis = hits[0][0], hits[0][1]
                srcs = sorted({h[4] for h in hits})
            elif f == tr["calibration_field"] and ra["writer_part"] != rb["writer_part"]:
                v, basis = "possible_inconsistency", ("different_writers_graded_the_two_and_the_whole_book_ruling_found_"
                                                      "the_scale_not_calibrated_alike_between_writers")
            elif f == tr["calibration_field"]:
                v, basis = "real_distinction", ("one_writer_graded_both_and_neither_the_whole_book_ruling_nor_an_open_"
                                                "item_names_the_pair")
            else:
                v, basis = "real_distinction", ("recorded_as_different_kinds_and_neither_the_whole_book_ruling_nor_an_"
                                                "open_item_names_the_pair_as_like")
            stm.append({"matter": f, "values": [ra[f], rb[f]], "verdict": v, "basis": basis, "sources": srcs,
                        "tier": "JUDGED_BY_RULE"})
        stm += other.get((a, b), [])
        partners[a].add(b)
        partners[b].add(a)
        link_recs.append({
            "schema": p["schemas"]["dimensions"], "record": "linkage", "pair": [a, b],
            "chunk_decision_ids": [cid[a], cid[b]], "spans": [ra["span"], rb["span"]],
            "asserts": "co-mention only: each source below names both units; no similarity is asserted here",
            "sources": [{"kind": k, "path": q, "locator": loc, "named_as": [x, y], "tier": "EXTRACTED"}
                        for (k, q, loc), (x, y) in sorted(links[(a, b)].items())],
            "treatment": dict({f: [ra[f], rb[f]] for f in p["treatment_fields"]},
                              parent_collection=[ra["parent_collection"], rb["parent_collection"]],
                              in_feed=[ra["confidence"] in select, rb["confidence"] in select], tier="MEASURED"),
            "treated_differently": bool(stm), "differs_in": [s["matter"] for s in stm],
            "statement": {"verdict": max([s["verdict"] for s in stm] or ["same_treatment"], key=worst.index),
                          "by_matter": stm,
                          "why": "the gravest verdict over the matters listed" if stm else
                                 "recorded confidence and unit type are equal, and no entry read for this build names "
                                 "another difference",
                          "not_a_measurement": "Assigned by the generator's stated rules from the named sources. No one "
                                               "re-read the two passages to produce it."}})

    # units
    parent_n = tally(r["parent_collection"] for r in bk.rows)

    def seam(left, right):
        if left is None or right is None:
            return {"book_edge": True, "left_face": None, "right_face": None, "evidence_on_both_faces": None}
        lv, rv = bk.span[left["decision_id"]][1], bk.span[right["decision_id"]][0]
        ld, rd = devices(lv), devices(rv)
        return {"book_edge": False, "left_face": {"verse": bk.ref(lv), "devices": ld},
                "right_face": {"verse": bk.ref(rv), "devices": rd, "primary_edition_paragraph_mark": rv in mark_at},
                "evidence_on_left_face": bool(ld), "evidence_on_right_face": bool(rd),
                "evidence_on_both_faces": bool(ld and rd),
                "closing_device_then_onset_device": any(x["inventory_role"] == dk["closing_role"] for x in ld)
                and any(x["inventory_role"] == dk["onset_role"] for x in rd),
                "same_parent": left["parent_collection"] == right["parent_collection"],
                "witnesses_differ_at": [bk.ref(v) for v in (lv, rv) if v in differ_v],
                "absent_from_secondary": [bk.ref(v) for v in (lv, rv) if v in absent_v]}

    def result(fs):
        return "defect" if any(f[2] == "DEFECT" for f in fs) else "concern" if fs else "no_finding"
    feed, units = [], []
    stats = {"rows_with_a_stated_grade_reason": 0, "sentences_kept": 0, "filtered": 0, "short": 0, "over_cap": 0, "composed": 0}
    for i, r in enumerate(order):
        k = r["decision_id"]
        prev_r, next_r = (order[i - 1] if i else None), (order[i + 1] if i + 1 < len(order) else None)
        a, b = bk.span[k]
        vs = bk.order_v[bk.pos[a]:bk.pos[b] + 1]
        onset, close = seam(prev_r, r), seam(r, next_r)
        res = {x: result(found[k][x]) for x in lanes_of}
        contested = len({x == "defect" for x in res.values()}) > 1
        raised, landed, disp = [], [], {}
        for x in lanes_of:
            for part, fid, kind, tier, _field in found[k][x]:
                dd = f_disp.get((part, fid), {})
                if not dd.get("first"):
                    raise SystemExit("REFUSED: finding %s of %s has no first-round disposition" % (fid, part))
                raised.append(kind + ":" + tier)
                if dd["first"] != p["dismissed_word"]:
                    landed.append(kind + ":" + tier)
                for rnd in sorted(dd):
                    disp.setdefault(rnd, []).append(dd[rnd])
        asked = {x: sorted({f[4] for f in found[k][x] if f[4] in p["seam_or_grade_fields"]}) for x in lanes_of}
        qs = q_by[k]
        open_qs = [q for q in qs if q["open"]]
        routed_ids = [q["question_id"] for q in open_qs if q["kind"] == "routed_end_review_item"]
        limit_ids = [q["question_id"] for q in qs if q["measured"]["states_a_witness_limit"]]
        widest = max([CLASS_ORDER.index(q["blast_radius"]["class"]) for q in open_qs], default=None)
        zone = [v for v in vs if v in absent_v]
        edge = any(s.get("absent_from_secondary") for s in (onset, close))
        one_face = onset["evidence_on_both_faces"] is False
        ans = ("a_witness_limit_is_stated" if limit_ids else "device_evidence_stands_on_both_faces_of_the_onset_seam"
               if onset["evidence_on_both_faces"] else "left_out")
        concern = ("verses_absent_from_the_secondary_witness" if zone else "contested_between_lanes" if contested else
                   "open_question_carried" if routed_ids else "seam_evidence_on_one_face_or_none" if one_face else
                   "reading_rests_on_prose")
        nb = [n["span"] for n in (prev_r, next_r) if n is not None]
        sib = parent_n[r["parent_collection"]] - 1
        classes = [c for c, on in (("verses_absent_from_the_secondary_witness", zone), ("shared_frame", sib), ("shared_seam", nb),
                                   ("convention_reach", widest is not None and widest >= 2), ("linked_units", partners[k])) if on]
        risk = []
        if zone:
            risk.append("It holds %s that the secondary witness does not print, so any use of it must carry that "
                        "absence." % plural(len(zone), "verse"))
        elif edge:
            risk.append("It borders a verse that the secondary witness does not print, so that seam rests on the "
                        "primary witness alone.")
        if len(nb) == 1:
            risk.append("It shares a seam with the adjacent unit at %s, so moving that boundary moves two units." % nb[0])
        elif nb:
            risk.append("It shares seams with the adjacent units at %s, so moving either boundary moves two units."
                        % " and ".join(nb))
        if sib:
            risk.append("It sits inside a frame shared with %s of this book." % plural(sib, "other unit"))
        if open_qs:
            risk.append("%s on record name%s it, the widest of them classed %s."
                        % (plural(len(open_qs), "question"), "s" if len(open_qs) == 1 else "",
                           CLASS_ORDER[widest].replace("_", " ")))
        if partners[k]:
            risk.append("The review record names it together with %s." % plural(len(partners[k]), "other unit"))
        points = {"recorded_confidence": rules["confidence_points"].get(r["confidence"], 0),
                  "one_lane_alone_raised_a_defect": int(contested),
                  "a_defect_landed": int(any(x.startswith("DEFECT:") for x in landed)),
                  "onset_seam_lacks_device_evidence_on_a_face": int(one_face),
                  "named_by_an_open_routed_item": int(bool(routed_ids)),
                  "holds_or_borders_verses_absent_from_the_secondary_witness": int(bool(zone) or edge)}
        score, in_feed, derivation = sum(points.values()), r["confidence"] in select, None
        if in_feed:
            key = "%s|%s|%s" % (r["review_status"], r["candidate_hold_state"], audit[k]["verdict"])
            if key not in p["final_state"]:
                raise SystemExit("REFUSED: no final state is defined for %s (%s)" % (k, key))
            q = p["prose"]
            got, st = prose.choose(r, q["reason_fields"], q["reason_limit"])
            is_rival = re.compile(q["rival_pattern"], re.I)
            rival, st2 = prose.choose(r, [[q["rival_field"], len(prose.rank)]], 1, [s for _f, s, _g in got], is_rival)
            parts = [s for _f, s, _g in got] + [q["rival_prefix" if is_rival.match(s) else "rival_remark_prefix"] + s
                                                for _f, s, _g in rival]
            why = " ".join(parts) if parts else (
                "Recorded at %s confidence for %s; no sentence of the row's boundary reasoning passes the transcription "
                "filter (witness bytes, quotations, internal codes, process talk), so its reason is not transcribed here."
                % (r["confidence"], r["span"]))
            stated = any(g == 0 for _f, _s, g in got + rival)
            stats["rows_with_a_stated_grade_reason"] += stated
            stats["sentences_kept"] += len(parts)
            stats["composed"] += not parts
            for x in ("filtered", "short", "over_cap"):
                stats[x] += st[x] + st2[x]
            derivation = {
                "sentences": [{"row_field": f, "rank": g, "sha256": sha(s.encode("utf-8"))} for f, s, g in got + rival],
                "a_sentence_states_the_grade_reason": stated, "composed_not_transcribed": not parts,
                "sentences_filtered": st["filtered"] + st2["filtered"], "sentences_too_short": st["short"] + st2["short"],
                "usable_but_over_cap": st["over_cap"] + st2["over_cap"],
                "rule": "verbatim sentences of the row's own prose, ranked by the parameter file's reason_ranks (0 = the "
                        "row says why it is graded as it is), then field order, then written order; a sentence with "
                        "witness script, a quotation, an internal code, process talk or boilerplate does not travel"}
            feed.append(dict(zip(FEED_KEYS, (
                p["model_id"], bk.code, r["span"], cid[k], r["confidence"], list(r.get("observed_substrate_signals") or []),
                p["final_state"][key], r["review_status"], r["candidate_hold_state"], True, concern, why, " ".join(risk),
                "human_owner" if zone else "convergence" if contested or routed_ids else "literary_form_reviewer",
                "consider_only", "none"))))
        units.append({
            "schema": p["schemas"]["dimensions"], "record": "unit", "chunk_decision_id": cid[k], "internal_decision_id": k,
            "writer_decision_id": r["writer_decision_id"], "span": r["span"], "in_feed": in_feed,
            "measured": {
                "tier": "MEASURED by this tool over the pinned records, except where a field says REPORTED",
                "confidence_recorded": r["confidence"], "review_status_recorded": r["review_status"],
                "candidate_hold_state_recorded": r["candidate_hold_state"], "unit_type": r["unit_type"],
                "parent_collection": r["parent_collection"], "signals": list(r.get("observed_substrate_signals") or []),
                "verses": len(vs), "words_primary": sum(len(letters(bk.primary[v])) for v in vs),
                "writer_rows_it_came_from": sorted(x for x, ks in bk.epochs[p["writer_epoch"]].items() if k in ks),
                "witness_relation": {"verses_where_the_two_witnesses_differ": [bk.ref(v) for v in vs if v in differ_v],
                                     "verses_with_secondary_variant_signs": [bk.ref(v) for v in vs if v in sign_at],
                                     "verses_absent_from_the_secondary_witness": [bk.ref(v) for v in zone]},
                "contested_between_blind_lanes": {
                    "one_lane_alone_raised_a_defect": contested, "lane_results": res,
                    "lane_results_differ": len(set(res.values())) > 1,
                    "span_confidence_or_type_questioned_by_lane": asked,
                    "one_lane_alone_questioned_span_confidence_or_type": len({bool(x) for x in asked.values()}) > 1,
                    "scrutiny_targets_followed": targets[k],
                    "note": "the blind lanes write findings (a defect or a concern), not a verdict per row; both lanes "
                            "read every row of a part, so no finding means read and not questioned"},
                "severities_raised": tally(raised), "severities_landed": tally(landed),
                "severities_landed_means": "findings of either blind lane that the first part ruling did not dismiss",
                "dispositions_of_the_findings": {x: tally(y) for x, y in sorted(disp.items())}, "orders_on_the_unit": boss[k],
                "audit_record": dict(audit[k], tier="REPORTED (transcribed by the audit record from the covering ruling)"),
                "seam_evidence": {"onset": onset, "close": close,
                                  "note": "presence at the verse of a device family the inventory counts, in either "
                                          "witness, control families left out; presence is not strength; an edition's "
                                          "paragraph mark is recorded apart and is never counted as a device"},
                "answerable_from_the_witnesses": {
                    "value": ans, "questions_stating_a_witness_limit": limit_ids,
                    "left_out_means": "no packet states a witness limit for this unit and its onset seam does not carry "
                                      "device evidence on both faces, so nothing here derives an answer; the value is "
                                      "left out rather than guessed"}},
            "derivation": derivation,
            "dependency": {"classes": classes, "neighbour_spans": nb, "units_sharing_this_frame": sib + 1,
                           "questions_naming_this_unit": [q["question_id"] for q in qs],
                           "open_questions_naming_this_unit": [q["question_id"] for q in open_qs],
                           "open_routed_items_naming_this_unit": routed_ids,
                           "widest_blast_radius_class": CLASS_ORDER[widest] if widest is not None else None,
                           "linked_units": sorted(partners[k])},
            "judged": {"tier": "JUDGED_BY_RULE", "atlas_hardness": "high" if score >= rules["high_at"] else
                       "medium" if score >= rules["medium_at"] else "low", "score": score, "points": points,
                       "rule": "the sum of the points; high at %d, medium at %d" % (rules["high_at"], rules["medium_at"]),
                       "risk_rating": None,
                       "risk_rating_left_out": "no packet rates risk for a unit, so no risk rating is derived here",
                       "not_a_measurement": "Assigned by the stated rule over measured inputs. No one re-read the "
                                            "passage to produce it."}})

    inputs = {v["path"]: v["sha256"] for v in p["inputs"].values()}
    inputs.update({f["path"]: f["sha256"] for fs in p["id_epochs"].values() for f in fs})
    con = [u["measured"]["contested_between_blind_lanes"] for u in units]

    def by_class(kind):
        return {c: sum(q["blast_radius"]["class"] == c for q in questions if kind is None or q["kind"] == kind) for c in CLASS_ORDER}
    header = {
        "schema": p["schemas"]["dimensions"], "record": "header", "book": bk.code, "inputs_sha256": dict(sorted(inputs.items())),
        "packets_read": [{"path": d["path"], "sha256": d["sha256"], "role": d["role"], "id_epoch": d["epoch"]} for d in ordered_docs],
        "counts": {
            "final_rows": len(units), "final_rows_by_confidence": tally(r["confidence"] for r in bk.rows),
            "feed_rows": len(feed), "feed_rows_by_confidence": tally(f["confidence"] for f in feed),
            "feed_concern_types": tally(f["concern_type"] for f in feed),
            "feed_suggested_reviewers": tally(f["suggested_reviewer"] for f in feed),
            "units_where_one_lane_alone_raised_a_defect": sum(c["one_lane_alone_raised_a_defect"] for c in con),
            "units_where_lane_results_differ": sum(c["lane_results_differ"] for c in con),
            "onset_seams_with_device_evidence_on_both_faces":
                sum(u["measured"]["seam_evidence"]["onset"]["evidence_on_both_faces"] is True for u in units),
            "answerable_from_the_witnesses": tally(u["measured"]["answerable_from_the_witnesses"]["value"] for u in units),
            "question_records": len(questions), "questions_open": sum(q["open"] for q in questions),
            "questions_by_kind": tally(q["kind"] for q in questions), "questions_by_blast_radius": by_class(None),
            "routed_items_by_blast_radius": by_class("routed_end_review_item"),
            "linkages": len(link_recs), "linkages_treated_differently": sum(x["treated_differently"] for x in link_recs),
            "linkage_statements": tally(x["statement"]["verdict"] for x in link_recs),
            "pair_cap": cap, "entries_over_the_pair_cap_and_not_paired": len(skipped),
            "hardness": tally(u["judged"]["atlas_hardness"] for u in units), "why_low_confidence": stats},
        "tier": "MEASURED: every count is produced by this tool"}
    return feed, [header] + units + questions + link_recs, bk.rows


def arguments(argv):
    got = {"--params": HERE / "book_params.v1.json", "--book-root": HERE.parent, "--out-root": HERE.parent}
    for k in got:
        if k in argv:
            got[k] = Path(argv[argv.index(k) + 1])
    return json.loads(got["--params"].read_bytes().decode("utf-8")), got["--book-root"], got["--out-root"]


def settle(targets, check):
    """Compare (with --check) or write. Returns the exit code."""
    ok = True
    for path, data in targets:
        if check:
            try:
                on = sha(path.read_bytes())
            except FileNotFoundError:
                on = "ABSENT"
            ok = ok and on == sha(data)
            print("%-38s on_disk %s  rebuilt %s" % (path.name, on[:12], sha(data)[:12]))
        else:
            path.write_bytes(data)
            print("%-38s %d bytes  sha256 %s" % (path.name, len(data), sha(data)))
    if check:
        print("MATCH" if ok else "DIFFERS")
    return 0 if ok else 1


def main():
    params, book_root, out_root = arguments(sys.argv)
    feed, dims, _rows = build(params, book_root)
    check = "--check" in sys.argv
    if not check:
        print(json.dumps(dims[0]["counts"], indent=1))
    sys.exit(settle([(out_root / params["outputs"]["feed"], dump(feed)),
                     (out_root / params["outputs"]["dimensions"], dump(dims))], check))


if __name__ == "__main__":
    main()
