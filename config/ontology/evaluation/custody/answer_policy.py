"""The one answer policy every custody query goes through (T990 Codex-review fix, contract 4).

Owner intent: Scripture (the 66 books) and the 381 creed (no Filioque) are the only fixed points. Every other position, council, list or
reading is a claim with its own claimant, scope and time. Nothing here gives standing to a claim; every rule only tightens.

Row statuses (one per edge row, see classify_edge):
  structural                  assertion_mode structural_deterministic; counts as supported.
  fact                        an unclaimed asserted edge on a predicate that needs no claimant (a bibliographic or custody fact); it never changes the answer.
  supported                   asserted_by_source or reviewed_semantic, claimant creedal state CONFIRMED, and the row is about what the baseline itself fixes
                              (the claimant receives or subscribes to a baseline creed node, or the object is one of the 66). With owner_confirmed_bodies empty
                              (OD-6 pending) no row can reach this status today.
  attributed                  a verified quotation (evidence_checked, checked_quotes whose sha256 matches) of the named claimant's own words
                              (attribution_basis own_writing, claimant is the subject or an author of the quoted evidence). Never endorsement:
                              the row carries endorsement False.
  pending_owner_confirmation  the claimant is a fixture pending OD-6 and the row is about what the baseline fixes.
  tradition_only              everything else with a claimant: the claimant's own claim, recorded and attributed, nothing more. A row whose claimant is a
                              baseline node outside its own text, or is not bound to the row (attribution_unbound), is tradition_only at most and is flagged.
  candidate_only              model_inferred_candidate: never counts toward supported, creedal, attributed or disputed.

Answer statuses: supported, attributed, recorded_unverified (round 3: an answer made only of unclaimed fact rows, at least one of which is not quote_verified:
recorded in the graph from recalled or unverified sources; not a supported answer), tradition_only, disputed, pending_owner_confirmation, candidate_only, no_supported_answer, no_evidence,
explicit_denial. "disputed" comes only from two rows that make incompatible assertions (opposite polarity, different standing, different value of a
single-valued predicate, rival propositions the graph itself links) under comparable scope and overlapping time; the number of claimants never decides.

The policy is deterministic: it reads only the graph handed to it and sorts everything it returns, so reversing or shuffling the edge list changes nothing.
"""
from __future__ import annotations

import hashlib
import re
import unicodedata
from collections import defaultdict

ANSWER_STATUSES = ("supported", "attributed", "tradition_only", "disputed", "pending_owner_confirmation", "candidate_only", "no_supported_answer",
                   "no_evidence", "explicit_denial", "recorded_unverified")
ROW_STATUSES = ("structural", "fact", "supported", "attributed", "pending_owner_confirmation", "tradition_only", "candidate_only")
ACTIVE = ("supported", "attributed", "pending_owner_confirmation", "tradition_only")

POSITIVE = {"receives", "subscribesTo", "advocates", "supportsThesis", "clarifies"}
NEGATIVE = {"rejects", "condemns", "challengesThesis", "revokes", "counters"}
FUNCTIONAL = {"datedTo", "producedAt", "transfersTo"}   # one value per subject: a second, different object is a rival answer
EXCLUSIVE_PREDICATES = [frozenset({"clarifies", "modifies"})]   # two rival characterisations of the same pair
ACCEPTED_FAMILY = {"accepted", "accepted_secondary"}
CLAIM_BEARING = ("claim_role", "doctrinal_standing", "council_standing")   # a qualifier that makes an edge a claim; none may appear without a claimant


