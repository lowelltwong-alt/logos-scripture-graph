"""fc_not_on_a_mark entries other than true. usage: disp_nm.py DISP.json"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
for z in json.load(open(sys.argv[1], encoding="utf-8"))["fc_not_on_a_mark"]:
    if z["verdict"] != "true": print(z["item"], z["decision"], z["verdict"], "|", "; ".join(z["follow_up"])[:160])
