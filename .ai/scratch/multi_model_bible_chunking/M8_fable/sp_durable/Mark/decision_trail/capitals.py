"""Verses that SBLGNT opens with a capital letter, against our breaks and the readers' first marks. usage, from sp_durable: capitals.py SHOWN_BREAKS.json OUT.json"""
import json,re,sys,unicodedata
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent)); import first_marks as M
c,t=M.c,M.t; rd=lambda f:[l.split("\t",1) for l in (M.B/f).read_text(encoding="utf-8").split("\n") if l.startswith("Mark.")]
first=lambda s:next((x for x in unicodedata.normalize("NFD",s) if x.isalpha()),"")
Sb={t(c(k)):v for k,v in rd("Mark_sbl.txt")}; Rp={t(c(k)):v for k,v in rd("Mark_rp.txt")}; V=list(Rp)
cap={v for v in Sb if first(Sb[v]).isupper()}; capr={v for v in Rp if first(Rp[v]).isupper()}
OUR=[t(c(a["span"].split("-")[1]))+"/"+t(c(b["span"].split("-")[0])) for a,b in zip(M.R,M.R[1:])]; op={x.split("/")[1]:x for x in OUR}
C={k:{s.split("/")[1] for d in M.load("review/r1/reader_%s/S*.json"%k) for s in d["seams"]} for k in "FS"}; C["C"]={t(c(x["before"])) for d in M.load("review/r1/confirm_C*_out/D*.json") for x in d["edges"]}
A=[v for v in V if v in cap and v in op]; N=[v for v in V if v in cap and v not in op and v!="1:1"]; L=[v for v in V if v in op and v not in cap]
def pm(v):   # the kind of letter: after a full stop or a question in the verse before?
    p=V[V.index(v)-1]; s=re.sub(r"[^\w.,;·—]","",unicodedata.normalize("NFC",Sb.get(p,"")))[-1:]; return s
o={"verses_in_SBLGNT":len(Sb),"verses_RP":len(Rp),"SBLGNT_capital":len(cap),"RP_capital":len(capr),"our_passages_opening_at_a_capital_with_1:1":sum(1 for v in ["1:1",*op] if v in cap),"our_breaks_at_a_capital":len(A),"our_breaks_without_one":[op[v] for v in L],"capitals_where_we_have_no_break":len(N),
 "drew":{k:{"our breaks at a capital":[sum(v in C[k] for v in A),len(A)],"our breaks without a capital":[sum(v in C[k] for v in L),len(L)],"capitals that are not our breaks":[sum(v in C[k] for v in N),len(N)]} for k in "FS"},"which":{k:[v for v in N if v in C[k]] for k in "FSC"},"small_letter_breaks_drawn":{k:[v for v in L if v in C[k]] for k in "FSC"},"no_break_capitals":N,"previous_verse_ends_in":{x:sum(pm(v)==x for v in cap if v!="1:1") for x in sorted({pm(v) for v in cap if v!="1:1"})}}
stop={v for v in V[1:] if v in Sb and pm(v) in ".;"}; o["verses_after_a_full_stop_or_question"]=len(stop); o["of_these_with_a_capital"]=len(stop&cap); NE=[x.split("/")[1] for x in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["shown_to_neither_full_reader"]]; both=lambda S:[sum(v in C["F"] and v in C["S"] for v in S),len(S)]
o["of_the_breaks_shown_to_neither_full_reader"]={"at a capital: both drew":both([v for v in NE if v in cap]),"without a capital: both drew":both([v for v in NE if v not in cap])}; o["named_in_no_paper_and_without_a_capital"]=[op[v] for v in NE if v not in cap]
o["the_draft_rows_the_full_readers_saw"]=(lambda D:{"breaks_without_a_capital":len([v for v in D if v not in cap]),"capitals_where_the_draft_had_no_break":len([v for v in cap if v not in D and v!="1:1"])})({t(c(json.loads(x)["span"].split("-")[0])) for x in (M.B/"review/r1/reviewed_rows.jsonl").read_text(encoding="utf-8").split("\n") if x.strip()}-{"1:1"})
Path(sys.argv[2]).write_bytes((json.dumps(o,ensure_ascii=False,indent=1)+"\n").encode("utf-8")); print(json.dumps(o,ensure_ascii=False))
