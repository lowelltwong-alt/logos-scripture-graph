import hashlib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
P = [(SP + r"\Rev\review\coverage\S2_PBRW2_Q1_first_ruling.md", "b8068f927d9e2b2a3542be55c14f66dd7062791c8d91e4cfe773e047475f1ff7"),
     (SP + r"\Rev\review\coverage\S2_PBRW2_Q2_accepted.md", "7713abb70594d013182de5901a247f0440b042b6305c9dca54429857e8620803"),
     (SP + r"\Rev\review\landed\ruling_PB_W2.json", "4fff589946f71212f875b57e2cdcbefdda485dd95700fc6f3b94e7e7a4697329"),
     (SP + r"\Rev\review\accepted\W2_rows.jsonl", "13fd545c90aef94ab00b895e1b5075fb79578d8ea4afc7a54cf5b67695f57810"),
     (r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW2\ruling_PBRW2.json", "0cd7798fe40faae92f689b8ec3808fb362d3ee5c9f6a06be7ff44370b862389b")]
for p, w in P:
    b = open(p, "rb").read()
    print(p.rsplit("\\", 1)[1], hashlib.sha256(b).hexdigest() == w, len(b), "maxline", max(len(x) for x in b.decode("utf-8").split("\n")))
