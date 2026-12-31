import collections, json, re
from pathlib import Path
M = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\book_chunks/Prov"); J = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
R = max((J(q) for q in M.glob("*.jsonl")), key=len); s = [r for r in R if len(re.findall(r"\w+", str(r["strongest_rejected_alternative"]))) < 12]
print(len(s), collections.Counter(str(r["confidence"]) for r in s)); print([str(r["strongest_rejected_alternative"])[:110] for r in s[:6]])
