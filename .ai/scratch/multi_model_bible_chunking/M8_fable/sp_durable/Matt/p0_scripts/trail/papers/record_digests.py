# Each digest in the record's list of its own files (disputes.json, "records"), looked up among the project's files by content. It doesn't use the program
# that wrote the list: it digests every .json and .jsonl file of the book on LF bytes and asks which file has that digest. Run from SP: py record_digests.py OUT.json [RECORD]
import hashlib, json, sys
from pathlib import Path
B = Path("Matt"); lf = lambda p: hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()  # noqa: E731
raw = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
disp = Path(sys.argv[2]) if len(sys.argv) > 2 else B / "disputes.json"; R = json.loads(disp.read_text(encoding="utf-8"))["records"]; want = []
def walk(v, at):
    if isinstance(v, str): want.append((at, v))
    else:
        for k, x in (v.items() if isinstance(v, dict) else enumerate(v)): walk(x, at + [k])
walk(R, []); have, n = {}, 0
for p in sorted(x for x in B.rglob("*") if x.is_file() and x.suffix in (".json", ".jsonl") and ".pre_" not in x.name): n += 1; have.setdefault(lf(p), []).append(p.as_posix())
out = []
for at, v in want:
    fs = have.get(v, []); key = str(at[-1]); named = key.endswith(".json")
    ok = bool(fs) and (not named or any(f == key or f.endswith("/" + key) for f in fs))
    out.append({"at": "records/" + "/".join(map(str, at)), "digest": v, "files": fs, "holds": ok})
bad = [x for x in out if not x["holds"]]
o = {"schema": "m8_record_digests.v2", "disputes_sha256": raw(disp), "script_sha256": lf(Path(__file__)), "files_searched": n, "digests": len(out), "digests_that_hold": len(out) - len(bad), "problems": bad, "all_hold": not bad, "list": out}
Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write(json.dumps(o, ensure_ascii=False, indent=1) + "\n")
print(n, len(out), "problems", len(bad)); [print(x) for x in bad[:6]]
for x in out: "confirm" in x["at"] or print(x["at"], x["digest"][:12], x["files"])
sys.exit(1 if bad else 0)
