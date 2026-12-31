"""gen_disputes.v_k15.py from v_k14.py: one change. RK, the pattern that finds the record reader named in a fix-list item, read one digit after the K, so K50 to K69 lost their last digit in asked_by (record reader K72, finding K72-F7).
usage: mk_vk15.py V_K14 OUT (create-only)"""
import sys
s = open(sys.argv[1], encoding="utf-8", newline="").read(); a, b = 'RK = re.compile(r"[Rr]ecord reader K\\d")', 'RK = re.compile(r"[Rr]ecord reader K\\d+")'
assert s.count(a) == 1 and s.count("K\\d") == 1, (s.count(a), s.count("K\\d")); s = s.replace(a, b)
assert s.startswith('"""'); s = '"""v_k15 (mk_vk15.py): v_k14 with one change, the record reader\'s whole number in asked_by (K72-F7).\n' + s[3:]
open(sys.argv[2], "x", encoding="utf-8", newline="").write(s); print("ok")
