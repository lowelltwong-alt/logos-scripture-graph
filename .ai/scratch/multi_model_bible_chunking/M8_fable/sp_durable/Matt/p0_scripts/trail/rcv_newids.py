"""All new ids in the endreview layer of rcv_proof.json, distinct, and whether each is an id of routed_items.addendum_4. usage: rcv_newids.py PROOF ADDENDUM_4"""
import json, sys
P = json.load(open(sys.argv[1], encoding="utf-8")); A4 = {json.loads(l)["id"] for l in open(sys.argv[2], encoding="utf-8") if l.strip()}
new = sorted({n for x in P["layers"]["endreview"]["list"] for n in x["ids_new"]}); print("distinct new:", new); print("not in addendum_4:", [n for n in new if n not in A4])
