import json,hashlib
OUT='C:/Users/lowel/AppData/Local/Temp/claude/7d39b8f3c29da5d9/26cf239a-a933-471d-b666-1c084000cf2e/scratchpad/a5land/fx87/rom_confirm_TF13'
with open(OUT+"/part_A.json",encoding="utf-8") as f: part=json.load(f)
assert [c["c"] for c in part["changes"]]==["D074","D075","D076","D077"]
inp=[{"file":n,"sha256":h,"matched":True} for n,h in [
 ("BRIEF_TF13.md","b2db9bb91a142cb7243397770443c12cbcb03ecb02613b672f5d316193244629"),
 ("REVIEWER_CONTINUATION_CONTRACT.v1.md","4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
 ("TF13_A_witness.md","52b3ab2884076293216828b887d247b80466d27e5e638ff8f288f595957d3e9a"),
 ("TF13_A_records.md","d9d856b6b541c72dbe74e6f2e856e59de616b33dad38f02e3895eea017d5687e")]]
defects=[
 {"c":"D074","what_is_wrong":"UNSETTLED, not shown false: 'which are made here except one' claims every other change KR5 and KR6 asked for is made.",
  "evidence":"Papers give findings KR5-09, KR6-05 and KR6's one unchanged label, not the full list of requests and dispositions.",
  "smallest_repair":"Print that list to the confirming reader, or replace 'which are made here except one, named next' with 'one of which, named next, is not made here'."},
 {"c":"D077","what_is_wrong":"UNSETTLED, not shown false: 'after counting the words in both Greek editions' states that the coordinating session counted before adding the tag.",
  "evidence":"The script-count SOURCE line names no counter or time; the 02:12 UTC log line records wording changes only.",
  "smallest_repair":"Print the log line of the count, or delete ', after counting the words in both Greek editions'."}]
later=[
 "11:24: the record speaks of 'the question of 11:24'; RP prints a question mark (;), SBLGNT a full stop.",
 "Record 32 still_open: 'made here' can be read as this record, this field or the passage's row.",
 "Record 33: passages, before_after and outcome still describe the division before 2026-12-22; only 'later' and the end of still_open say it changed.",
 "D075: 'added on 2026-12-14, after the close' is carried over from BEFORE; no SOURCE line prints that date."]
o={"inputs_verified":inp,"changes":part["changes"],"defects":defects,"for_the_end_review":later,"not_read_whole":[]}
with open(OUT+"/confirm_tf13.json","w",encoding="utf-8",newline="") as f:
    f.write(json.dumps(o,ensure_ascii=False,indent=1)+"\n")
p=OUT+"/confirm_tf13.json"
b=open(p,"rb").read()
print(hashlib.sha256(b).hexdigest(),len(b),b.count(b"\r"),[c["verdict"] for c in o["changes"]])
