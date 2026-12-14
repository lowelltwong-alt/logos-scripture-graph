import json,os
P='judg.json'
def load():
    return json.load(open(P,encoding='utf-8')) if os.path.exists(P) else {}
def add(n,span,verdict,reading,boundary,closeness,proposed,rival,checked,wrong,note):
    d=load()
    did='M8-Heb-%03d'%n
    d[did]={"decision_id":did,"span":span,"verdict":verdict,"my_reading_first":reading,"boundary":boundary,"closeness":closeness,"proposed":proposed,"strongest_rival":rival,"claims_checked":checked,"claims_wrong":wrong,"note":note}
    json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
