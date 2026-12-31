import json, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); st = json.load(open("stories.v0.json", encoding="utf-8")); es = json.load(open("disputes_draft.json", encoding="utf-8"))["entries"]
import sys; sys.path.insert(0, str(SP / "campaign/decision_index")); sys.dont_write_bytecode = True
import check_minimum_trail as CT
web = CT.load_text(SP / "Rev/Rev_web_clean.txt", "Rev")
n = lambda t: re.sub(r"[^\w' ]", "", t.replace("’", "'").lower()); print("web verses", len(web))
sp = {e["spans"][0] for e in es}; print("stories with no entry", [k for k in st if k not in {s for e in es for s in e["spans"]}])
print("entries still without a story", [e["decision_id"] for e in es if not any(s in st for s in e["spans"]) and not re.match("W(9|10)-", e["decision_id"])])
for k, v in st.items():
    t = v["story"]; c = len(re.findall(r"[.!?][\"”]?(?=\s|$)", t)); a, b = [tuple(map(int, x.split(".")[1:])) for x in k.split("-")]
    if not 4 <= c <= 8: print("LENGTH", k, c)
    if re.search(r"\bM8-|\b[PW]\d+-\d+|\bL[12]\w?\b|\b(EXTRACTED|MEASURED|INFERRED|REPORTED|ASSUMED|UNAVAILABLE)\b|\blane\b|pilcrow|\brow\b", t): print("LABEL", k, re.findall(r"\b[PW]\d+-\d+|\blane\b|pilcrow|\brow\b|\b[A-Z]{6,}\b", t))
    near = " ".join(n(web.get((ch, vs), "")) for ch in range(a[0] - 1, b[0] + 2) for vs in range(1, 30) if (a[0], a[1] - 4) <= (ch, vs) <= (b[0], b[1] + 6))
    for q in re.findall(r"[\"“]([^\"”]+)[\"”]", t):
        if n(q).strip() not in near: print("QUOTE", k, repr(q))
