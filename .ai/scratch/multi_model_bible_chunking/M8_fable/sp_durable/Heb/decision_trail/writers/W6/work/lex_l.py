import subprocess,sys,os
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\lexical\lexical_layer.py"
W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W6\work"
env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",PYTHONUTF8="1",PYTHONIOENCODING="utf-8")
for g in sys.argv[1:]:
    r=subprocess.run([sys.executable,"-I","-X","utf8","-B",H,"lemma","--book","Heb",g],capture_output=True,env=env)
    open(W+r"\lex_l_%s.txt"%g,"wb").write(r.stdout+r.stderr)
    print(g,r.returncode,len(r.stdout))
