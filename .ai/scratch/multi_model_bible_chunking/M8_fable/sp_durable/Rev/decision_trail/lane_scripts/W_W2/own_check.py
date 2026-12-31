"""Step 4 own check, independent of rev_lib: every Greek run (signs kept) of each row must be a byte substring of ONE
line of Rev_rp.txt or Rev_sbl.txt (raw files, exact paths); the 2:27 departure line must stand verbatim in the row that
holds 2:27; both attribution lines verbatim in every row; every row's 23 fields present.
usage: python -B own_check.py <rows.jsonl>"""
import json, re, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
REV = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev")
rp_lines = (REV / "Rev_rp.txt").read_text(encoding="utf-8").splitlines()
sbl_lines = (REV / "Rev_sbl.txt").read_text(encoding="utf-8").splitlines()
dep = json.loads((REV / "rev_web_departures.v1.json").read_text(encoding="utf-8"))
inv = json.loads((REV / "rev_device_inventory.json").read_text(encoding="utf-8"))
DEP227 = [d["disclosure_line"] for d in dep["departure_list"] if d["ref"] == "Rev.2.27"][0]
AG, AE = inv["attribution"]["greek"], inv["attribution"]["english"]


def is_greek_char(ch):
    return "GREEK" in unicodedata.name(ch, "") or 0x2E00 <= ord(ch) <= 0x2E7F or ch in "\u2019\u02bc"


RUN = re.compile(r"[^\s,.;:()\[\]\u00b7\u0387A-Za-z0-9\"\u201c\u201d'/_\-]+(?:[ ,\u00b7\u0387]+[^\s,.;:()\[\]\u00b7\u0387A-Za-z0-9\"\u201c\u201d'/_\-]+)*")
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]
total, bad = 0, []
for r in rows:
    assert len(r) == 23, r["decision_id"]
    blob_strings = []

    def walk(x):
        if isinstance(x, str):
            blob_strings.append(x)
        elif isinstance(x, list):
            for y in x:
                walk(y)
        elif isinstance(x, dict):
            for y in x.values():
                walk(y)
    walk(r)
    for s in blob_strings:
        for m in RUN.finditer(s):
            q = m.group(0).strip(" ,\u00b7\u0387")
            if sum(1 for ch in q if is_greek_char(ch) and ch.isalpha()) < 2:
                continue
            total += 1
            hits = [i for i, l in enumerate(rp_lines) if q in l] + [i for i, l in enumerate(sbl_lines) if q in l]
            if not hits:
                bad.append((r["decision_id"], q))
    blob = json.dumps(r, ensure_ascii=False)
    if AG not in "\n".join(blob_strings) or AE not in "\n".join(blob_strings):
        bad.append((r["decision_id"], "attribution line missing"))
    sp = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"]).groups()
    if (int(sp[0]), int(sp[1])) <= (2, 27) <= (int(sp[2]), int(sp[3])):
        if DEP227 not in "\n".join(blob_strings):
            bad.append((r["decision_id"], "2:27 departure line missing"))
        else:
            print(r["decision_id"], "holds 2:27 and carries the departure line verbatim")
print(json.dumps({"rows": len(rows), "greek_runs_checked": total, "failures": bad}, ensure_ascii=False))
