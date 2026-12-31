"""items.json checks: byte checks that say NO, items with no witness, and items whose NOW is empty. usage: item_checks.py ITEMS"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8"); I = json.load(open(sys.argv[1], encoding="utf-8"))
print("byte NO:", [(x["id"], x["decision"], w[:90]) for x in I for w in x["witness"] if "byte for byte in NOW: NO" in w])
print("no witness:", [(x["id"], x["decision"], x["where"]) for x in I if not x["witness"]])
print("empty now:", [(x["id"], x["decision"], x["where"]) for x in I if not x["now"].strip()])
for x in I:
    if x["where"] == "WEBHEAD-01": print(x["witness"][0][:200])
