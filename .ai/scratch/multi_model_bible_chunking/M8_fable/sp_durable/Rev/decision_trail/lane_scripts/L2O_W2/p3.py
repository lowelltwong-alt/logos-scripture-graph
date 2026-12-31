import json
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\work" + "\\"
p = W + "s11_build.py"; s = open(p, encoding="utf-8").read()
def sub(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
sub('''" at a sign, per Rev_rp.txt and Rev_sbl.txt (EXTRACTED).\\nSBLGNT has no COMING_SOON hit at 2:5, per rev_device_inventory.json (EXTRACTED).")''', '''" at a sign and goes on with " + R("sbl",2,5,16,17) + ", per Rev_rp.txt and Rev_sbl.txt (EXTRACTED).")''')
sub("(rp:Rev.4.1) and gives no person: the words first person stand in that file only in its notes on 13:1 (text search of the file).", "(rp:Rev.4.1) under meta_tauta_eidon and has no key for a person (p2.py printed the entry); the words first person stand in that file only in its notes on 13:1 (text search of the file).")
open(p, "w", encoding="utf-8", newline="\n").write(s)
q = W + "tool_runs.json"; t = json.load(open(q, encoding="utf-8"))
t.append({"tool": "run_validator_suite.py, citation_sweep.py, check_marks.py, _validate_writer_part_rev.py", "args": "work/W2_rows_corrected.jsonl (my private copy with all 15 corrections applied)", "rc": 0, "result": "PENDING"})
json.dump(t, open(q, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
