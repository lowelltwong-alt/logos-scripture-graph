"""Test Acts' word lookup (Acts/review/word_lookup.py) on the review round's extracts before the record-check readers are given it.
usage (from SP): test_word_lookup.py WORDS_DIR   (prints one line per case; exit 1 if any case fails)"""
import os, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8"); W = sys.argv[1]
CASES = [(["rules"], 0, r"^- REPORTED"), (["verse", "1:1"], 0, r"^RP 1:1 \(\d+ words\)"), (["verse", "18:5"], 0, r"^RP 18:5 \(23 words\)"), (["verse", "28:31"], 0, r"^RP 28:31 \(\d+ words\)"),
         (["verse", "8:37"], 2, r"REFUSED: no word of 8:37 in either edition"), (["verse", "29:1"], 2, r"REFUSED: no extract covers Acts 29:1"),
         (["word", "G2718"], 0, r"RP in Acts \[MEASURED count, REPORTED numbers\]: 10 .*\n.*SBLGNT in Acts .*: 12 "), (["word", "G99999"], 2, r"REFUSED: G99999 stands on no word of Acts")]
bad = 0
for args, rc, pat in CASES:
    r = subprocess.run([sys.executable, "-B", "Acts/review/word_lookup.py", W, *args], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
    ok = r.returncode == rc and re.search(pat, r.stdout + r.stderr, re.M); bad += not ok; print("%s %-14s rc %d" % ("PASS" if ok else "FAIL", " ".join(args), r.returncode))
print("WORD LOOKUP TEST", "PASS" if not bad else "FAIL (%d)" % bad); sys.exit(1 if bad else 0)
