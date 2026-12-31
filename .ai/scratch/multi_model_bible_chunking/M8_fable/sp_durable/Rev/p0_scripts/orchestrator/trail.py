import json
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev/review/landed")
R = json.loads((SP / "ruling_PB_W5.json").read_text(encoding="utf-8"))
print(list(R["rulings"][0])); print(json.dumps(R["layer_rulings"][0], ensure_ascii=False)[:700]); print(json.dumps(R["end_review"][0], ensure_ascii=False)[:900])
