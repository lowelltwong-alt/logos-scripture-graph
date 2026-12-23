import subprocess,sys,os
T=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\lexical\lexical_layer.py"
env=dict(os.environ,PYTHONDONTWRITEBYTECODE="1",PYTHONUTF8="1",PYTHONIOENCODING="utf-8")
kind=sys.argv[1]
for k in sys.argv[2:]:
    r=subprocess.run([sys.executable,"-I","-X","utf8","-B",T,kind,"--book","Heb",k],capture_output=True,env=env)
    open(f"lex_{kind}_{k.replace('.','_').replace(':','_')}.txt","wb").write(r.stdout)
    print(k,r.returncode,len(r.stdout),r.stderr.decode("utf-8","replace")[:200])
