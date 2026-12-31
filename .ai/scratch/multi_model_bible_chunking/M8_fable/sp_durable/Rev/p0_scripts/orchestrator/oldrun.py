import runpy, sys
from pathlib import Path
C = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign"); sys.path.insert(0, str(C)); sys.dont_write_bytecode = True
f = C / "_launch_message_check.py"; src = (C / "_launch_message_check.py.pre_a5a5ae5cbfe6").read_text(encoding="utf-8")
sys.argv = [str(f), "--book", "Rev", "--message", str(C.parent / "Rev/review/launch_message_PB_W6.txt"), "--lane-model", "claude-fable-5-2"]
exec(compile(src, str(f), "exec"), {"__name__": "__main__", "__file__": str(f)})
