"""Scan Acts' record-check packet for anything the bare-text rule forbids, and prove the scan by planted faults.
Forbidden: a capital letter in an RP or SBL verse line; a pilcrow or paragraph mark in any verse line; a chapter heading ("=====", "ACTS <n>"); a file whose name
is not a part number, Q_marks.md, Q_last.md or todo_Kn.json. Every file must be UTF-8 with LF and no BOM.
usage: scan_record_packet.py PACKET_DIR   (prints counts; exit 1 on any finding or if a planted fault is missed)"""
import re, shutil, sys, tempfile
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
# v2 (readers with two digits), made by port_v5.py from scan_record_packet.py sha256 e770232e5bc37989eafd4ac95042b330d6dc6544e2b308f6176b002c1a58583c
NAME = re.compile(r"Q\d\d_(reasons|records)\.md|Q_marks\.md|Q_last\.md|todo_K\d+\.json")


def scan(d):
    bad = []
    for f in sorted(Path(d).iterdir()):
        if not NAME.fullmatch(f.name): bad.append("name: " + f.name); continue
        b = f.read_bytes()
        if b"\r" in b or b.startswith(b"\xef\xbb\xbf"): bad.append("bytes: " + f.name)
        for i, l in enumerate(b.decode("utf-8").split("\n"), 1):
            if re.match(r"(RP|SBL): ", l) and l[l.index(": ") + 2:] != l[l.index(": ") + 2:].lower(): bad.append("capital: %s:%d" % (f.name, i))
            if re.match(r"(RP|SBL|WEB): ", l) and re.search("[\u00b6\u2029\u204b]", l): bad.append("pilcrow: %s:%d" % (f.name, i))
            if re.match(r"\s*=====|\s*#+\s*ACTS \d", l): bad.append("heading: %s:%d" % (f.name, i))
    return bad


found = scan(sys.argv[1]); print("findings:", len(found)); [print("  ", x) for x in found[:10]]
tmp = Path(tempfile.mkdtemp(prefix="scan_plant_")); src = Path(sys.argv[1]) / "Q01_reasons.md"; text = src.read_text(encoding="utf-8"); misses = []
PLANTS = {"capital": lambda s: re.sub(r"(?m)^(RP: )(\S)", lambda m: m.group(1) + m.group(2).upper(), s, count=1), "pilcrow": lambda s: re.sub(r"(?m)^(WEB: )", "\\1\u00b6 ", s, count=1),
          "heading": lambda s: s + "\n===== ACTS 2 =====\n", "name": None, "bytes": lambda s: s.replace("\n", "\r\n", 1)}
for k, fn in PLANTS.items():
    d = tmp / k; d.mkdir()
    if k == "name": (d / "Acts_part_01.md").write_text(text, encoding="utf-8", newline="\n")
    else: (d / "Q01_reasons.md").write_bytes(fn(text).encode("utf-8"))
    if not any(x.startswith(k + ":") for x in scan(d)): misses.append(k)
shutil.rmtree(tmp); print("planted faults caught:", len(PLANTS) - len(misses), "of", len(PLANTS), "missed:", misses)
sys.exit(1 if found or misses else 0)
