import json, sys
d = json.loads(open(sys.argv[1], encoding="utf-8").read())
print(json.dumps(d["procedure_for_the_orchestrator"]["first_l2_l2o_launch_must_show"], ensure_ascii=False, indent=0)[:5000])
