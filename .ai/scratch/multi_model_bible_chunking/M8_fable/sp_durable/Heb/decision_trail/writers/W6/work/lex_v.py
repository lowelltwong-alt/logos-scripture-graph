import subprocess,sys
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\lexical\lexical_layer.py"
W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W6\work"
import os
env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",PYTHONUTF8="1",PYTHONIOENCODING="utf-8")
for v in ["10.%d"%i for i in range(18,40)]+["11.1"]:
    r=subprocess.run([sys.executable,"-I","-X","utf8","-B",H,"verse","--book","Heb",v],capture_output=True,env=env)
    open(W+r"\lex_v_%s.txt"%v,"wb").write(r.stdout+r.stderr)
    print(v,r.returncode,len(r.stdout),len(r.stderr))
