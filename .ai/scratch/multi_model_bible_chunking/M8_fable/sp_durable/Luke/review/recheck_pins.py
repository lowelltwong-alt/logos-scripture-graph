"""Do the pins of a built brief still hold, and does it name nothing it must not? usage: recheck_pins.py BRIEF.md ..."""
import hashlib, re, sys
from pathlib import Path
SP = Path(__file__).resolve().parents[2]; WORDS = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv\words")
for b in sys.argv[1:]:
    t = Path(b).read_text(encoding="utf-8"); P = re.findall(r"^\| `([^`]+)` \|.*?`([0-9a-f]{64})`", t, re.M)
    bad = [f for f, d in P if hashlib.sha256((SP / f[3:].replace("\\", "/") if f.startswith("SP\\") else Path(f) if ":" in f else WORDS / f).read_bytes()).hexdigest() != d]
    leak = [l.strip()[:160] for l in t.split("\n") if re.search(r"sonnet|10:17|10:20|\bjoy\b|toss|M8-Luke-062|review_RS|FIX_PASS|readers.RS|hard.list|left out", l, re.I)]
    print(Path(b).name, "pins", len(P), "changed", bad, "| lines that would give something away", leak)
