p="gen_rows.py"; L=open(p,encoding="utf-8").read().split("\n")
assert L[16].startswith("def rp(") and L[17].startswith("def sb(")
L[16]=r'''def rp(c, v, i, j=None): return "\x01rp:Rom.%d.%d\x02" % (c, v) + _sl(RPT, c, v, i, j)'''
L[17]=r'''def sb(c, v, i, j=None): return "\x01sbl:Rom.%d.%d\x02" % (c, v) + _sl(SBT, c, v, i, j)'''
open(p,"w",encoding="utf-8",newline="\n").write("\n".join(L)+("" if L[-1]=="" else "\n"))
