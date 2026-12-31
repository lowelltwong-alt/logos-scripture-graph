import sys, json, re, unicodedata
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(SP / "Acts" / "tools"))
import acts_lib as A  # loads greek_lib by exact path; selftest never run
BK = SP / "Acts"
post = (BK / "tools" / "TOOLKIT.md").read_bytes().decode("utf-8")

print("== K1-D1 sigma-epsilon-lambda-alpha")
S = "\u03c3\u03b5\u03bb\u03b1"
for name in ("Acts_rp.txt", "Acts_sbl.txt"):
    t = (BK / name).read_bytes().decode("utf-8")
    raw = t.count(S); rawcf = t.casefold().count(S)
    nfd = unicodedata.normalize("NFD", t).count(S)
    st = A.strip_accents(t)
    stcf = st.casefold().replace("\u03c2", "\u03c3")
    words = re.findall(r"[^\W\d_]+", stcf)
    inside = sorted({w for w in words if S in w})
    whole = sum(1 for w in words if w == S)
    print(name, "raw", raw, "raw_casefold", rawcf, "nfd_raw", nfd, "stripped_casefold_occ", stcf.count(S),
          "whole_word", whole, "words_containing", inside[:8], "n_distinct", len(inside))
wraw = (BK / "Acts_web_clean.txt").read_bytes().decode("utf-8")
print("WEB selah casefold count", wraw.casefold().count("selah"))

print("== K1-D2 apostrophes in Acts_web_clean.txt")
w = wraw
for cp in (0x2019, 0x2018, 0x27, 0x2BC, 0x2032, 0x201B, 0x60, 0xB4):
    print("U+%04X" % cp, w.count(chr(cp)))
# classify U+2019: between letters (elision/possessive), after letter before non-letter (possessive plural or closing quote)
mid = sum(1 for m in re.finditer("\u2019", w) if m.start() > 0 and w[m.start()-1].isalpha() and m.end() < len(w) and w[m.end()].isalpha())
print("U+2019 between letters", mid)
# pair each U+2018 with the next U+2019 that is not between letters
closers, ex = 0, []
for m in re.finditer("\u2018", w):
    j = m.end()
    while True:
        j = w.find("\u2019", j)
        if j < 0: break
        if not (w[j-1].isalpha() and j + 1 < len(w) and w[j+1].isalpha()):
            break
        j += 1
    if j >= 0:
        closers += 1
        if len(ex) < 2: ex.append(w[m.start():min(j+1, m.start()+70)])
print("U+2018 opens", w.count("\u2018"), "paired closing U+2019 found", closers, "examples", ex)
web_clean = A.load_web_clean()
print("U+2019 in loaded WEB verse text", sum(v.count("\u2019") for v in web_clean.values()))

print("== tier note: 16:6, 16:7, 26:28 (skeleton tokens, as measure_a2 builds them)")
W = A.load_witnesses()
for cv, rpw, sbw in (((16, 6), "διελθοντεσ", "διηλθον"), ((16, 7), None, "ιησου"), ((26, 28), "γενεσθαι", "ποιησαι")):
    rs, ss = A.skeleton(W["rp"][cv]).split(), A.skeleton(W["sbl"][cv]).split()
    print(cv, "rp_has_rpword", rpw in rs if rpw else None, "sbl_has_rpword", rpw in ss if rpw else None,
          "sbl_has_sblword", sbw in ss, "rp_has_sblword", sbw in rs)
    # the differing words, by set difference of skeleton tokens
    print("   rp_only", sorted(set(rs) - set(ss)), "sbl_only", sorted(set(ss) - set(rs)))
for cv, a, b in (((16, 6), 0, 3), ((16, 7), 8, 14), ((26, 28), 8, 13)):
    print(cv, "RP:", " ".join(W["rp"][cv].split()[a:b]), "| SBL:", " ".join(W["sbl"][cv].split()[a:b]))

print("== plan wording verbatim")
plan = json.loads((BK / "strategy_plan_Acts.json").read_text(encoding="utf-8"))
for s in plan["scrutiny_targets"]:
    line = "- **%s** (%s). %s" % (s["target"], s["section"], s["disposition"])
    if "16:6-7" in s["target"] or "26:28" in s["target"]:
        print(repr(s["target"]), "line_in_post", post.count(line))
print("all scrutiny lines verbatim:", all(post.count("- **%s** (%s). %s" % (s["target"], s["section"], s["disposition"])) == 1 for s in plan["scrutiny_targets"]), len(plan["scrutiny_targets"]))
INF = [m.start() for m in re.finditer("INFERRED", post)]
print("INFERRED occurrences in post", len(INF), "lines", sorted({post[:i].count("\n") + 1 for i in INF})[:30])

print("== K2-D3 expand_ref_token")
for tok in ("Acts.28.30-Acts.28.40", "Acts.28.30-40", "Acts.1.0-Acts.1.3", "Acts.1.0", "Acts.8.37", "Acts.8.36-Acts.8.38",
            "Acts.24.7", "web:Acts.24.6-Acts.24.8", "Acts.15.33-Acts.15.35", "Acts.28.32", "Acts.8.40-Acts.9.1"):
    print(tok, A.expand_ref_token(tok))
print("LAST_VERSE[28]", A.LAST_VERSE[28], "VERSE_COUNT[8]", A.VERSE_COUNT[8], "LAST_VERSE[8]", A.LAST_VERSE[8],
      "WEB_EMPTY", sorted(A.WEB_EMPTY), "(8,37) in WEB_VERSES", (8, 37) in A.WEB_VERSES)
