"""gen_disputes.v_k13.py from gen_disputes.v_k12.py: story_by keeps the story writer's whole line (model, agent, run) instead of the part before its
first comma, which dropped the model (check T5 'the story names no model or no date' on all 190; K61's front fault). usage: mk_gen_disputes_vk13.py V_K12 OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8"); old = '"story_by": h["by"].split(",")[0],'; new = '"story_by": h["by"],'
assert t.count(old) == 1; t = t.replace(old, new); t = t.replace('"""Matthew\'s disputes record.', '"""v_k13 (mk_gen_disputes_vk13.py): story_by keeps the writer\'s whole line. Matthew\'s disputes record.', 1)
assert "v_k13" in t; Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
