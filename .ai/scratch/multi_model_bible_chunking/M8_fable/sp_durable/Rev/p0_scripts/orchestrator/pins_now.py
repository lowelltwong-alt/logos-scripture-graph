import hashlib, re, sys
from pathlib import Path
# pins_now.py SP BRIEF...: every `SP\path` | `sha` table row re-hashed now
sp = Path(sys.argv[1])
for b in sys.argv[2:]:
    t = (sp / b).read_text(encoding="utf-8"); ok = bad = 0; led = "ERROR_PATTERN_LEDGER" in t
    for m in re.finditer(r"`([^`\n]+)`\s*\|\s*`?([0-9a-f]{64})`?", t):
        p, h = m.group(1), m.group(2)
        q = p.replace("<<OUT>>", "")
        for pre, root in (("SP" + chr(92), sp), ("M8" + chr(92), sp.parent)):
            if q.startswith(pre): q = str(root / q[len(pre):].replace(chr(92), "/"))
        try: d = hashlib.sha256(Path(q).read_bytes()).hexdigest()
        except OSError as e: d = "ERR " + type(e).__name__
        if d == h: ok += 1
        else: bad += 1; print("  MISMATCH", p[:90], h[:12], d[:16])
    print(b, "pins ok", ok, "bad", bad, "names ledger", led, "ledger pinned", bool(re.search(r"ERROR_PATTERN_LEDGER[^|\n]*\|\s*`?[0-9a-f]{64}", t)))
