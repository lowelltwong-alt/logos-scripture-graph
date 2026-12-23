import json,sys
F='decs.jsonl'
def add(i,seam,grade,why,entry='true',ef=None,story='true',sf=None,n=0,note=''):
    r={"decision_id":i,"seam_words":seam,"grade":grade,"grade_why":why,"entry":entry,"entry_faults":ef or [],"story":story,"story_faults":sf or [],"statements_checked":n,"note":note}
    open(F,'a',encoding='utf8').write(json.dumps(r,ensure_ascii=False)+'\n')
