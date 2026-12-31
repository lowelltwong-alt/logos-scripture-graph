import subprocess, sys, re, collections
S = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad"
src = open(S + r"\rev_p0\pilot_check.py", encoding="utf-8").read(); m = re.search(r"\[:(\d+)\]", src[src.rfind("for "):]); print("print limit in tail:", src.splitlines()[-4:][-1][:200])
q = subprocess.run([sys.executable, "-I", "-X", "utf8", "-B", S + r"\rev_p0\pilot_check.py", S + r"\rev_r\lane_L2O_W6\lens_L2O_W6.json", "W6"], capture_output=True, text=True, encoding="utf-8", cwd=S + r"\rev_p0")
L = [x for x in q.stdout.splitlines() if x.startswith("  - ")]; print(len(L), re.search(r'"problems": \d+', q.stdout)); print(collections.Counter(re.sub(r"W6-\d+ layer row G\w+", "ROW", x)[:170] for x in L).most_common(8))
