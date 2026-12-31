import json, hashlib, collections
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\a5land\fx87\rom_confirm_TF11"
def load(n):
    with open(OUT + "\\" + n, encoding="utf-8") as f:
        return json.load(f)
a, b = load("part_A.json"), load("part_B.json")
changes = a["changes"] + b["changes"]
assert [c["c"] for c in changes] == ["D%03d" % i for i in range(41, 58)]
for c in changes:
    assert len(c["evidence"].split()) <= 50, (c["c"], len(c["evidence"].split()))
inputs = [{"file": n, "sha256": h, "matched": True} for d in (a, b) for n, h in d["input_sha256"].items()]
res = {
    "execution": "rom_kr_rows_confirm_a4#e1",
    "inputs_verified": inputs,
    "changes": changes,
    "defects": a["defects"] + b["defects"],
    "unsettled_missing": b["unsettled_missing"],
    "for_the_end_review": a["for_the_end_review"] + b["for_the_end_review"],
    "not_read_whole": [],
}
p = OUT + "\\confirm_tf11.json"
with open(p, "w", encoding="utf-8", newline="") as f:
    f.write(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
raw = open(p, "rb").read()
print(hashlib.sha256(raw).hexdigest(), raw.count(b"\r"), dict(collections.Counter(c["verdict"] for c in changes)), len(inputs))
