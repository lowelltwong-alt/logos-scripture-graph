"""Lane C1 unit 3: numbering, zones, tokens, duals, D2 verse-division shifts. Writes unit_numbering.json."""
import json, re, sys, difflib
sys.dont_write_bytecode = True
from c1_common import *
assert not verify_all()
al = load_actslib()
R = {"unit": "numbering", "script": "c1_s04_numbering.py", "problems": []}
def prob(s): R["problems"].append(s)
def ks(t): return "%d:%d" % t
W = al.load_witnesses(); RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
om = rj("offmap")
R["offmap_identity_throughout"] = om["identity_throughout"]
R["offmap_ref_offset_zero_throughout"] = om["ref_offset_zero_throughout"]
zones = [(z["ref"], z["kind"], z["offset"]) for z in om["zones"]]
R["offmap_zones"] = zones
R["offmap_zone_kind_counts"] = {}
for r, kd, o in zones: R["offmap_zone_kind_counts"][kd] = R["offmap_zone_kind_counts"].get(kd, 0) + 1
R["offmap_any_nonzero_offset"] = [z for z in zones if z[2] not in (0, None, "0")]
pc = om["per_chapter"]
R["offmap_per_chapter_example"] = pc["24"]
# witness set arithmetic
Wset, Rset, Sset = set(al.WEB_VERSES), set(al.RP_VERSES), set(al.SBL_VERSES)
R["counts"] = {"web": len(Wset), "rp": len(Rset), "sbl": len(Sset), "web_and_rp": len(Wset & Rset), "rp_minus_web": sorted(ks(x) for x in Rset - Wset),
               "web_minus_sbl": sorted(ks(x) for x in Wset - Sset), "sbl_minus_web": sorted(ks(x) for x in Sset - Wset),
               "chapters": len({c for c, v in Wset})}
R["rp_file_lines"] = len(rt("rp").rstrip("\n").split("\n")); R["sbl_file_lines"] = len(rt("sbl").rstrip("\n").split("\n"))
wg = rj("wgcheck")
R["wgcheck_divergent"] = wg["divergent_chapters"]; R["wgcheck_not_in_all_three"] = wg["verses_not_in_all_three"]
# plan zone dispositions vs offmap; md section 3 bullets vs plan text
plan = rj("plan")
zrefs = [z["ref"] for z in plan["zone_dispositions"]]
R["plan_zone_refs"] = zrefs
R["offmap_zone_refs_not_disposed"] = sorted({r for r, kd, o in zones} - set(zrefs))
R["plan_zone_refs_not_in_offmap"] = sorted(set(zrefs) - {r for r, kd, o in zones})
md = rt("md"); mdl = md.split("\n")
mdz = {}
for l in mdl[129:136]:
    m = re.match(r"- (Acts\.\d+\.\d+) \(([^)]*)\): (.*)$", l)
    if m: mdz[m.group(1)] = ([x.strip() for x in m.group(2).split(",")], m.group(3))
kinds_by_ref = {}
for r, kd, o in zones: kinds_by_ref.setdefault(r, []).append(kd)
R["md_zone_kinds_vs_offmap"] = {r: [sorted(mdz[r][0]) == sorted(kinds_by_ref.get(r, [])), mdz[r][0], kinds_by_ref.get(r)] for r in mdz}
R["md_zone_text_equals_plan"] = {z["ref"]: (mdz.get(z["ref"], (None, None))[1] == z["disposition"]) for z in plan["zone_dispositions"]}
# tokens in md and plan
ptxt = rt("plan")
TOK = re.compile(r"(?<![\w.])(web|rp|sbl|mt|oshb|lxx|MT|OSHB):Acts\.(\d+)\.(\d+)\b")
toks = []
for src, txt in (("md", md), ("plan", ptxt)):
    for m in TOK.finditer(txt):
        sp, c, v = m.group(1).lower(), int(m.group(2)), int(m.group(3))
        S = {"web": Wset, "rp": Rset, "sbl": Sset}.get(sp)
        ok = (S is not None) and ((c, v) in S) and (c, v) not in al.NONE_PRINTS
        toks.append([src, m.group(0), ok])
