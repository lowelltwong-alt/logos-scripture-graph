import json
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\work" + "\\"
d = json.load(open(W + "W2_rows_corrected.jsonl.validator_report.json", encoding="utf-8"))
print("UNIV", json.dumps(d["universals"], ensure_ascii=False)[:1200])
inv = json.load(open(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\rev_device_inventory.json", encoding="utf-8"))
e = inv["formulae"]["meta_tauta_eidon"]
print("META", json.dumps({k: v for k, v in e.items() if k not in ("paragraph_overlay",)}, ensure_ascii=False)[:1100])
p = W + "s11_build.py"; s = open(p, encoding="utf-8").read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
sub('S("rp",1,20,2,9) + " and " + S("rp",1,20,11,15)', 'S("rp",1,20,2,10) + " and " + S("rp",1,20,12,16)')
sub('R("rp",1,20,26,27)', 'R("rp",1,20,len(W["rp"][(1,20)].split())-2,len(W["rp"][(1,20)].split())-1)')
sub("The SBLGNT twins have the same case and number (s06_layer.py, s10_more.py).", "The SBLGNT twins of these pronouns have the same case and number (s06_layer.py, s10_more.py).")
sub('"rp:Rev.2.24:4"], [], "HOLDS", f10)', '"rp:Rev.2.24:4"], [], "UNAVAILABLE", f10)')
sub("The row states each of these and concludes nothing from an absence.", "What the row says of these marks agrees with the file, and it concludes nothing from an absence.")
sub("The quotations at the difference verses 1:19 (sign only), 1:20, 2:4, 2:5 and 2:7 are", "The quotations at 1:17, 1:19, 1:20, 2:4, 2:5 and 2:7 are")
sub("and six rows close boundary_rationale on their verse count.", "and six rows (W2-001, W2-002, W2-003, W2-006, W2-007, W2-008) state in boundary_rationale that their verse count fits the guidance range.")
sub('if rid == "W2-008": ck[7]', 'if rid == "W2-004": ck[7]["result"] += " The layer gives case, number and person but no referent: it shows the second person plural on both sides of 2:23/2:24, so a change of addressee is UNAVAILABLE from it as such."\n    if rid == "W2-001": ck[4]["result"] += " The row also says rightly that 1:20 has no RP pilcrow."\n    if rid == "W2-008": ck[7]')
open(p, "w", encoding="utf-8", newline="\n").write(s)
