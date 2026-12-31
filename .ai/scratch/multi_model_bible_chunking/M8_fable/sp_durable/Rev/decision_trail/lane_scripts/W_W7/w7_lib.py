import sys, json
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R
W = R.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
PM = R.load_pmarks()
DINV = json.loads(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8").read())
CSC = DINV["citation_sweep_constants"]
PLAN = json.loads(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8").read())
DEPS = json.loads(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8").read())
def k(r): return tuple(int(n) for n in r.split(".")[1:])
STARTS = {k(r) for r in PM["rp_paragraph_starts"]}
MIDS = {k(r) for r in PM["rp_paragraph_midverse_offsets"]}
WEBP = {k(r) for r in PM["web_paragraph_starts"]} if isinstance(PM.get("web_paragraph_starts"), list) else set()
SIGNS = {k(r) for r in PM["sbl_variant_sites"]}
DIFF = {k(r) for r in PM["rp_sbl_differences"]}
ORDER = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
POS = {x: i for i, x in enumerate(ORDER)}
def rng(a, b): return ORDER[POS[a]:POS[b] + 1]
ROLE = CSC["family_role"]
PAIRS = {f: {tuple(x) for x in CSC[f + "_PAIRS"]} for f in ROLE}
def fams_at(x): return sorted(f for f in ROLE if x in PAIRS[f])