R["tagged_tokens"] = toks
R["tagged_token_violations"] = [t for t in toks if not t[2]]
untag = []
for src, txt in (("md", md), ("plan", ptxt)):
    for m in re.finditer(r"(?<![\w.:])Acts\.(\d+)\.(\d+)\b", txt):
        untag.append([src, m.group(0)])
R["untagged_Acts_refs"] = sorted({tuple(x) for x in untag})
R["face_words"] = {w: [len(re.findall(w, md)), len(re.findall(w, ptxt))] for w in [r"\bmt:", r"\boshb:", r"\bMT\b", r"\bOSHB\b", r"(?i)\bdual\b", r"\d+:\d+\s*=\s*\d+:\d+", r"Acts\.\d+\.\d+\s*=", r"\d+:\d+\s*\((?:SBLGNT|sbl) \d+:\d+\)"]}
R["dual_lines_md"] = [[i + 1, l[:160]] for i, l in enumerate(mdl) if re.search(r"(?i)\bdual\b", l)]
# D2: verse-division shifts, every adjacent pair present in both witnesses in RP order
order = sorted(Rset)
def words(t): return al.skeleton(t).split()
shifts = []
for i in range(len(order) - 1):
    a, b = order[i], order[i + 1]
    if not (a in Sset and b in Sset):
        continue
    A, B, C, D = words(RP[a]), words(RP[b]), words(SBL[a]), words(SBL[b])
    X, Y = A + B, C + D
    sm = difflib.SequenceMatcher(None, X, Y, autojunk=False)
    split_r, split_s = len(A), len(C)
    mapped = None
    for (i0, j0, n) in sm.get_matching_blocks():
        if i0 <= split_r <= i0 + n and n:
            mapped = j0 + (split_r - i0); break
    if mapped is None or mapped == split_s:
        continue
    d = mapped - split_s
    moved = Y[min(mapped, split_s):max(mapped, split_s)]
    # moved words must be contiguous matched words (a true re-division, not a variant)
    shifts.append({"pair": "%s/%s" % (ks(a), ks(b)), "rp_boundary_maps_to_sbl_index": mapped, "sbl_boundary": split_s,
                   "words_moved": len(moved), "moved": " ".join(moved),
                   "direction": "RP ends verse with words SBLGNT puts at head of next" if d < 0 else "SBLGNT ends verse with words RP puts at head of next"})
R["shift_pairs_all"] = shifts
R["shift_pairs_ge2"] = [s["pair"] for s in shifts if s["words_moved"] >= 2]
R["shift_pairs_eq1"] = [s["pair"] for s in shifts if s["words_moved"] == 1]
named = ["2:10/2:11", "2:47/3:1", "3:19/3:20", "5:39/5:40", "13:32/13:33", "13:38/13:39", "24:18/24:19", "25:7/25:8"]
R["md_named_shift_pairs_found"] = {p: (p in R["shift_pairs_ge2"]) for p in named}
R["measured_ge2_not_named"] = [p for p in R["shift_pairs_ge2"] if p not in named]
# does any pinned Phase 0 file record verse-division shifts?
hits = {}
for kk in ("pmarks", "offmap", "devinv", "wgcheck", "vinv"):
    t = rt(kk)
    hits[kk] = {w: len(re.findall(w, t)) for w in [r"(?i)shift", r"(?i)verse.division", r"(?i)re-?divi", r"(?i)verse boundar"]}
R["phase0_pinned_files_shift_mentions"] = hits
print(json.dumps({k2: v for k2, v in R.items() if k2 not in ("tagged_tokens", "shift_pairs_all")}, ensure_ascii=False)[:6000])
for s in shifts: print("SHIFT", s["pair"], s["words_moved"], s["direction"][:4], s["moved"][:80])
print("ntok", len(toks))
print("sha", wjson("unit_numbering.json", R))
