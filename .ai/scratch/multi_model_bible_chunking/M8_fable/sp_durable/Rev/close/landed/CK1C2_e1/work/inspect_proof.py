import json, os, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
pr = json.load(open(os.path.join(SP, r"Rev\close\landed\CK1_e1\work\proof_results.json"), encoding="utf-8"))
c = pr["copied"]
print("to values", collections.Counter(x.get("to") for x in c))
print("top dirs", collections.Counter(x["path"].split("/")[0] for x in c))
print("non-sp paths", [x["path"] for x in c if x["path"].startswith("..") or not x["path"][0].isalnum()][:10])
print("copy_failed", pr.get("copy_failed"))
print("stubs", json.dumps(pr.get("stubs"), ensure_ascii=False)[:1500])
print("fixtures", json.dumps(pr.get("fixtures"), ensure_ascii=False)[:1200])
print("steps keys", list(pr.get("steps", {}).keys())[:40] if isinstance(pr.get("steps"), dict) else type(pr.get("steps")).__name__)
print("twice", json.dumps(pr.get("twice"), ensure_ascii=False)[:800])
