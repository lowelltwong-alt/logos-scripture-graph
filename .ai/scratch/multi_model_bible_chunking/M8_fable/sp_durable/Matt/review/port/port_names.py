"""Port Luke's reader kit to Matthew, step 1: names only, into this folder. Each file is read at the digest in PINS.
'Luke' becomes 'Matt' wherever no letter touches it (Luke, M8-Luke-050, Luke_rp, plan_Luke), luke_ becomes matt_ before a known
name, m8_luke_ becomes m8_matt_, and the .v2 in a tool's own name is dropped, since Matthew has one version. Any other
remaining 'luke' is refused, so nothing is renamed or missed silently. Book-specific facts are changed in step 2 (edit_kit.py).
usage: port_names.py SP"""
import hashlib, json, re, sys
from pathlib import Path
SRC = Path(sys.argv[1]) / "Luke/review"; H = Path(__file__).resolve().parent; sha = lambda b: hashlib.sha256(b).hexdigest()
PINS = {"mk_reader_packets.py": "411edf3eff3a", "mk_join_packets.py": "3dcc20298066", "assemble_review.v2.py": "854281841a49", "check_extract.py": "b3dbe3829862",
        "word_lookup.py": "092bcda4d4a8", "build_reader_launch.v2.py": "f3f8925075d9", "BRIEF_READER.template.v2.md": "226d0fe1103b", "fake_reader.py": "8eec04156431",
        "fake_join_reader.py": "6b9266fcd2ef", "append_review_row.py": "9d5c76e8cb05", "land_reader.py": None}
rep = []
for n, d in PINS.items():
    b = (SRC / n).read_bytes()
    if d and sha(b)[:12] != d: sys.exit("REFUSED: %s is at %s, not %s" % (n, sha(b)[:12], d))
    if b"\r" in b: sys.exit("REFUSED: CR bytes in " + n)
    t = b.decode("utf-8"); t, k1 = re.subn(r"(?<![A-Za-z])Luke(?![A-Za-z])", "Matt", t)
    t, k2 = re.subn(r"(?<![A-Za-z])luke_(?=lib|words|lemmas|reader|review|writer|rv)", "matt_", t); t, k3 = re.subn(r"m8_luke_", "m8_matt_", t); t, k4 = re.subn(r"LUKE'S", "MATTHEW'S", t)
    t, k5 = re.subn(r"\.v2(?=\.py|\.md)", "", t); left = [m.group(0) for m in re.finditer(r"\w*[Ll][Uu][Kk][Ee]\w*", t)]
    if left: sys.exit("REFUSED: %s still says %s" % (n, left[:6]))
    o = n.replace(".v2", ""); (H / o).write_bytes(t.encode("utf-8")); rep.append({"file": o, "from": n, "from_sha256": sha(b), "names": k1, "lib": k2, "schema": k3, "caps": k4, "v2_dropped": k5})
print("\n".join(json.dumps(x) for x in rep)); (H / "port_names.report.json").write_bytes((json.dumps(rep, indent=1) + "\n").encode())
