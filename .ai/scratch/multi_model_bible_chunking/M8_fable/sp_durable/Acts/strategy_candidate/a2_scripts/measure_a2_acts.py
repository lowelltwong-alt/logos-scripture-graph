"""measure_a2_acts.py - lane A2 (acts_strategy_a2_a1#e2, claude-opus-5-5, grader_fallback OW-25).
Re-makes, from the pinned witness files and pmarks_Acts.json only, every measurement the a2 strategy names this
script for (C1 D01 verse-division pairs; C1 D08 claims; C2 H part loads). Imported by make_a2_acts.py; run as main it
writes OUT/a2_measure.json (create-or-replace of its own file only). Reads nothing outside the pinned inputs.
"""
import json, re, sys
from difflib import SequenceMatcher
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_A2_e2")
sys.path.insert(0, str(SP / "Acts" / "tools"))
import acts_lib as A  # noqa: E402  (loads greek_lib by exact path; selftest never run)

W = A.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
r = lambda cv: "%d:%d" % cv  # noqa: E731
sk = lambda t: A.skeleton(t).split()  # noqa: E731
RPS = {cv: sk(t) for cv, t in RP.items()}
SBS = {cv: sk(t) for cv, t in SBL.items()}


def k(s):
    c, v = s.split(":")
    return int(c), int(v)


def slice_phrase(text, words):
    """Exact substring of text whose whitespace words skeletonise to `words` (a list); None if absent."""
    toks = [(m.start(), m.end(), A.skeleton(m.group(0)).strip()) for m in re.finditer(r"\S+", text)]
    toks = [t for t in toks if t[2]]
    n = len(words)
    for i in range(len(toks) - n + 1):
        if [t[2] for t in toks[i:i + n]] == words:
            return text[toks[i][0]:toks[i + n - 1][1]]
    return None


def head(text, n):
    m = re.match(r"\s*(\S+(?:\s+\S+){%d})" % (n - 1), text)
    return text[m.start(1):m.end(1)]


def shifts():
    """C1 D01. Adjacent pairs: consecutive in RP's verse order, both verses printed by RP and SBLGNT. A pair is a
    verse-division shift when, after aligning the skeleton words of the pair's two verses in RP against SBLGNT
    (difflib, no autojunk), at least two aligned identical words stand on opposite sides of the verse boundary."""
    order = sorted(A.RP_VERSES)
    res, ones = [], []
    for a, b in zip(order, order[1:]):
        if a not in SBS or b not in SBS:
            continue
        ra, rb, sa, sb = RPS[a], RPS[b], SBS[a], SBS[b]
        R, S = ra + rb, sa + sb
        cross = []
        for i, j, n in SequenceMatcher(None, R, S, autojunk=False).get_matching_blocks():
            for t in range(n):
                if (i + t < len(ra)) != (j + t < len(sa)):
                    cross.append((i + t, j + t, R[i + t]))
        if len(cross) >= 2:
            rp_end = cross[0][0] < len(ra)
            ri = [c[0] for c in cross]
            si = [c[1] for c in cross]
            n = len(cross)
            strict = (ri == list(range(len(ra) - n, len(ra))) and si == list(range(len(sa), len(sa) + n))) if rp_end \
                else (si == list(range(len(sa) - n, len(sa))) and ri == list(range(len(ra), len(ra) + n)))
            res.append({"pair": "%s/%s" % (r(a), r(b)), "words": n, "moved": " ".join(c[2] for c in cross),
                        "direction": "RP_end=SBL_next_head" if rp_end else "SBL_end=RP_next_head", "strict": strict})
        elif len(cross) == 1:
            ones.append("%s/%s" % (r(a), r(b)))
    return res, ones


def sweep(pred, face=RPS):
    return [r(cv) for cv in sorted(face) if pred(face[cv])]


def has(ws, phrase):
    p = phrase.split()
    return any(ws[i:i + len(p)] == p for i in range(len(ws) - len(p) + 1))


