"""Shared loader. Inputs: SP/Acts/Acts_rp.txt, Acts_sbl.txt, Acts_web_clean.txt, pmarks_Acts.json via acts_lib."""
import sys,importlib.util
sys.dont_write_bytecode=True
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
s=importlib.util.spec_from_file_location("acts_lib",SP+r"\Acts\tools\acts_lib.py")
A=importlib.util.module_from_spec(s); sys.modules["acts_lib"]=A; s.loader.exec_module(A)
def raw(n):
    d={}
    for l in open(SP+"\\Acts\\"+n,encoding="utf-8",newline="\n").read().split("\n"):
        if l:
            k,t=l.split("\t",1); _,c,v=k.split("."); d[(int(c),int(v))]=t
    return d
RP=raw("Acts_rp.txt"); SB=raw("Acts_sbl.txt"); WEB=A.load_web_clean(); PM=A.load_pmarks()
