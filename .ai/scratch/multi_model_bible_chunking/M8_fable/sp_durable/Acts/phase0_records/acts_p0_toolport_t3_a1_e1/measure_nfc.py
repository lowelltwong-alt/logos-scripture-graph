"""Lane T3: which code points make a witness verse non-NFC (code points and categories only; no witness text printed)."""
import json, os, sys, unicodedata
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts", "tools"))
import acts_lib as A  # noqa: E402
res = {}
for n, vs in (("rp", A._read_tsv("Acts_rp.txt")), ("sbl", A._read_tsv("Acts_sbl.txt"))):
    for k, t in vs.items():
        if A.nfc(t) != t:
            bad = sorted({"U+%04X %s %s" % (ord(ch), unicodedata.category(ch), unicodedata.name(ch, "?"))
                          for ch in t if unicodedata.normalize("NFC", ch) != ch})
            t2 = "".join(A.nfc(ch) if unicodedata.category(ch)[0] == "P" else ch for ch in t)
            res["%s %d:%d" % (n, *k)] = {"singletons": bad, "letters_nfc": A.nfc(t2) == t2}
print(json.dumps(res, ensure_ascii=False))
