"""eol_pairs.py SP OUT.jsonl UTC : one correction row for each kept answer file of an Acts record reader whose digest in the reader's report is that of the bytes with
Windows line ends (R253 point 3, E-73). A pair is written only where the kept copy, turned back to Windows line ends, has exactly the digest the report lists. Create-only."""
import hashlib, json, sys
from pathlib import Path
SP, out, utc = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]; sha = lambda b: hashlib.sha256(b).hexdigest(); rows, same, bad = [], 0, []
def listed(o, at=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from listed(v, f"{at}.{k}" if at else k)
    elif isinstance(o, str) and len(o) == 64: yield at, o
for rep in sorted((SP / "Acts/decision_trail/readers").glob("*/record_check_*.json")):
    R = json.loads(rep.read_text(encoding="utf-8")); L = dict(listed(R.get("answers_sha256") or {}, "answers_sha256"))
    for k, want in L.items():
        name = Path(k.split("answers_sha256.", 1)[1].replace("\\", "/")).name; p = rep.parent / (name if name.endswith(".json") else name + ".json")
        if not p.is_file(): bad.append((rep.name, k, "no kept copy")); continue
        b = p.read_bytes(); crlf = sha(b.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        if sha(b) == want: same += 1
        elif b.count(b"\r") == 0 and crlf == want:
            rows.append({"schema": "m8_eol_digest_correction.v1", "path": p.relative_to(SP.parent).as_posix(), "digest_key": k, "recorded_sha256": want, "canonical_lf_sha256": sha(b), "proof": "sha256 of the CRLF form of the current LF bytes equals recorded_sha256 (MEASURED)", "recorded_in": rep.relative_to(SP.parent).as_posix(), "recorded_in_row": None, "measured_at": utc})
        else: bad.append((rep.name, k, "no form of the kept copy has the digest"))
print("reports' answer files kept with the digest they list", same, "| proved pairs", len(rows), "| not proved", bad)
for r in rows: print(r["path"][33:], r["digest_key"], r["recorded_sha256"][:12], r["canonical_lf_sha256"][:12])
if bad: sys.exit(1)
if out.exists(): sys.exit("REFUSED: output exists")
out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
