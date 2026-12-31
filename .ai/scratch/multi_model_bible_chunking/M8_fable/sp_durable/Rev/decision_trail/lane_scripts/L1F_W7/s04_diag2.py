# L1F W7 diagnostics 2: extract queries, binding scans, mark and sign lists, anchor uniqueness.
import collections, importlib.util, json, os, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W7\work"


def load_rev_lib():
    p = os.path.join(SP, r"Rev\tools\rev_lib.py")
    spec = importlib.util.spec_from_file_location("rev_lib", p)
    m = importlib.util.module_from_spec(spec)
    sys.modules["rev_lib"] = m
    spec.loader.exec_module(m)
    return m


def main():
    rl = load_rev_lib()
    P = print
    rows = [json.loads(l) for l in open(os.path.join(WORK, "W7_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
    pm = rl.load_pmarks()
    sp = json.load(open(os.path.join(SP, r"Rev\strategy_plan_Rev.json"), encoding="utf-8"))

    # ---- extract
    words = collections.defaultdict(list)
    lemmas = {}
    with open(os.path.join(SP, r"Rev\review\extracts\W7_word_study.v1.jsonl"), encoding="utf-8") as f:
        for line in f:
            o = json.loads(line)
            if "token" in o and o.get("witness") == "rp":
                words[o["ref"]].append(o)
            elif "kind" in o and "key" in o:
                lemmas[o["key"]] = o
    def pos(o):
        v = (o.get("parse_decoded") or {}).get("value") or {}
        return v.get("part_of_speech") if isinstance(v, dict) else None
    def brief(o):
        pd = o.get("parse_decoded") or {}
        lm = o.get("lemma") or {}
        return "%s tok=%s lemma=%s [%s %s] parse=%s [%s %s] keys=%s" % (o["id"], o["token"], lm.get("value"), lm.get("tier"), lm.get("src"), pd.get("summary"), pd.get("tier"), pd.get("src"), o.get("lexeme_keys"))
    P("## 1. shared verb lexemes")
    for a, b in (("Rev.15.1", "Rev.15.8"), ("Rev.16.14", "Rev.16.16"), ("Rev.14.11", "Rev.14.13")):
        ka = {k for o in words[a] if pos(o) and "erb" in pos(o) for k in o.get("lexeme_keys") or []}
        for o in words[a] + words[b]:
            if pos(o) and "erb" in pos(o) and set(o.get("lexeme_keys") or []) & ka and (o["ref"] == a and any(set(x.get("lexeme_keys") or []) & set(o.get("lexeme_keys") or []) for x in words[b] if pos(x) and "erb" in pos(x)) or o["ref"] == b):
                P("  ", a, "~", b, "|", brief(o))
    P("## 2. rp 15:7 last eight tokens")
    for o in words["Rev.15.7"][-8:]:
        P("  ", brief(o))
    P("## 3. rp 15:2 nouns and where their lexemes stand in 13:1-14:20 (book_occurrences of the lemma rows)")
    for o in words["Rev.15.2"]:
        if pos(o) and "oun" in pos(o) and "ronoun" not in pos(o):
            for k in o.get("lexeme_keys") or []:
                lr = lemmas.get(k)
                if lr:
                    bo = lr.get("book_occurrences") or {}
                    refs = (bo.get("rp") or {}).get("refs") or []
                    back = sorted({r for r in refs if re.match(r"Rev\.(13\.\d+|14\.\d+)$", r)}, key=lambda r: tuple(int(x) for x in r.split(".")[1:]))
                    P("  ", o["id"], o["token"], k, "occ tier", bo.get("tier"), "| in 13-14:", " ".join(r[4:] for r in back))
    # ---- scans
    P("## 4. scans")
    PROSE = ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess")
    for r in rows:
        blob = " || ".join([r[f] for f in PROSE] + r["boundary_evidence_refs"] + r["observed_substrate_signals"])
        for name, lx in (("zone", r"12[.:]18|13[.:]1\b"), ("edition", r"\b(NA28|NA27|Nestle|Aland|NU|UBS|Textus|TR|papyr\w*|Sinaiticus|Alexandrinus)\b"),
                         ("T3B0", r"(?i)majuscule|minuscule"), ("decimal", r"(?<!Rev\.)(?<![\d.])\b\d+\.\d+\b(?!\.\d)"),
                         ("interior", r":interior"), ("roles", r"\[(?!WARRANT-onset:(near|far)\]|WARRANT-close:(near|far)\]|DISCLOSURE-(note|device)\])[^\]]*\]")):
            for m in re.finditer(lx, blob):
                a, b = max(0, m.start() - 40), min(len(blob), m.end() + 40)
                P("  ", name, r["decision_id"], "|", blob[a:b])
        for f in PROSE:
            for s in re.split(r"(?<=\))\s+", r[f]):
                if re.search(r"\b(lacks?|without|absent|no)\b[^.]*\b(sign|pilcrow|paragraph)", s) and not re.search(r"no pilcrow|no RP pilcrow|no WEB paragraph|no SBL sign|no critical sign|is absent", s):
                    P("   DENIALFORM", r["decision_id"], f, "|", s[-150:])
                if re.search(r"\b(lacks?|no )\b", s) and re.search(r"\band\b", s) and not re.search(r"pilcrow|sign", s):
                    P("   DENIAL+", r["decision_id"], f, "|", s[-170:])
    # ---- marks and signs
    P("## 5. pilcrow and sign lists against pmarks_Rev.json")
    def key(ref):
        return tuple(int(x) for x in ref.split(".")[1:])
    starts = {key(x) for x in pm["rp_paragraph_starts"]}
    signs = {key(x) for x in pm["sbl_variant_sites"].keys()}
    order = sorted(k for k in rl.load_witnesses()["rp"].keys())
    bad = 0
    for r in rows:
        m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)", r["span"])
        c1, v1, c2, v2 = map(int, m.groups())
        span = [k for k in order if (c1, v1) <= k <= (c2, v2)]
        nxt = order[order.index(span[-1]) + 1]
        text = r["boundary_rationale"]
        said_p, said_nop, said_s, said_nos = set(), set(), set(), set()
        for s in re.split(r"(?<=\))\s+", text):
            nums = {(int(a), int(b)) for a, b in re.findall(r"\b(\d+):(\d+)\b", s)}
            if "pilcrow" in s:
                (said_nop if re.search(r"\bno (RP )?pilcrow", s) else said_p).update(nums)
            elif re.search(r"\bsign\b", s) and "SBL" in s and "series" not in s:
                (said_nos if re.search(r"no (critical|SBL|SBLGNT) sign|lacks a sign", s) else said_s).update(nums)
        exp_p = {k for k in span + [nxt] if k in starts}
        exp_s = {k for k in span if k in signs}
        ok = said_p == exp_p and said_s == exp_s and not (said_nop & starts) and not (said_nos & signs)
        bad += 0 if ok else 1
        P("  ", r["decision_id"], "OK" if ok else "DIFF", "| pilcrows said", sorted(said_p), "expected", sorted(exp_p), "| denied", sorted(said_nop), "| signs said", sorted(said_s), "expected", sorted(exp_s), "| sign denied", sorted(said_nos))
    P("  rows differing:", bad)
    # ---- C1
    P("## 6. C1: first verses against cal_no_onset verses_web; closing families at first verse")
    cno = {tuple(int(x) for x in re.split(r"[:.]", str(v).replace("Rev.", ""))) for v in sp["cal_no_onset"]["verses_web"]}
    inv = json.load(open(os.path.join(SP, r"Rev\rev_device_inventory.json"), encoding="utf-8"))["citation_sweep_constants"]
    closing = {}
    for fam in ("HEARING", "WOE_DEPARTED", "AMEN", "DOXOLOGY", "GRACE_BENEDICTION", "TRUE_WORDS"):
        for p in inv[fam + "_PAIRS"]:
            closing.setdefault(tuple(p), []).append(fam)
    for r in rows:
        m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)", r["span"])
        c1, v1, c2, v2 = map(int, m.groups())
        P("  ", r["decision_id"], "%d:%d" % (c1, v1), "in onset list" if (c1, v1) in cno else "NOT in onset list", "| closing family at first verse:", closing.get((c1, v1)), "| unit_type", r["unit_type"], "| conf", r["confidence"])
    # ---- anchors
    P("## 7. anchor counts (each must be 1)")
    A = [("W7-002", "boundary_rationale", "Where the third angel's speech ends, at 14:11 or at 14:12, stays open, and the row holds both verses either way (INFERRED)."),
         ("W7-002", "strongest_rejected_alternative", "It falls because the repose wording ties 14:13 back to 14:11, and the parent in strategy_plan_Rev.json ends at 14:13 (EXTRACTED)."),
         ("W7-003", "strongest_rejected_alternative", "14:17 brings a new agent with a new command and a vintage in place of grain"),
         ("W7-004", "strongest_rejected_alternative", "it falls because 14:17 brings a new agent and a new command (INFERRED)"),
         ("W7-005", "strongest_rejected_alternative", " and there is no RP pilcrow at 15:1, per Rev_rp.txt (EXTRACTED)."),
         ("W7-005", "boundary_rationale", "which frames the parent from this heading, as Rev_rp.txt reads (EXTRACTED)"),
         ("W7-007", "boundary_rationale", "with the sanctuary closed"),
         ("W7-008", "boundary_rationale", "follows the closed sanctuary of 15:8"),
         ("W7-009", "boundary_rationale", "In Rev_sbl.txt the SBLGNT text lacks a sign at 16:2 (EXTRACTED)."),
         ("W7-013", "boundary_rationale", "no SBLGNT sign"),
         ("W7-011", "device_notes", "the WEB has 'they became'."),
         ("W7-015", "strongest_rejected_alternative", "It falls because 16:18 lacks any new speech or vision formula and THEOPHANY_CATALOGUE is evidence for a close, per rev_device_inventory.json (EXTRACTED)."),
         ("W7-001", "boundary_rationale", "A chapter opening accounts for that gap, so the gap decides nothing (INFERRED)."),
         ("W7-015", "boundary_rationale", "A chapter opening accounts for that gap, so the gap decides nothing (INFERRED)."),
         ("W7-004", "boundary_rationale", "That gap coincides with a chapter opening and informs the seam weakly (INFERRED)."),
         ("W7-005", "boundary_rationale", "That gap coincides with a chapter opening and informs the seam weakly (INFERRED)."),
         ("W7-007", "boundary_rationale", "That gap coincides with a chapter opening and informs the seam weakly (INFERRED)."),
         ("W7-008", "boundary_rationale", "That gap coincides with a chapter opening and informs the seam weakly (INFERRED)."),
         ("W7-007", "boundary_evidence_refs", " inside a genitive phrase")]
    byid = {r["decision_id"]: r for r in rows}
    for rid, f, a in A:
        v = byid[rid][f]
        n = v.count(a) if isinstance(v, str) else sum(e.count(a) for e in v)
        P("  ", rid, f, n, "|", a[:60])


main()
