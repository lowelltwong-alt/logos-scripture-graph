"""Read helper. Usage:
  k1c_peek.py lines <path> <start> <end>        (1-based inclusive, max 120 lines)
  k1c_peek.py json <path> [key ...]             (prints json value at key path, truncated)
  k1c_peek.py keys <path>                       (top-level keys and value type/len)
"""
import json, sys
mode, path = sys.argv[1], sys.argv[2]
MAXC = int(__import__("os").environ.get("PEEK_MAXC", "6000"))
if mode == "lines":
    a, b = int(sys.argv[3]), int(sys.argv[4])
    assert b - a + 1 <= 120, "range > 120 lines"
    with open(path, encoding="utf-8", newline="") as f:
        for i, ln in enumerate(f, 1):
            if i < a: continue
            if i > b: break
            s = ln.rstrip(chr(10)).rstrip(chr(13))
            parts = [s[k:k + 1500] for k in range(0, max(len(s), 1), 1500)]
            print(f"{i}: {parts[0]}")
            for q in parts[1:]:
                print(f"{i}+ {q}")
elif mode in ("json", "keys"):
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    if mode == "keys":
        for k, v in d.items():
            n = len(v) if hasattr(v, "__len__") else ""
            print(k, type(v).__name__, n)
    else:
        for k in sys.argv[3:]:
            d = d[int(k)] if isinstance(d, list) else d[k]
        s = json.dumps(d, ensure_ascii=False, indent=1)
        print(s[:MAXC] + ("\n...[truncated %d chars]" % (len(s) - MAXC) if len(s) > MAXC else ""))
