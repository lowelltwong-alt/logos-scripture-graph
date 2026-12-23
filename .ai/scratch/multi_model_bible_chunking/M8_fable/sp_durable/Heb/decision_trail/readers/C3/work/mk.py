import json
W="C:/Users/lowel/AppData/Local/Temp/claude/s/768519703158/scratchpad/heb_rev/lane_C3/work/"
def edges(g): return {e['decision_id']:e for e in json.load(open(W+f'edges_G{g}.json',encoding='utf8'))}
def row(E,i,span,n,faults=None,note='',edges_v='right',mind='',proposed=None):
    e=E[i]; f=faults or []
    return {"decision_id":i,"span":span,"verdict":"fault" if f else "true","claims_checked":n,"faults":f,
      "edge_from_text":{"opening":e['opening'],"closing":e['closing']},"edges":edges_v,"edge_mind_changed":mind,"proposed":proposed or [],"note":note}
def chg(n,i,v,ca,note): return {"change":n,"decision_id":i,"verdict":v,"checked_against":ca,"note":note}
def save(g,rows,changes): json.dump({"rows":rows,"changes":changes},open(W+f'rows_G{g}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