def stem(s):
    return lambda ws: any(w.startswith(s) for w in ws)


def run():
    m = {}
    m["shifts"], m["one_word_crossings"] = shifts()
    m["growth_rp"] = sweep(lambda ws: "λογοσ" in ws and any(w.startswith("ηυξαν") for w in ws))
    m["growth_sbl"] = sweep(lambda ws: "λογοσ" in ws and any(w.startswith("ηυξαν") for w in ws), SBS)
    ch = lambda ws: has(ws, "αι μεν ουν εκκλησιαι") or has(ws, "η μεν ουν εκκλησια")  # noqa: E731
    m["churches_rp"], m["churches_sbl"] = sweep(ch), sweep(ch, SBS)
    for name in ("προσετ", "επληθυν", "αριθμ", "διακονι", "διασωθ"):
        m["stem_" + name] = sweep(stem(name))
    m["union_notice_sweeps"] = sorted(set(m["growth_rp"]) | set(m["churches_rp"]) | set(m["stem_προσετ"])
                                      | set(m["stem_επληθυν"]) | set(m["stem_αριθμ"]), key=k)
    m["diasparentes"] = sweep(lambda ws: has(ws, "μεν ουν διασπαρεντεσ"))
    m["podas_apostolon"] = sweep(lambda ws: has(ws, "ποδασ των αποστολων"))
    m["eschatou_tes_ges"] = sweep(lambda ws: has(ws, "εσχατου τησ γησ"))
    m["judea_and_samaria_rp"] = sweep(lambda ws: any(w.startswith("ιουδαια") for w in ws)
                                      and any(w.startswith("σαμαρεια") for w in ws))
    m["judea_and_samaria_web_phrase"] = [r(cv) for cv in sorted(WEB) if "Judea and Samaria" in WEB[cv]]
    m["last_word_28_31"] = RPS[(28, 31)][-1]
    m["growth_in_28_31"] = "28:31" in m["growth_rp"]
    D = lambda cv: RPS[cv] != SBS[cv]  # noqa: E731
    m["differs"] = {r(cv): D(cv) for cv in [(4, 25), (7, 14), (7, 16), (7, 43), (9, 7), (12, 25), (13, 48), (15, 17),
                                             (15, 18), (16, 6), (16, 7), (17, 26), (20, 7), (20, 28), (22, 9),
                                             (23, 30), (26, 28), (27, 14), (28, 16)]}
    c = {}
    c["4:25_sbl_longer"] = len(SBS[(4, 25)]) > len(RPS[(4, 25)])
    c["22:9_rp_plus_clause"] = has(RPS[(22, 9)], "και εμφοβοι εγενοντο") and "εμφοβοι" not in SBS[(22, 9)]
    c["15:18_rp_longer_full_clause"] = len(RPS[(15, 18)]) > len(SBS[(15, 18)]) and "εργα" in RPS[(15, 18)] \
        and "εργα" not in SBS[(15, 18)]
    c["16:6_participle_vs_finite"] = "διελθοντεσ" in RPS[(16, 6)] and "διηλθον" in SBS[(16, 6)]
    c["16:7_iesou_sbl_only"] = "ιησου" in SBS[(16, 7)] and "ιησου" not in RPS[(16, 7)]
    c["17:26_haimatos_rp_only"] = "αιματοσ" in RPS[(17, 26)] and "αιματοσ" not in SBS[(17, 26)]
    c["20:7_disciples_vs_pronoun"] = "μαθητων" in RPS[(20, 7)] and "μαθητων" not in SBS[(20, 7)] \
        and "ημων" in SBS[(20, 7)]
    c["20:28_lord_and_god_rp_only"] = has(RPS[(20, 28)], "κυριου και θεου") and "κυριου" not in SBS[(20, 28)]
    c["23:30_farewell_rp_only"] = RPS[(23, 30)][-1] == "ερρωσο" and "ερρωσο" not in SBS[(23, 30)]
    c["26:28_infinitive"] = "γενεσθαι" in RPS[(26, 28)] and "ποιησαι" in SBS[(26, 28)]
    c["27:14_wind_name"] = "ευροκλυδων" in RPS[(27, 14)] and "ευρακυλων" in SBS[(27, 14)]
    c["28:16_rp_longer"] = len(RPS[(28, 16)]) > len(SBS[(28, 16)])
    c["12:25_both_eis_ierousalem"] = has(RPS[(12, 25)], "εισ ιερουσαλημ") and has(SBS[(12, 25)], "εισ ιερουσαλημ")
    w41 = RPS[(19, 41)]
    c["19:41_words_end_sbl_19:40"] = SBS[(19, 40)][-len(w41):] == w41 and (19, 41) not in SBS
    c["28:29_rp_web_not_sbl"] = (28, 29) in RP and (28, 29) in WEB and (28, 29) not in SBL
    c["8:37_15:34_none_prints"] = all(cv not in RP and cv not in SBL and cv not in A.WEB_VERSES
                                      for cv in [(8, 37), (15, 34)])
    c["24:7_rp_only"] = (24, 7) in RP and (24, 7) not in SBL and (24, 7) not in A.WEB_VERSES
    m["checks"] = c
    we = [w for w in RP[(27, 1)].split() if A.skeleton(w).strip() in ("ημασ", "ημεισ", "ημιν", "ημων")]
    m["rp_27_1_first_plural"] = we
    pm = A.load_pmarks()
    rs, ws = set(pm["rp_paragraph_starts"]), set(pm["web_paragraph_starts"])
    empty = set(pm["web_empty_verse_markers"])
    sig, dif = set(pm["sbl_variant_sites"]), set(pm["rp_sbl_differences"])
    fn = set(pm["web_footnote_verses"])
    m["tallies"] = {"rp_starts": len(rs), "rp_mid": sorted(pm["rp_paragraph_midverse"]), "web_starts": len(ws),
                    "web_starts_printed": len(ws - empty), "web_mid": len(pm["web_paragraph_midverse"]),
                    "overlap": len(rs & ws), "rp_only": len(rs - ws), "web_only_printed": len(ws - rs - empty),
                    "sign_verses": len(sig), "diff_verses": len(dif), "sign_no_diff": len(sig - dif),
                    "diff_no_sign": len(dif - sig), "fn_verses": len(fn), "fn_on_empty": sorted(fn & empty)}
    m["midverse_pilcrow_9_19_10_23"] = [x in pm["rp_paragraph_midverse"] for x in ("Acts.9.19", "Acts.10.23")]
    return m


