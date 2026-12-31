"""Compare the merged lanes' pin list of the source book (its installed merged_params) with the port's pins(). Read-only."""
import importlib.util, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B"
MSP = os.path.join(OUT, sys.argv[1] if len(sys.argv) > 1 else "mirror", "M8", "sp_durable")
rom = json.load(open(os.path.join(SP, "Rom", "close", "merged_params.v1.json"), encoding="utf-8"))
print("ROM keys", sorted(rom))
print("ROM duties", json.dumps(rom.get("ruling_duties"), ensure_ascii=False)[:900])
print("ROM lane_pins", {k: len(v) for k, v in (rom.get("lane_pins") or {}).items()}, "fill_extra keys", sorted(rom.get("task_fill_extra", {})))
spec = importlib.util.spec_from_file_location("g", os.path.join(MSP, "Rev", "close", "gen_merged_params_rev.py"))
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
P, lp = g.pins(11)
norm = lambda s: re.sub(r"\bROMANS\b|\bREV\b", "BOOK", re.sub(r"\b(Rom|Rev)\b", "B", re.sub(r"\b(rom|rev)\b", "b", s)))
rv = {norm(x[0]): x[0] for x in P}
rm = {norm(x[0]): x for x in rom["pins"]}
print("ROM pins", len(rm), "REV pins", len(rv))
for k in sorted(set(rm) - set(rv)):
    if "/review/landed/" in k or "/review/coverage/" in k or "controlling" in k:
        continue
    print("ROM-ONLY", rm[k][0], "|", rm[k][1][:40], "|", rm[k][2][:90])
for k in sorted(set(rv) - set(rm)):
    if "/review/landed/ruling" in k or "/review/coverage/ruling" in k:
        continue
    print("REV-ONLY", rv[k])
print("ROM ruling-like pins", sum(1 for k in rm if "ruling" in k), "REV", sum(1 for k in rv if "ruling" in k))
