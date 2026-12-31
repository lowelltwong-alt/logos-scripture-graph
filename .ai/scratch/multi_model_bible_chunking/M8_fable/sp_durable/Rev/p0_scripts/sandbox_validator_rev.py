"""Sandboxed real-input test of _validate_strategy_rev.py: copies inputs into a fresh temp dir; never writes to SP.
Ported 2026-12-09 from Rom/p0_scripts/sandbox_validator.py; the cases are Revelation's (12:18 SBL-only, 13:1 split).
It expects _validate_strategy_rev.py beside it (scratch layout)."""
import hashlib, importlib.util, json, shutil, sys, tempfile
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
HERE = Path(__file__).resolve().parent
before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (SP / "Rev").iterdir() if p.is_file()}
res = {}
def load(d):
    spec = importlib.util.spec_from_file_location("v%d" % len(res), d / "_validate_strategy_rev.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def box(mutate=None):
    d = Path(tempfile.mkdtemp(dir=HERE / "sbx"))
    shutil.copy(HERE / "_validate_strategy_rev.py", d)
    for f in ("verse_inventory.json", "web_greek_offset_map.json", "rev_start_readiness.v1.json"):
        shutil.copy(SP / "Rev" / f, d)
    (d / "rev_device_inventory.json").write_text(json.dumps({"for_fable_end_review": [{"item": "dev item 1"}]}), encoding="utf-8")
    if mutate: mutate(d)
    return d
def refuses(mutate):
    try: load(box(mutate)).load_inputs()
    except SystemExit: return True
    return False
(HERE / "sbx").mkdir(exist_ok=True)
m = load(box()); ctx = m.load_inputs()
res["ctx_zones"] = ctx["zones"] == ["Rev.12.18", "Rev.13.1"]
res["ctx_sbl_only"] = ctx["sbl_only"] == {(12, 18)}
res["ctx_404_22ch"] = sum(ctx["chapters"].values()) == 404 and len(ctx["chapters"]) == 22 and ctx["chapters"][12] == 17
res["ctx_targets11_kinds3"] = len(ctx["targets"]) == 11 and len(ctx["kinds"]) == 3
def jm(f, fn):
    def g(d):
        p = d / f; j = json.loads(p.read_text(encoding="utf-8")); fn(j); p.write_text(json.dumps(j), encoding="utf-8")
    return g
res["mut_readiness_only_differs_refused"] = refuses(jm("rev_start_readiness.v1.json", lambda j: j["already_settled_for_rev"]["numbering"]["sbl_only_verse"].pop()))
res["mut_readiness_split_differs_refused"] = refuses(jm("rev_start_readiness.v1.json", lambda j: j["already_settled_for_rev"]["numbering"].update(sbl_split_remainder=[])))
res["mut_offset_romans_kind_refused"] = refuses(jm("web_greek_offset_map.json", lambda j: j["zones"][0].update(kind="absent_in_sbl")))
res["mut_offset_pericope_kind_refused"] = refuses(jm("web_greek_offset_map.json", lambda j: j["zones"][1].update(kind="rp_alternate_file_differs")))
res["mut_offset_nonzero_refused"] = refuses(jm("web_greek_offset_map.json", lambda j: j["zones"][1].update(offset=1)))
# a real-context GREEN plan: one parent, one part, both zones, every target and item verbatim
heads = "\n".join("## §%d s" % n for n in range(1, 12))
md = heads + "\n| P1 | 1:1-22:21 | sbl:Rev.12.18 rp:Rev.13.1 web:Rev.12.17 sbl:Rev.13.1 |\nRev.12.18 is the SBLGNT-only verse.\n"
plan = {"face": "WEB", "parents": [{"id": "P1", "start": "1:1", "end": "22:21", "verses": 404}],
        "parts": [{"id": "W1", "start": "1:1", "end": "22:21", "verses": 404}],
        "lens": {"count": 2, "reason": "x" * 40},
        "scrutiny_targets": [{"target": t, "section": "§7", "disposition": "d"} for t in ctx["targets"]],
        "device_review_items": [{"item": "dev item 1", "section": "§2", "disposition": "d"}],
        "zone_dispositions": [{"ref": z, "section": "§3", "disposition": "d"} for z in ctx["zones"]]}
r = m.check(md, plan, ctx); res["real_green"] = r["verdict"] == "GREEN"
if not res["real_green"]: print(r["problems"])
for name, extra in (("web_12_18_unreal", "web:Rev.12.18"), ("rp_12_18_unreal", "rp:Rev.12.18"),
                    ("sbl_12_19_unreal", "sbl:Rev.12.19"), ("web_22_22_unreal", "web:Rev.22.22"),
                    ("sbl_22_22_unreal", "sbl:Rev.22.22")):
    r = m.check(md + extra + "\n", plan, ctx); res[name] = any("name no verse" in p for p in r["problems"])
r = m.check(md, dict(plan, zone_dispositions=plan["zone_dispositions"][:1]), ctx)
res["zone_13_1_missing_red"] = any("zone_dispositions: not addressed" in p and "Rev.13.1" in p for p in r["problems"])
r = m.check(md, dict(plan, parents=[{"id": "P1", "start": "1:1", "end": "12:18", "verses": 225},
                                    {"id": "P2", "start": "13:1", "end": "22:21", "verses": 179}]), ctx)
res["span_to_12_18_red"] = any("not a real forward span" in p for p in r["problems"])
after = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (SP / "Rev").iterdir() if p.is_file()}
res["sp_rev_unchanged"] = before == after
shutil.rmtree(HERE / "sbx")
print(json.dumps({"results": res, "passed": sum(res.values()), "of": len(res)}, indent=1))
sys.exit(0 if all(res.values()) else 1)