def part_load(plan, targets, regions, zones):
    """C2 H. Load of each part = internal parent seams (plan) + prepared-target pieces whose first verse it holds +
    section 7 lane-region refs whose first verse it holds + distinct zone refs it holds. Inputs are this record's own
    lists, passed in by make_a2_acts.py; refs are WEB-face C:V strings."""
    order = sorted(A.WEB_VERSES)
    idx = {cv: i for i, cv in enumerate(order)}
    out = {}
    for p in plan["parts"]:
        lo, hi = idx[k(p["start"])], idx[k(p["end"])]
        # a zone ref WEB does not print (8:37, 15:34, 24:7) sits after the WEB verse before it
        pos = lambda s: idx.get(k(s), idx.get((k(s)[0], k(s)[1] - 1), -1))  # noqa: E731
        inside = lambda s: lo <= pos(s) <= hi  # noqa: E731
        row = {"internal_parent_seams": len(p["internal_parent_seams"]),
               "prepared_target_pieces": sum(1 for t in targets if inside(t)),
               "s7_lane_regions": sum(1 for t in regions if inside(t)),
               "zone_refs": sum(1 for t in zones if inside(t)), "verses": p["verses"]}
        row["sum"] = sum(v for kk, v in row.items() if kk != "verses")
        out[p["id"]] = row
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    res = run()
    (OUT / "a2_measure.json").write_bytes((json.dumps(res, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(json.dumps(res, ensure_ascii=False)[:6000])
