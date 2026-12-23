import subprocess,sys,os
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\lexical\lexical_layer.py"
W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W1_e2\work"
cmd=sys.argv[1]
for a in sys.argv[2:]:
    r=subprocess.run([sys.executable,"-I","-X","utf8","-B",SP,cmd,"--book","Heb",a],capture_output=True,text=True,encoding="utf-8")
    open(W+"\\lex_%s_%s.txt"%(cmd,a.replace(".","_")),"w",encoding="utf-8",newline="\n").write(r.stdout+("\nSTDERR "+r.stderr if r.stderr else ""))
    print(cmd,a,r.returncode,len(r.stdout))
