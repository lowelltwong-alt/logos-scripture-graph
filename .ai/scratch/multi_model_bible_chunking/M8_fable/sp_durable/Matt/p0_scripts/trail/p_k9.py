"""Drop the unused GL line that p_k8 added. usage: p_k9.py GEN_IN GEN_OUT (create-only)"""
import sys
L = open(sys.argv[1], encoding="utf-8").read().split("\n"); g = [i for i, l in enumerate(L) if l.startswith("GL = ")]; assert len(g) == 1, g
del L[g[0]]; open(sys.argv[2], "x", encoding="utf-8", newline="\n").write("\n".join(L)); print("ok")
