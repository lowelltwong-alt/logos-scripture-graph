"""Share of each packet file shown to a reader of the corrected record, from its own transcript. usage: covk.py READ_COVERAGE.py TRANSCRIPT_DIR PK_DIR OUT.json K3=<agent>:11-14 K4=<agent>:15-17"""
import json,os,subprocess,sys
RC,T,PK,OUT=sys.argv[1:5]; out={}
for a in sys.argv[5:]:
    k,x=a.split("="); ag,sp=x.split(":"); lo,hi=map(int,sp.split("-")); r={}; g=[("P%d_text.md"%n,"G%02d.json","Q%d_reasons.md"%n) for n in range(lo,hi+1)]+[("P%d_rows.md"%n,"E%02d.json","Q%d_records.md"%n) for n in range(lo,hi+1)]+[("P21_marks.md","none","Q_marks.md"),("P22_sources.md","none","Q_sources.md")]+([("P23_others.md","none","Q_others.md")] if hi==17 else [])
    for f,v,name in g:
        j=os.path.join(os.path.dirname(OUT),"tmp_%s_%s.json"%(k,f[:-3])); 
        if os.path.exists(j): os.remove(j)
        p=subprocess.run([sys.executable,"-B",RC,T+"/agent-%s.jsonl"%ag,"--packets-dir",PK,"--glob",f,"--verdict",v,"--json",j],capture_output=True,text=True,encoding="utf-8")
        if not os.path.exists(j): print("FAILED",k,f,p.stderr[-300:]); continue
        d=json.load(open(j,encoding="utf-8")); os.remove(j); y=d["files"][f] if f in d["files"] else list(d["files"].values())[0]; r[name]={"shown":y["shown"],**({"shown_before_it_was_answered":y["before_verdict"]} if v!="none" else {})}
    out[k]={"record_sha256":d["record_sha256"],"files":r}; print(k,len(r),"files, least shown",min(y["shown"] for y in r.values()),"least before its answer",min(y.get("shown_before_it_was_answered",1) for y in r.values()))
json.dump({"schema":"m8_mark_record_reader_coverage.v1","readers":out},open(OUT,"w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=1)
