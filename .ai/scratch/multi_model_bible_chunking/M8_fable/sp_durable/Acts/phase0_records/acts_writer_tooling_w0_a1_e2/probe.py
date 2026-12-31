"""Probe the mirrored Acts artifacts: keys, counts and short slices only. Reads the mirror; writes nothing."""
import json, os, re, sys
OUT = os.path.dirname(os.path.abspath(__file__))
BK = os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(BK, "tools"))
import acts_lib as A

def J(n): return json.load(open(os.path.join(BK, n), encoding="utf-8"))
def short(x, n=160): s = json.dumps(x, ensure_ascii=False); return s[:n]

plan = J("strategy_plan_Acts.json")
print("PLAN keys", list(plan))
for k, v in plan.items():
    print(" ", k, type(v).__name__, len(v) if hasattr(v, "__len__") else "", short(v if not isinstance(v, list) else v[:1], 220))
pm = J("pmarks_Acts.json")
print("PMARKS keys", [(k, type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in pm.items()])
om = J("web_greek_offset_map.json")
print("OMAP keys", list(om), "zones", [(z.get("ref"), z.get("kind")) for z in om["zones"]])
print("OMAP zone0", short(om["zones"][0], 300))
di = J("acts_device_inventory.json")
print("DINV keys", list(di))
print("DINV attribution", short(di.get("attribution"), 400))
csc = di.get("citation_sweep_constants", {})
print("CSC keys", [(k, len(v) if hasattr(v, "__len__") else v) for k, v in csc.items()][:40])
print("PMARKS tail keys", [(k, type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in pm.items()][16:])
print("CAL keys", list(plan["cal_no_onset"]), short(plan["cal_no_onset"].get("verses_web"), 200))
print("ZD refs", [z["ref"] for z in plan["zone_dispositions"]])
print("P titles", [(p["id"], p["title"][:40]) for p in plan["parents"] if re.search(r"John|Mark|Luke|Rom|Corinth", p["title"])])
print("rp_paragraph_midverse", short(pm["rp_paragraph_midverse"], 150), "| sbl site key", [k for k in pm if "sbl" in k or "diff" in k or "foot" in k])
print("CSC sample", short(csc.get("SPEECH_ADDRESS_PAIRS", list(csc.values())[0] if csc else None), 120))
vi = J("verse_inventory.json"); print("VINV keys", list(vi), short(vi.get("chapters"), 120))
w = A.load_witnesses(); print("WIT keys", list(w), {k: len(v) for k, v in w.items()})
print("WEB 19:41", w["web"].get((19, 41)), "| SBL 19:40 tail", w["sbl"][(19, 40)][-60:])
print("WEB 8:37", repr(w["web"].get((8, 37))), "RP 24:7 head", w["rp"].get((24, 7), "")[:40])
print("norm_english", repr(A.norm_english("Hello, well-known “world”—yes.")))
print("expand", A.expand_ref_token("sbl:Acts.19.40-41"), A.expand_ref_token("Acts.8.36-Acts.8.38"))
print("sbl_ref", A.sbl_ref(19, 41), A.sbl_ref(24, 7), "web_prints 8:37", A.web_prints(8, 37), "rp 24:7", A.rp_prints(24, 7))
print("WEB_VERSES", len(A.WEB_VERSES), "RP", len(A.RP_VERSES), "SBL", len(A.SBL_VERSES), "LAST 8", A.LAST_VERSE[8], "COUNT 8", A.VERSE_COUNT[8])
print("skeleton", A.skeleton(w["rp"][(1, 1)])[:60])
# suite members: do any carry a fixed row field list?
for t in ["check_universals", "check_register", "check_role_tokens", "check_placeholders", "citation_sweep",
          "check_refs_mirror", "check_marks", "check_web_quotes", "ngram7", "cap_sweep", "run_validator_suite"]:
    s = open(os.path.join(BK, "tools", t + ".py"), encoding="utf-8").read()
    hits = [i + 1 for i, ln in enumerate(s.splitlines()) if re.search(r"strongest_rejected_alternative|REQUIRED_FIELDS|FIELDS\s*=|extra field|unknown field", ln)]
    print("FIELDCHK", t, hits[:8])
s = open(os.path.join(BK, "tools", "check_placeholders.py"), encoding="utf-8").read()
print("PLACEHOLDER patterns", [ln.strip()[:150] for ln in s.splitlines() if "re.compile" in ln][:6])
