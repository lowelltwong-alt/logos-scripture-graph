"""run the trail check with a draft disputes.json laid over the real folder, without writing it there. usage: trail.py CHECKER DRAFT FINAL_REL"""
import importlib.util,sys,json
from pathlib import Path
sys.dont_write_bytecode=True
ck,draft,final=Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve(),sys.argv[3]
sys.path.insert(0,str(ck.parent)); s=importlib.util.spec_from_file_location("cmt",ck); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
M8=Path("..").resolve(); tgt=(M8/"sp_durable/Mark/disputes.json"); oi,ort,orb=Path.is_file,Path.read_text,Path.read_bytes
hit=lambda p: str(p).replace("\\","/").lower().endswith("sp_durable/mark/disputes.json")
Path.is_file=lambda self: True if hit(self) else oi(self)
Path.read_text=lambda self,*a,**k: ort(draft,*a,**k) if hit(self) else ort(self,*a,**k)
Path.read_bytes=lambda self: orb(draft) if hit(self) else orb(self)
bad,facts=m.check(M8,"Mark",final,lean=True)
import collections
print(collections.Counter(c for c,_ in bad))
for c,x in bad[:40]: print(c,x[:330])
print(json.dumps(facts,ensure_ascii=False,default=str)[:700])
