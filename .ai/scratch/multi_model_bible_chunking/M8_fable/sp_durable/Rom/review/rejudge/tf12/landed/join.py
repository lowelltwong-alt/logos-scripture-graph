import json, hashlib
P = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/review/rejudge/tf12/packets/"
want = {
 "TF12_A_witness.md": "871772a18108acfdbea9a93a300b42f31c5fa1a13436ec5eccf0973d26895abd",
 "TF12_A_records.md": "50e1631ff34f16bec9900cad58dead9cfba434e9e1c42585cbfa919c37522563",
 "TF12_B_witness.md": "07a9ba0f870566371d4149da833b0a81b8d57c367455ac47ab386f7f4c2bc82b",
 "TF12_B_records.md": "3c5d23a5caba0a2ba133313a6bdc43ff89a982c953d616bc3a0bf6314dd94306",
 "TF12_C_witness.md": "26909ec4660fda1c8fd61cd8ad8bd71c5d97a93474364420b15626b95bb4e04a",
 "TF12_C_records.md": "70bf41db8279403c4736a63ad897f74e7691f3de18347cf0ebedefd13644fc47",
 "TF12_D_witness.md": "231fc598213a1350cf4614ab9c1f3922b6a31501301c68fec4a68613badcb597",
 "TF12_D_records.md": "8e79acc5a02fda00a71fc57f8c981b0e950c2e5cc28f967b4f05bfc63558c3c8",
}
inputs = []
for name, h in want.items():
    with open(P + name, "rb") as f:
        inputs.append({"file": name, "sha256_matched": hashlib.sha256(f.read()).hexdigest() == h})
changes = []
for part in "ABCD":
    with open("part_%s.json" % part, encoding="utf-8") as f:
        changes += json.load(f)["changes"]
assert [c["c"] for c in changes] == ["D%03d" % i for i in range(58, 74)]
assert all(len(c["evidence"].split()) <= 50 for c in changes)
assert [c["c"] for c in changes if c["verdict"] != "confirm"] == ["D070"]
out = {
 "inputs_verified": inputs,
 "changes": changes,
 "defects": [{
   "c": "D070",
   "what_is_wrong": "The new still_open text says record checks KR5 and KR6 'asked for changes, which are made here', but the change KR6 asked for is not made: the label calling 11:21 a close still stands. The next sentence says so, so the two sentences disagree.",
   "evidence": "fix.json SOURCE line: 'KR6 named one more false statement, in the notes of W6-009. It is not changed here'; it goes to the end review as ROM-FE-LATE-46.",
   "smallest_repair": "Replace 'and asked for changes, which are made here.' with 'and asked for changes, which are made here except one, named next.'"
 }],
 "for_the_end_review": [
   "D060: the added sentence on what is still open repeats nearly word for word the story's earlier sentence on the accent in 2:16 (wording only).",
   "D070 field: it speaks of the question of 11:24; RP ends 11:24 with a question mark, SBLGNT with a full stop (witness lines, part C)."
 ],
 "not_read_whole": []
}
with open("confirm_tf12.json", "w", encoding="utf-8", newline="") as f:
    f.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(sum(i["sha256_matched"] for i in inputs), len(changes))
