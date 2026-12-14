"""K1: verify every pinned input digest from the brief (read-only, exact paths)."""
import hashlib, json, os, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
PINS = [
    (r"Heb\tools\TOOLKIT.md", "5cae83e6ca3955aefba4fb4a24f85e49c52513da5a361abd0e7a2f70d201fc96"),
    (r"Heb\Heb_rp.txt", "cb6f72f12f679352b26e883006f85c81b3716862abe7c79862642273e294e5de"),
    (r"Heb\Heb_sbl.txt", "ba30390e17c5cc6fabe15988fefcc51448dbaa5db1e4550ef666e4270edb9549"),
    (r"Heb\Heb_web_clean.txt", "17ab516dd5c533526ad698d0b4a188762bf53d027f13018dcb882ecceae29192"),
    (r"Heb\pmarks_Heb.json", "b1d6463b015c6891f4120e5faf591dd436259ff7ba72392816386fbea659cdd5"),
    (r"Heb\web_greek_offset_map.json", "59885b1134d92e444e024cdf495031638646dcdf4867bf8ae89d7606399e31c3"),
    (r"Heb\verse_inventory.json", "1ba8eefe473f4ece0d54132015bf48bb5ca8f743dfd10efc72cbce1ca9a8f977"),
    (r"Heb\web_greek_verse_check.json", "faea4933b63d86dd9192fdac10568de743935b801a93866acd8037abcb159961"),
    (r"Heb\Heb_web.usfm", "f09379a65743ef9b0d0ce748b4f0d6d2c621218141c38bb57ccdde4e4687b97a"),
    (r"Heb\heb_stage_report.json", "78e5332d848f5548b42dacd868a7ab66e1493a670192bd2a4738292313900caa"),
    (r"Heb\heb_device_inventory.json", "acd73b676f69ab2d9fa2ecb4f86fb33d75b63dc4dff4ef5fc7749f137d2bb8e4"),
    (r"Heb\book_strategy_Heb.md", "37c77e749b79ff8a3998c18ff4f455d6051e04168d6f61a6bf9a35482cff8beb"),
    (r"Heb\strategy_plan_Heb.json", "d23a5dc84561f849cbee1ce11d667cad9dbd90770dc6fe71fb17987cebb23cf0"),
    (r"Heb\_validate_strategy_heb.py", "0bde7d50e4a547cb70831902c35c8ddfcbdf207d11bb89e3d76d595b189c2186"),
    (r"Heb\tools\heb_lib.py", "ff6556db34fca9b34dad7339e1077d5e86f53d8f357eab45349473bec8d02f43"),
    (r"..\greek_substrate\tools\greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
    (r"campaign\grader_models.v1.json", "cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d"),
    (r"campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
    (r"..\ERROR_PATTERN_LEDGER.v1.md", "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
]
out = {}
bad = 0
for rel, exp in PINS:
    p = os.path.normpath(os.path.join(SP, rel))
    with open(p, "rb") as f:
        b = f.read()
    got = hashlib.sha256(b).hexdigest()
    ok = got == exp
    bad += (not ok)
    out[rel] = {"expected": exp, "measured": got, "match": ok, "bytes": len(b), "cr": b.count(b"\r")}
    print(("OK  " if ok else "BAD ") + rel, len(b), "CR=%d" % b.count(b"\r"))
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "k1_pins.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(out, f, indent=1)
print("mismatches:", bad)
sys.exit(1 if bad else 0)
