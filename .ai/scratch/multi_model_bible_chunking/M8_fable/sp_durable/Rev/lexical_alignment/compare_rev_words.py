"""Read-only: compare parsed Revelation words (set A RP REV.csv; set B MorphGNT 87-Re) with the staged
Rev_rp.txt / Rev_sbl.txt, verse by verse, after a declared normalisation (NFD, strip marks, lowercase,
final sigma -> sigma, Greek letters only). Writes one JSON summary to argv[3]."""
import csv, hashlib, json, re, sys, unicodedata
from pathlib import Path
M8 = Path(sys.argv[1]); SPREV = Path(sys.argv[2]); OUT = Path(sys.argv[3])
GREEK = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]+")
def norm(w):
    w = unicodedata.normalize("NFD", w)
    w = "".join(c for c in w if not unicodedata.combining(c)).lower().replace("ς", "σ")
    return "".join(GREEK.findall(w))
def words(text):
    return [n for n in (norm(t) for t in GREEK.findall(unicodedata.normalize("NFD", text).replace("\u2019", ""))) if n]
def toks(text):
    out = []
    for t in text.split():
        n = norm(t)
        if n: out.append(n)
    return out
def tsv(p):
    d = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip(): continue
        ref, txt = line.split("\t", 1)
        _, c, v = ref.split(".")
        d[(int(c), int(v))] = txt
    return d
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
A = M8 / "lexical_substrate/A_rp_parsed_nt/REV.csv"
B = M8 / "lexical_substrate/B_sblgnt_morphgnt_nt/87-Re-morphgnt.txt"
RP, SBL = SPREV / "Rev_rp.txt", SPREV / "Rev_sbl.txt"
ENTRY = re.compile(r"(\S+)\s+((?:\d+\s+)+)\{([^}]+)\}")
a = {}; a_entries = 0; a_unparsed = 0
with A.open(encoding="utf-8-sig", newline="") as fh:
    for row in csv.DictReader(fh):
        c, v = int(row["chapter"]), int(row["verse"])
        ents = ENTRY.findall(row["text"])
        a_entries += len(ents)
        rest = ENTRY.sub(" ", row["text"]).strip()
        if GREEK.search(rest): a_unparsed += 1
        a[(c, v)] = [norm(w) for w, _, _ in ents]
b = {}; b_rows = 0
for line in B.read_text(encoding="utf-8").splitlines():
    f = line.split(" ")
    if len(f) < 7: continue
    bcv = f[0]; c, v = int(bcv[2:4]), int(bcv[4:6]); b_rows += 1
    b.setdefault((c, v), []).append(norm(f[4]))
def compare(parsed, staged, tokenizer):
    keys_p, keys_s = set(parsed), set(staged)
    eq, diff = 0, []
    tok_p = tok_s = 0
    for k in sorted(keys_p & keys_s):
        sp, ss = parsed[k], tokenizer(staged[k])
        tok_p += len(sp); tok_s += len(ss)
        if sp == ss: eq += 1
        else:
            i = next((j for j in range(min(len(sp), len(ss))) if sp[j] != ss[j]), min(len(sp), len(ss)))
            diff.append({"ref": f"Rev.{k[0]}.{k[1]}", "parsed_n": len(sp), "staged_n": len(ss), "first_diff_at": i,
                         "parsed_ctx": sp[max(0, i-2):i+3], "staged_ctx": ss[max(0, i-2):i+3]})
    return {"verses_parsed": len(keys_p), "verses_staged": len(keys_s), "common": len(keys_p & keys_s),
            "only_parsed": [f"Rev.{c}.{v}" for c, v in sorted(keys_p - keys_s)],
            "only_staged": [f"Rev.{c}.{v}" for c, v in sorted(keys_s - keys_p)],
            "tokens_parsed": tok_p, "tokens_staged": tok_s, "verses_equal": eq, "verses_differ": len(diff),
            "differences": diff}
res = {"schema": "m8_lexical_alignment_check.v1", "tier": "MEASURED",
       "normalisation": "NFD; strip combining marks; lowercase; final sigma to sigma; keep Greek letters only; staged text split on whitespace",
       "inputs_sha256_raw": {"A_REV.csv": sha(A), "B_87-Re-morphgnt.txt": sha(B), "Rev_rp.txt": sha(RP), "Rev_sbl.txt": sha(SBL)},
       "A_entries": a_entries, "A_verses_with_unparsed_greek": a_unparsed, "B_rows": b_rows,
       "A_vs_Rev_rp": compare(a, tsv(RP), toks), "B_vs_Rev_sbl": compare(b, tsv(SBL), toks)}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
for k in ("A_vs_Rev_rp", "B_vs_Rev_sbl"):
    r = res[k]; print(k, {x: r[x] for x in ("verses_parsed", "verses_staged", "common", "tokens_parsed", "tokens_staged", "verses_equal", "verses_differ")}, "only_parsed", r["only_parsed"][:5], "only_staged", r["only_staged"][:5])
print("A_entries", a_entries, "A_unparsed_verses", a_unparsed, "B_rows", b_rows)
