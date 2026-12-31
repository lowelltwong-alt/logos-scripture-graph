import sys; from pathlib import Path
p=Path(sys.argv[1]); s=p.read_text(encoding="utf-8")
def r(a,b):
    global s
    if s.count(a)!=1: sys.exit("REFUSED %d %s"%(s.count(a),a[:60]))
    s=s.replace(a,b)
r('d["items"].append({"reader": "K4"','d["also_called_false_in_a_finding"] = [{"reader": "K4"')
r('does not name it"})\n','does not name it"}]\n')
a=s.index('d["marks"] = len'); b=s.index('it = d.pop("items")')
s=s[:a]+'d["what"] = "Every statement in the closed rows that a record reader called false. The marks in items stand in the reports\' own lists (row_statements_false); a statement called false only in a finding stands under also_called_false_in_a_finding. No row has been changed (ruling R253, point 2)."\nd["statements_with_those_in_findings"] = d["statements"] + 1; d["passages_with_those_in_findings"] = len({i["decision_id"] for i in d["items"] + d["also_called_false_in_a_finding"]})\n'+s[b:]
r('it = d.pop("items"); d["items"] = it','it = d.pop("items"); al = d.pop("also_called_false_in_a_finding"); d["items"] = it; d["also_called_false_in_a_finding"] = al')
r('print(d["marks"], d["statements"], d["passages"])','print(d["marks"], d["statements"], d["passages"], d["statements_with_those_in_findings"], d["passages_with_those_in_findings"])')
Path(sys.argv[2]).write_bytes(s.encode("utf-8"))
