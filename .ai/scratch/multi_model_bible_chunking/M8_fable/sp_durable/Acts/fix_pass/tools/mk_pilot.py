"""The pilot reader's packet (coordinating session, R206): part 1 of the record check (M8-Acts-001, 002, 004, 005) for one fresh Sonnet reader, P1, in the lean form.
Byte copies of Q01_reasons.md and Q01_records.md from the installed packet (checked against todo_K1.json), and todo_P1.json. No Q_marks.md: each passage's own
first-marks table is in the records file, and the cap is 60,000 characters. Writes OUT, create-only.
usage (from SP): mk_pilot.py OUT"""
import hashlib, json, sys
from pathlib import Path
PK = Path("Acts/review/record_check/packet"); out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=False); sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
K1 = json.loads((PK / "todo_K1.json").read_text(encoding="utf-8")); p1 = K1["parts"][0]; assert p1["part"] == 1 and p1["ids"] == ["M8-Acts-001", "M8-Acts-002", "M8-Acts-004", "M8-Acts-005"], p1
files, size = {}, 0
for f in p1["files"]:
    b = (PK / f).read_bytes(); assert sha(b) == K1["files"][f], f; (out / f).write_bytes(b); files[f] = sha(b); size += len(b.decode("utf-8"))
assert size <= 60000, size
D = json.loads(Path("Acts/disputes.json").read_text(encoding="utf-8")); assert sha(Path("Acts/disputes.json").read_bytes()) == K1["disputes_sha256"] and D["rows_sha256"] == K1["rows_sha256"]
d = {k: K1[k] for k in ("book", "rows_sha256", "disputes_sha256", "greek_sha256", "words", "not_listed")}
d.update({"reader": "P1", "readers": 1, "pilot": "R206: one small measured share in the lean form; its grades replace K1's part-1 grades, which stay on record as an earlier reader's", "parts": [p1], "last_part": False, "ids": p1["ids"], "sample": [], "files": files, "characters": size})
(out / "todo_P1.json").write_bytes((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("pilot", size, "characters", sorted(files))
