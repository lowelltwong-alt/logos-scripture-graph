import json, re, sys, collections
from pathlib import Path
j = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); P = ".ai/scratch/multi_model_bible_chunking/M8_fable/"; T = [x["path"][len(P):] for x in j["tree"] if x["path"].startswith(P) and x["type"] == "blob"]
print("tree", j["sha"][:12], "truncated", j["truncated"], "M8 files", len(T))
done = sorted(t.split("/")[1][:-16] for t in T if re.match(r"receipts/[^/]+_completion\.json$", t)); print("completion receipts", len(done), done)
sr = sorted({t.split("/")[1] for t in T if t.startswith("sp_durable/") and "/scholar_record/" in t}); print("books with a scholar_record folder", sr)
print("batch-level candidates", [t for t in T if re.search(r"batch|transparen|scholar|register|atlas|audit", t, re.I) and not re.match(r"sp_durable/(1Cor|Dan|Ezek|John|Lam|Jer|Isa|Song|Eccl|Prov|Job|Ps|Rev|Rom)/", t) and not re.match(r"(sp_durable/campaign/(hardness|capture)|prompts|receipts/prompt)", t)][:30])
