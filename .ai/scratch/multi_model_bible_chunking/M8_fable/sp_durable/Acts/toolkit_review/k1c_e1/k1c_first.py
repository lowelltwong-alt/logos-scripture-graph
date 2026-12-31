"""Summarise K1's first-pass numbers (pinned k1_numbers.json, read-only) and TOOLKIT.md size."""
import json, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
K = os.path.join(SP, "Acts", "toolkit_review", "k1_e1")
TKP = os.path.join(SP, "Acts", "tools", "TOOLKIT.md")
b = open(TKP, "rb").read()
t = b.decode("utf-8").split("\n")
print("TOOLKIT bytes", len(b), "lines", len(t), "crlf", b.count(b"\r\n"))
# line lengths per 40-line block (to size reads)
for a in range(0, len(t), 40):
    print("block %d-%d chars %d" % (a + 1, min(a + 40, len(t)), sum(len(x) + 1 for x in t[a:a + 40])))
d = json.load(open(os.path.join(K, "k1_numbers.json"), encoding="utf-8"))
print("SUMMARY", json.dumps(d["summary"]))
for r in d["numbers"]:
    if r["class"] != "acts_measured" or r.get("mismatch"):
        print("L%d %s [%s%s] %s" % (r["line"], r["value"], r["class"], "/MISMATCH" if r.get("mismatch") else "", r["text"][:70]))
