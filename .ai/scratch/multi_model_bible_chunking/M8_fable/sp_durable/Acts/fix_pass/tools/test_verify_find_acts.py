import json, sys, hashlib; from pathlib import Path
o=Path(sys.argv[1]); o.mkdir(exist_ok=True); S="C:\\x\\M8_fable\\sp_durable\\campaign\\decision_index\\show_decision.py"
ix="Acts/decision_trail/index/decision_index_Acts.v1.jsonl"; h=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
raw=[json.loads(l) for l in Path(ix).read_text(encoding="utf-8").splitlines()]
qs=[]
def w(x):
    if isinstance(x,str): qs.append(x)
    elif isinstance(x,dict): [w(v) for v in x.values()]
    elif isinstance(x,list): [w(v) for v in x]
w(raw[0]); quote=max(qs,key=len)[:80]
def deliv(name,**k):
    d={"steps":[1,2],"answer_decision_id":"M8-Acts-028","index_sha256":h(ix),"rows_sha256":h("Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl"),"disputes_sha256":h("Acts/disputes.json"),"answer":"word "*30,"quotes":[quote]}; d.update(k); (o/name).write_text(json.dumps(d),encoding="utf-8",newline="\n")
deliv("good.json"); deliv("q.json",quotes=["not in there at all zz"]); deliv("far.json",answer_decision_id="M8-Acts-100")
A='python -B "%s" --index "C:\\i\\decision_index_Acts.v1.jsonl" '%S
def tr(name,*cmds):
    L=[]
    for c in cmds:
        b={"type":"tool_use","name":"Bash","input":{"command":c}} if isinstance(c,str) else {"type":"tool_use","name":c[0],"input":c[1]}
        L.append(json.dumps({"message":{"role":"assistant","model":"claude-sonnet-5-6","id":str(len(L)),"content":[b]}}))
    (o/name).write_text("\n".join(L)+"\n",encoding="utf-8",newline="\n")
H='sha256sum "%s" "C:\\i\\decision_index_Acts.v1.jsonl"'%S
tr("t_ok.jsonl",H,A+"--help",A+"--hardest 5 > w/1.txt",A+"--unit M8-Acts-028 > w/2.txt",A+"--unit M8-Acts-028 --trail > w/3.txt 2>&1")
tr("t_four.jsonl",A+"--hardest 5 > a",A+"--unit M8-Acts-028 > b; "+A+"--unit M8-Acts-027 > c",A+"--unit M8-Acts-069 > d")
tr("t_x.jsonl",A.replace("python -B","python -X utf8 -B")+"--hardest 5 > a",A.replace("python -B","py -3")+"--unit M8-Acts-028 > b",A+"--unit 1",A+"--unit 2")
tr("t_var.jsonl",'P="C:/x/show_decision.py"; I="C:/i/decision_index_Acts.v1.jsonl"; python -B "$P" --index "$I" --hardest 5 > a; python -B "$P" --index "$I" --unit 1 > b; python -B "$P" --index "$I" --unit 2 > c; python -B "$P" --index "$I" --unit 3 > d')
tr("t_loop.jsonl","for u in 1 2 3 4; do "+A+"--unit $u > $u.txt; done")
tr("t_heredoc.jsonl",A+"--hardest 5 > a","cat > make.py <<'EOF'\nsteps=['python -B show_decision.py --unit 1','python -B show_decision.py --unit 2','python -B show_decision.py --unit 3','x show_decision.py --unit 4']\nEOF\npython make.py")
tr("t_grep.jsonl",A+"--hardest 5 > a",("Grep",{"pattern":"x","path":"C:/i/decision_index_Acts.v1.jsonl"}))
tr("t_full.jsonl",A+"--unit 1 --full > a")
tr("t_read.jsonl",A+"--hardest 5 > a",("Read",{"file_path":"C:\\x\\M8_fable\\sp_durable\\Acts\\disputes.json"}))
