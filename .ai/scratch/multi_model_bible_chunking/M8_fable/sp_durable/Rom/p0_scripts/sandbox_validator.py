"""Sandboxed real-input test of _validate_strategy_rom.py: copies inputs into a fresh temp dir; never writes to SP."""
import hashlib, importlib.util, json, shutil, sys, tempfile
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
HERE = Path(__file__).resolve().parent
before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (SP / "Rom").iterdir() if p.is_file()}
res = {}
def load(d):
    spec = importlib.util.spec_from_file_location("v%d" % len(res), d / "_validate_strategy_rom.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def box(mutate=None):
    d = Path(tempfile.mkdtemp(dir=HERE / "sbx"))
    shutil.copy(HERE / "_validate_strategy_rom.py", d)
    for f in ("verse_inventory.json", "web_greek_offset_map.json", "rom_start_readiness.v1.json"):
        shutil.copy(SP / "Rom" / f, d)
    (d / "rom_device_inventory.json").write_text(json.dumps({"for_fable_end_review": [{"item": "dev item 1"}]}), encoding="utf-8")
    if mutate: mutate(d)
    return d
def refuses(mutate):
    try: load(box(mutate)).load_inputs()
    except SystemExit: return True
    return False
(HERE / "sbx").mkdir(exist_ok=True)
m = load(box()); ctx = m.load_inputs()
res["ctx_zones"] = ctx["zones"] == ["Rom.14.24", "Rom.14.25", "Rom.14.26", "Rom.16.25"]
res["ctx_sbl_absent"] = ctx["sbl_absent"] == {(14, 24), (14, 25), (14, 26)}
res["ctx_433_16ch"] = sum(ctx["chapters"].values()) == 433 and len(ctx["chapters"]) == 16 and ctx["chapters"][16] == 24
res["ctx_targets9_kinds3"] = len(ctx["targets"]) == 9 and len(ctx["kinds"]) == 3
def jm(f, fn):
    def g(d):
        p = d / f; j = json.loads(p.read_text(encoding="utf-8")); fn(j); p.write_text(json.dumps(j), encoding="utf-8")
    return g
res["mut_readiness_absent_differs_refused"] = refuses(jm("rom_start_readiness.v1.json", lambda j: j["already_settled_for_rom"]["numbering"]["absent_in_sbl"].pop()))
res["mut_readiness_empty_differs_refused"] = refuses(jm("rom_start_readiness.v1.json", lambda j: j["already_settled_for_rom"]["numbering"].update(web_empty_marker=[])))
res["mut_offset_pericope_kind_refused"] = refuses(jm("web_greek_offset_map.json", lambda j: j["zones"][0].update(kind="rp_alternate_file_differs")))
res["mut_offset_nonzero_refused"] = refuses(jm("web_greek_offset_map.json", lambda j: j["zones"][3].update(offset=1)))
# a real-context GREEN plan: one parent, one part, all four zones, every target and item verbatim
heads = "\n".join("## §%d s" % n for n in range(1, 12))
md = heads + "\n| P1 | 1:1-16:24 | rp:Rom.14.24 web:Rom.14.26 sbl:Rom.14.23 |\nRom.16.25 is the WEB empty marker.\n"
plan = {"face": "WEB", "parents": [{"id": "P1", "start": "1:1", "end": "16:24", "verses": 433}],
        "parts": [{"id": "W1", "start": "1:1", "end": "16:24", "verses": 433}],
        "lens": {"count": 2, "reason": "x" * 40},
        "scrutiny_targets": [{"target": t, "section": "§7", "disposition": "d"} for t in ctx["targets"]],
        "device_review_items": [{"item": "dev item 1", "section": "§2", "disposition": "d"}],
        "zone_dispositions": [{"ref": z, "section": "§3", "disposition": "d"} for z in ctx["zones"]]}
r = m.check(md, plan, ctx); res["real_green"] = r["verdict"] == "GREEN"
if not res["real_green"]: print(r["problems"])
for name, extra in (("web_16_25_unreal", "web:Rom.16.25"), ("rp_16_26_unreal", "rp:Rom.16.26"), ("sbl_14_24_unreal", "sbl:Rom.14.24"),
                    ("sbl_14_26_unreal", "sbl:Rom.14.26")):
    r = m.check(md + extra + "\n", plan, ctx); res[name] = any("name no verse" in p for p in r["problems"])
r = m.check(md, dict(plan, zone_dispositions=plan["zone_dispositions"][:3]), ctx)
res["zone_16_25_missing_red"] = any("zone_dispositions: not addressed" in p and "Rom.16.25" in p for p in r["problems"])
r = m.check(md, dict(plan, parents=[dict(plan["parents"][0], end="16:25", verses=434)]), ctx)
res["span_to_16_25_red"] = any("not a real forward span" in p for p in r["problems"])
after = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (SP / "Rom").iterdir() if p.is_file()}
res["sp_rom_unchanged"] = before == after
shutil.rmtree(HERE / "sbx")
print(json.dumps({"results": res, "passed": sum(res.values()), "of": len(res)}, indent=1))
sys.exit(0 if all(res.values()) else 1)
