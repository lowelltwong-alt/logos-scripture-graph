import sys, hashlib, importlib.util, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); m8 = SP.parent; ck = SP / "campaign/_launch_message_check.py"
sp = importlib.util.spec_from_file_location("lmc", ck); C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
P = (SP / "Rom/review/launch_message_DTF.txt").read_text(encoding="utf-8").split("\n\n")
a = "this lane tests whether someone new can find out, from the index alone, why the book was divided as it was; it changes no file and writes only in OUT"; assert P[0].count(a) == 1
P[0] = P[0].replace(a, "this lane checks nineteen small corrections to the record of the book against the Greek text; it changes no file of the book and writes only in OUT")
i = [k for k, x in enumerate(P) if x.startswith("AUTHORITY (")]; assert len(i) == 1; P[i[0]] = C.after_close_paragraph("Rom", m8, "BRIEF_TF7.md")
t = Path("BRIEF_TF7.md").read_bytes(); s = "\n\n".join(P)
s, k = re.subn(r"(?m)^BRIEF: .*$", lambda m: "BRIEF: %s\\BRIEF_TF7.md sha256 %s" % (r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\review", hashlib.sha256(t).hexdigest()), s); assert k == 1
s = s.replace("rom_close\\rom_close_DTF", "rom_close\\rom_confirm_TF7"); assert "DTF" not in s
Path("launch_message_TF7.txt").write_bytes(s.encode()); print("TF7", len(s), hashlib.sha256(s.encode()).hexdigest()[:12])
for w in ("fable", "opus", "haiku"): print(w, s.lower().count(w))
