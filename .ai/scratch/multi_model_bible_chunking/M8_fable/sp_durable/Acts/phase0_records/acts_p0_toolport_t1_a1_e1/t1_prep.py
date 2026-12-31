"""Lane T1: build the broken copy (OUT/broken, a copy of the mirror with four named breakages in citation_sweep.py)
and the synthetic rows file (OUT/synthetic_rows.jsonl). Writes only in OUT; names every file (no listing, no glob)."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
SRC, DST = OUT / "mirror" / "M8", OUT / "broken" / "M8"
FILES = ["sp_durable/Acts/tools/" + f for f in ("_adapt_tools_acts.py", "_adapt_tools_acts_spec.py", "check_web_quotes.py",
                                                  "check_register.py", "acts_lib.py", "citation_sweep.py",
                                                  "_test_tools_acts.py")] \
    + ["sp_durable/Rom/tools/citation_sweep.py", "sp_durable/Rom/tools/_test_tools_rom.py"] \
    + ["sp_durable/Acts/" + f for f in ("acts_device_inventory.json", "Acts_rp.txt", "Acts_sbl.txt", "Acts_web_clean.txt",
                                         "pmarks_Acts.json", "web_greek_offset_map.json", "verse_inventory.json",
                                         "web_greek_verse_check.json")] \
    + ["greek_substrate/tools/greek_lib.py"]
BREAKS = [
    ("device pair dropped (VISION 9:12, as read)",
     'DEVICE_PAIRS = {fam: _pairset(fam + "_PAIRS") for fam in DEVICE_FAMILIES}\n',
     'DEVICE_PAIRS = {fam: _pairset(fam + "_PAIRS") for fam in DEVICE_FAMILIES}\n'
     'DEVICE_PAIRS["VISION"] = DEVICE_PAIRS["VISION"] - {(9, 12)}   # T1 BROKEN COPY: one verse dropped as read\n'),
    ("tier rule loosened by one tier (accent_stripped accepted as nfd)",
     '    if tier == "nfc":\n        return "nfd", tier\n',
     '    if tier in ("nfc", "accent_stripped"):   # T1 BROKEN COPY: the tier rule loosened by one tier\n'
     '        return "nfd", tier\n'),
    ("cross-tradition name dropped (Laudianus)", "|Bezae|Laudianus|Mutinensis|", "|Bezae|Mutinensis|"),
    ("sbl:Acts.28.29 refusal removed",
     '            if kind == "sbl" and not (sbl_prints(ch, v) and sbl_prints(*end_pair)):\n',
     '            if kind == "sbl" and (28, 29) not in ((ch, v), end_pair) and not (sbl_prints(ch, v) and '
     'sbl_prints(*end_pair)):   # T1 BROKEN COPY\n'),
]


def main():
    for f in FILES:
        (DST / f).parent.mkdir(parents=True, exist_ok=True)
        (DST / f).write_bytes((SRC / f).read_bytes())
    cs = DST / "sp_durable/Acts/tools/citation_sweep.py"
    text = cs.read_text(encoding="utf-8")
    for what, old, new in BREAKS:
        n = text.count(old)
        assert n == 1, (what, n)
        text = text.replace(old, new)
        print("broken: %s (1 site)" % what)
    cs.write_bytes(text.encode("utf-8"))
    rows = [
        {"decision_id": "syn_good_ok", "boundary_evidence_refs": ["web:Acts.2.23-Acts.2.23 = rp:Acts.2.23"],
         "boundary_rationale": "the speech turns at 2:23"},
        {"decision_id": "syn_dual_19_41_ok", "boundary_evidence_refs": ["web:Acts.19.41-Acts.19.41 = sbl:Acts.19.40"]},
        {"decision_id": "syn_zone_rp_24_7_warn", "boundary_evidence_refs": ["rp:Acts.24.7"]},
        {"decision_id": "syn_sbl_28_29_red", "boundary_evidence_refs": ["sbl:Acts.28.29"]},
        {"decision_id": "syn_web_8_37_red", "boundary_evidence_refs": ["web:Acts.8.37"]},
        {"decision_id": "syn_cross_red", "boundary_evidence_refs": ["rp:Acts.8.36-Acts.8.38 Laudianus prints the confession"]},
        {"decision_id": "syn_vision_outside_red", "boundary_rationale": "the en horamati at 9:9 opens the unit"},
        {"decision_id": "syn_akeldama_ok", "boundary_evidence_refs": ["web:Acts.1.19-Acts.1.19 Akeldama (transliterated)"]},
    ]
    data = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    (OUT / "synthetic_rows.jsonl").write_bytes(data.encode("utf-8"))
    print("synthetic rows: %d" % len(rows))


if __name__ == "__main__":
    main()
