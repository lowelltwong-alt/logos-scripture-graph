"""Row M8-Acts-003, the coordinating session's ruling of 2026-12-22 (04:53Z): its sentence on Romans 12:12 stands if it is unchanged since the R1 repair
and RP's own Romans 12:12 bears it, checked by script on the bytes. Checks: (1) the sentence in ROWS (row M8-Acts-003) equals byte for byte the 'new' of
R1 repair n2 (row W01-003) in Acts/writer/repairs.v1.jsonl; (2) RP's Rom.12.12 in Rom/Rom_rp.txt (read only) holds the noun of prayer with the verb of
persisting, «τῇ προσευχῇ προσκαρτεροῦντες», the dative object of G4342. usage, from sp_durable: check_row003_romans.py ROWS.jsonl"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
SENT = "At Romans 12:12, in RP's text, it is prayer too that people persist in [EXTRACTED]."
r1 = [json.loads(l) for l in Path("Acts/writer/repairs.v1.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
n2 = [x for x in r1 if x.get("n") == 2 and x.get("row") == "W01-003"]
row = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if l.strip() and '"M8-Acts-003"' in l]
rom = [l.split("\t", 1)[1] for l in Path("Rom/Rom_rp.txt").read_text(encoding="utf-8").splitlines() if l.startswith("Rom.12.12\t")]
res = {"r1_n2_found": len(n2) == 1, "r1_new_equals_sentence": len(n2) == 1 and n2[0]["new"] == SENT,
       "row_found": len(row) == 1, "sentence_in_row_device_notes": len(row) == 1 and SENT in row[0].get("device_notes", ""),
       "rp_rom_12_12_found": len(rom) == 1, "rp_holds_prayer_with_persisting": len(rom) == 1 and "τῇ προσευχῇ προσκαρτεροῦντες" in rom[0]}
res["verdict"] = "PASS" if all(res.values()) else "FAIL"
print(json.dumps(res, ensure_ascii=False)); sys.exit(0 if res["verdict"] == "PASS" else 1)