def assertion_digest(s, p, o, claimant, locator) -> str:
    """Same rule as evidence_binding.assertion_digest: sha256 of the canonical JSON of [s, p, o, claimant, locator]."""
    import json
    return hashlib.sha256(json.dumps([s, p, o, claimant, locator], ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def normalize(s: str) -> str:
    """Same rule as evidence_binding.normalize (NFC, whitespace runs to one space, strip); kept here so the query layer never imports the archive reader."""
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()


def quote_digest(quote: str) -> str:
    return hashlib.sha256(normalize(quote).encode("utf-8")).hexdigest()


def stable(obj):
    """A canonical, order-free form for comparing results: dict keys sorted, lists of dicts sorted by their json."""
    import json
    if isinstance(obj, dict):
        return {k: stable(obj[k]) for k in sorted(obj)}
    if isinstance(obj, (list, tuple)):
        items = [stable(x) for x in obj]
        if items and all(isinstance(x, dict) for x in items):
            return sorted(items, key=lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False))
        return items
    if isinstance(obj, set):
        return sorted(stable(x) for x in obj)
    return obj


class Policy:
    """Everything the policy reads from the graph, built once per graph: nodes, edges by id, the baseline block, the creedal states."""

    def __init__(self, nodes, edges, baseline, classes, states, needs_claimant, ancestors, scripture_ids):
        self.nodes, self.edges = nodes, edges
        self.by_id = {e["id"]: e for e in edges}
        self.baseline = baseline
        self.states = states
        self.needs_claimant = needs_claimant
        self.creeds = set(baseline["creed"]["nodes"])
        self.baseline_nodes = self.creeds | set(scripture_ids) | {k for k, n in nodes.items() if "ScriptureUnit" in ancestors(classes, n["class"])}
        self.scripture = set(scripture_ids)
        self.self_attestation = set(baseline.get("self_attestation_predicates") or [])
        rules = baseline.get("attribution_basis_rules") or {}
        self.own_bases = set(rules.get("own_writing_bases") or ["own_writing"])
        self.reported_bases = set(rules.get("reported_bases") or [])
        self.fact_predicates = set(baseline.get("unclaimed_fact_predicates") or [])
        self.membership_rule = baseline.get("membership_needs_claimant") or {}
        scope_rules = baseline.get("scope_rules") or {}
        self.non_confessional = set(scope_rules.get("non_confessional_scopes") or [])
        self.authors = defaultdict(set)      # evidence node -> its authors and issuers
        self.tied = defaultdict(set)         # subject -> claimants that wrote, issued, advocate or hold it, and traditions it belongs to
        self.tension = defaultdict(set)      # proposition -> propositions the graph itself sets against it
        controversy, subject_thesis = defaultdict(set), defaultdict(set)
        for e in edges:
            p, s, o = e["p"], e["s"], e["o"]
            cand = e["assertion_mode"] == "model_inferred_candidate"   # D2: a candidate edge never ties a claimant to a row
            if p in ("authorOf", "issues") and not cand:
                self.authors[o].add(s)
            if cand:
                pass
            elif p in ("authorOf", "issues", "advocates"):
                self.tied[o].add(s)      # s wrote, issued or advocates o
            elif p == "heldBy":
                self.tied[s].add(o)      # the interpretation s is held by o
            # D2: membership (memberOf, belongsToTradition) never ties a claimant to a row; a body does not speak for its members' texts
            if p in ("tensionsWith", "counters"):
                self.tension[s].add(o)
                self.tension[o].add(s)
            if p == "debatedIn":
                controversy[o].add(s)
            if p == "hasSubject":
                subject_thesis[o].add(s)
        for group in list(controversy.values()) + list(subject_thesis.values()):
            for a in group:
                self.tension[a] |= group - {a}
        self.ancestors = ancestors
        self.classes = classes

    # ---------------------------------------------------------------- time and scope
    def span(self, pid):
        n = self.nodes.get(pid) if pid else None
        if not n or not isinstance(n.get("not_before"), (int, float)) or not isinstance(n.get("not_after"), (int, float)):
            return None
        return n["not_before"], n["not_after"]

    def timeless(self, e):
        """The row's valid_during dates the claimant (when the author wrote), not the proposition: claims under examination (Thesis, Argument) and
        single-valued facts about a past event (datedTo, producedAt, transfersTo, a list's books) are answered across time."""
        if e["p"] in FUNCTIONAL or e["p"] == "listsBook":
            return True
        n = self.nodes.get(e["o"], {})
        return bool({"Thesis", "Argument"} & set(self.ancestors(self.classes, n.get("class", ""))))

    def times_overlap(self, a, b):
        if self.timeless(a) or self.timeless(b):
            return True
        sa, sb = self.span(a.get("valid_during")), self.span(b.get("valid_during"))
        if sa is None or sb is None:
            return True   # an unknown interval cannot be shown apart
        return sa[0] <= sb[1] and sb[0] <= sa[1]

    def strictly_overlap(self, a, b):
        sa, sb = self.span(a.get("valid_during")), self.span(b.get("valid_during"))
        return sa is None or sb is None or (sa[0] < sb[1] and sb[0] < sa[1])

    def scope_comparable(self, a, b):
        sa, sb = a.get("tradition_scope"), b.get("tradition_scope")
        if sa is None or sb is None or sa == sb:
            return True
        return (sa in self.non_confessional) == (sb in self.non_confessional)   # a scholarly claim and a confessional one are not rivals

    # ---------------------------------------------------------------- creedal state
    def creedal_state(self, claimant):
        return self.states.get(claimant, "not_creedal") if claimant else None

    # ---------------------------------------------------------------- attribution
    def evidence_authors(self, e):
        out = set()
        for ev in e.get("evidence_ref", []):
            out.add(ev)
            out |= self.authors.get(ev, set())
        return out

    def bound(self, e):
        """The claimant is tied to the row (D1). Without an attribution_basis: the claimant is the subject or the object (a party), the evidence itself or an
        author or issuer of it, writes, issues, advocates or holds the subject. An attribution_basis never binds by itself: own_writing binds only when the
        claimant is the subject, the evidence or an author or issuer of it; a reported basis (reported_by_ally, reported_by_opponent, later_attribution,
        conciliar_record) binds only when the claimant is not a pending or confirmed creedal body."""
        c = e.get("claimant")
        if not c:
            return True
        basis = e.get("attribution_basis")
        evidence_tie = c in self.evidence_authors(e)
        if basis in self.own_bases:
            return c == e["s"] or evidence_tie
        if basis in self.reported_bases:
            return bool(c in (e["s"], e["o"]) or evidence_tie or c not in self.states)
        return bool(c in (e["s"], e["o"]) or evidence_tie or c in self.tied.get(e["s"], ()))

    def own_words(self, e):
        """The claimant is the evidence itself or an author or issuer of EVERY quoted evidence node (D5): the quoted words are the claimant's own.
        Being the subject of the edge is not enough (Athanasius quoting Arius is Arius' words, not his)."""
        c = e.get("claimant")
        quoted = {q.get("evidence") for q in e.get("checked_quotes") or [] if isinstance(q, dict)}
        if not c or not quoted:
            return False
        return all(c == ev or c in self.authors.get(ev, set()) for ev in quoted)

    def quote_verified(self, e):
        """evidence_checked, every evidence_ref item a held copy with a checked_quotes entry whose digest matches, and the quotations bound to this very
        assertion by assertion_sha256 (D5)."""
        cq = e.get("checked_quotes")
        if e.get("evidence_checked") is not True or not cq:
            return False
        evs = list(e.get("evidence_ref", []))
        if not evs or any(self.nodes.get(ev, {}).get("source_access") != "held_copy" for ev in evs):
            return False
        covered = {q.get("evidence") for q in cq}
        if not set(evs) <= covered:
            return False
        if e.get("assertion_sha256") != assertion_digest(e["s"], e["p"], e["o"], e.get("claimant"), e.get("locator")):
            return False
        return all(q.get("quote") and q.get("quote_sha256") == quote_digest(q["quote"]) for q in cq)

    def about_baseline(self, e):
        """The row concerns what the baseline itself fixes (D2): the claimant IS the subject and receives or subscribes to a baseline creed node, or to one
        of the 66. A claimant speaking about someone else's reception is not about the baseline."""
        if not e.get("claimant") or e.get("claimant") != e["s"] or e["p"] not in ("receives", "subscribesTo"):
            return False
        if e["o"] in self.creeds or e["o"] in self.scripture:
            return e.get("reception_status", "received") == "received"   # round 3: the Scripture branch honours reception_status too
        return False

    # ---------------------------------------------------------------- one row
    def classify_edge(self, e):
        """Returns (row_status, flags). Raises ValueError for a claim that has no claimant (a claim is never returned unattributed)."""
        c, mode, p = e.get("claimant"), e["assertion_mode"], e["p"]
        if self.needs_claimant(p) and not c:
            raise ValueError(f"edge {e['id']} ({p}) has no claimant; a claim is never returned unattributed")
        if not c and mode not in ("structural_deterministic", "model_inferred_candidate"):
            mr = self.membership_rule
            body_ends = set(self.ancestors(self.classes, self.nodes.get(e["s"], {}).get("class", ""))) | set(self.ancestors(self.classes, self.nodes.get(e["o"], {}).get("class", "")))
            if p not in self.fact_predicates:
                raise ValueError(f"edge {e['id']} ({p}) has no claimant and is not one of the pack's unclaimed fact predicates; it is a claim and is never returned unattributed")
            if mr and p == mr.get("predicate") and body_ends & set(mr.get("endpoint_classes") or []):
                raise ValueError(f"edge {e['id']} ({p}) names a body and has no claimant; it is a claim and is never returned unattributed")
        if not c and any(e.get(k) for k in CLAIM_BEARING):
            raise ValueError(f"edge {e['id']} ({p}) carries {[k for k in CLAIM_BEARING if e.get(k)]} without a claimant; a claim is never returned unattributed")
        flags = []
        if c in self.baseline_nodes and mode != "structural_deterministic":
            own = e["s"] == c and p in self.self_attestation and list(e.get("evidence_ref", [])) == [c]
            if not own:
                flags.append("baseline_claimant_outside_its_own_text")
        if e.get("claim_role") == "normative_position" and mode == "model_inferred_candidate":
            flags.append("candidate_normative_position")
        if mode == "structural_deterministic":
            return "structural", flags
        if mode == "model_inferred_candidate":
            return "candidate_only", flags
        if not c:
            return "fact", flags
        if "baseline_claimant_outside_its_own_text" in flags:
            return "tradition_only", flags
        if not self.bound(e):
            flags.append("attribution_unbound")
            return "tradition_only", flags
        if e.get("attribution_basis") in self.own_bases and self.own_words(e) and self.quote_verified(e):
            return "attributed", flags
        state = self.creedal_state(c)
        if state == "confirmed" and self.about_baseline(e):
            return "supported", flags
        if state == "pending_owner_confirmation" and self.about_baseline(e):
            return "pending_owner_confirmation", flags
        return "tradition_only", flags

    def annotate(self, e, row):
        """Adds the policy fields to a row built from edge e."""
        st, flags = self.classify_edge(e)
        c = e.get("claimant")
        state = self.creedal_state(c)
        if flags:   # an unbound claimant or a baseline node outside its own text is never credited with a creedal state on this row
            state = "not_creedal" if c else None
        row["row_status"] = st
        if c:
            row["claimant_creedal_state"] = state
            row["claimant_is_creedal"] = state == "confirmed"
        if flags:
            row["flags"] = flags
        if "attribution_unbound" in flags:
            row["attribution_unbound"] = True
        if st == "attributed":
            row["endorsement"] = False
        return row

    # ---------------------------------------------------------------- incompatibility
    @staticmethod
    def polarity(e):
        p = e["p"]
        if p in NEGATIVE:
            return -1
        if p == "receives":
            return {"received": 1, "partially_received": 0, "not_addressed": 0}.get(e.get("reception_status"), 1 if e.get("reception_status") is None else 0)
        return 1 if p in POSITIVE else 0

    def incompatible(self, a, b):
        """Do edges a and b make incompatible assertions? Order-free in (a, b); False when time does not overlap or the scopes are not comparable."""
        if a["id"] == b["id"] or not self.times_overlap(a, b) or not self.scope_comparable(a, b):
            return False
        pa, pb = self.polarity(a), self.polarity(b)
        if a["o"] == b["o"]:
            if pa * pb == -1:
                return True
            sa, sb = a.get("doctrinal_standing"), b.get("doctrinal_standing")
            if sa and sb and sa != sb:
                return True
            ca, cb = a.get("council_standing"), b.get("council_standing")
            if ca and cb and ca != cb:
                return True
            la, lb = a.get("canon_status_in_list"), b.get("canon_status_in_list")
            if la and lb and la != lb and "not_mentioned" not in (la, lb):
                return (la in ACCEPTED_FAMILY) != (lb in ACCEPTED_FAMILY) or "disputed" in (la, lb) or a["s"] == b["s"]
            if a["s"] == b["s"] and {a["p"], b["p"]} in EXCLUSIVE_PREDICATES:
                return True
        if a["s"] == b["s"] and a["o"] == b["o"] and frozenset({a["p"], b["p"]}) in EXCLUSIVE_PREDICATES:
            return True
        if a["s"] == b["s"] and a["p"] == b["p"] and a["p"] in FUNCTIONAL and a["o"] != b["o"]:
            return True
        if a["p"] == b["p"] == "issues" and a["o"] == b["o"] and a["s"] != b["s"] and a.get("claimant") and b.get("claimant") and a["claimant"] != b["claimant"]:
            return True   # two claimants name different issuers of the same decree
        if a["p"] == b["p"] == "sidesWith" and a["s"] == b["s"] and a["o"] != b["o"] and self.strictly_overlap(a, b):
            return True   # one person on two rival sides in the same years (a shared end year is not an overlap)
        if pa == 1 and pb == 1 and a["o"] != b["o"] and b["o"] in self.tension.get(a["o"], ()):
            return True   # advocates of two propositions the graph itself sets against each other
        if pa * pb == -1 and a["o"] != b["o"] and self.countered(a, b):
            return True
        return False

    def countered(self, a, b):
        """A counters edge against the very proposition another edge advances (a counters X, b advances X)."""
        neg, pos = (a, b) if self.polarity(a) < 0 else (b, a)
        return neg["p"] == "counters" and neg["o"] in (pos["s"], pos["o"])


def aggregate(policy: Policy, rows, conflict=None):
    """The answer status over rows (dicts built from edges and already annotated), plus the conflicts found.
    rows without an "edge" key are derived values; they take no part (the query passes the edges they rest on through basis rows).
    conflict, when given, replaces Policy.incompatible for this answer: conflict(edge_a, edge_b) -> bool."""
    edge_rows = sorted((r for r in rows if r.get("edge") in policy.by_id), key=lambda r: r["edge"])
    counts = defaultdict(int)
    for r in edge_rows:
        counts[r["row_status"]] += 1
    active = [r for r in edge_rows if r["row_status"] in ACTIVE]
    test = conflict or policy.incompatible
    conflicts = []
    contenders = [r for r in edge_rows if r["row_status"] in ACTIVE + ("fact",)]   # an unclaimed asserted edge can still contradict another
    for i, ra in enumerate(contenders):
        for rb in contenders[i + 1:]:
            ea, eb = policy.by_id[ra["edge"]], policy.by_id[rb["edge"]]
            if test(ea, eb) or test(eb, ea):
                conflicts.append([ra["edge"], rb["edge"]])
    info = {"counts": dict(sorted(counts.items())), "conflicts": conflicts,
            "claimants": sorted({r["claimant"] for r in edge_rows if r.get("claimant")}),
            "recalled_unverified_rows": sum(1 for r in edge_rows if _unverified(policy, policy.by_id[r["edge"]]))}
    if not rows:
        return "no_supported_answer", info
    if conflicts:
        return "disputed", info
    if not active:
        if counts.get("candidate_only"):
            return "candidate_only", info
        facts = [policy.by_id[r["edge"]] for r in edge_rows if r["row_status"] == "fact"]
        unverified = [e for e in facts if not policy.quote_verified(e)]
        info["recorded_unverified_fact_rows"] = len(unverified)
        if unverified:
            return "recorded_unverified", info   # round 3 (M1): unclaimed facts are supported only when every one passes quote_verified
        return "supported", info   # only structural rows and quote-verified unclaimed fact rows
    states = {r["row_status"] for r in active}
    if "tradition_only" in states:
        return "tradition_only", info
    if "pending_owner_confirmation" in states:
        return "pending_owner_confirmation", info
    if "attributed" in states:
        return "attributed", info
    return "supported", info


def _unverified(policy, e):
    ev = e.get("evidence_ref") or []
    return bool(ev) and not e.get("evidence_checked") and all(policy.nodes.get(x, {}).get("source_access") in ("recalled_unverified", "cited_secondhand") for x in ev)
