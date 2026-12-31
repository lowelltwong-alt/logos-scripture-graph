p="gen_rows.py"; L=open(p,encoding="utf-8").read().split("\n")
assert L[31].startswith("TAGQ") and L[36].strip().startswith("s = re.sub") and L[37].strip().startswith("assert")
L[31]=r'''TAGQ = re.compile("'\x01([^\x02]+)\x02([^']*)'")'''
L[36]=r'''    s = re.sub(r"\(((?:rp|sbl):Rom\.\d+\.\d+)\) \(\1\)", r"(\1)", s)'''
L[37]=r'''    assert "\x01" not in s and "\x02" not in s, s[:200]'''
open(p,"w",encoding="utf-8",newline="\n").write("\n".join(L))
print("\n".join(L[31:38]))
