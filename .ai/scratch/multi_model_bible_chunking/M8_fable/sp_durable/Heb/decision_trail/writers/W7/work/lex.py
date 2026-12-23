import subprocess,sys,os
L=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\lexical\lexical_layer.py"
W=os.path.dirname(os.path.abspath(__file__))
env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",PYTHONUTF8="1")
cmd=sys.argv[1]
for a in sys.argv[2:]:
    r=subprocess.run([sys.executable,"-I","-X","utf8","-B",L,cmd,"--book","Heb",a],capture_output=True,text=True,encoding="utf-8",env=env)
    open(os.path.join(W,f"lex_{cmd}_{a}.txt"),"w",encoding="utf-8",newline="\n").write(r.stdout+("\nSTDERR "+r.stderr if r.returncode else ""))
    print(a,r.returncode,len(r.stdout))
