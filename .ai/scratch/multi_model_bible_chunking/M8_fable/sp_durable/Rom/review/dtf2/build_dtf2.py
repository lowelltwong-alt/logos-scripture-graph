"""Build BRIEF_DTF2.md and launch_message_DTF2.txt from the DTF ones (scratch only; install is separate)."""
import hashlib, importlib.util, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); m8 = SP.parent; sha = lambda p: hashlib.sha256((SP / p).read_bytes()).hexdigest()
sp = importlib.util.spec_from_file_location("lmc", SP / "campaign/_launch_message_check.py"); C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
b = (SP / "Rom/review/BRIEF_DTF.md").read_text(encoding="utf-8")
def rep(s, a, n, k=1):
    assert s.count(a) == k, (a[:60], s.count(a)); return s.replace(a, n)
b = rep(b, "# DTF: THE FIND TEST (M8_fable, Romans close kit)", "# DTF2: THE FIND TEST, REPEATED ON THE REBUILT INDEX (M8_fable, Romans)\n\nLANE-MODEL: claude-sonnet-5-5")
b = rep(b, "You are lane DTF of the Romans close.", "You are lane DTF2 of Romans, after its close.")
b = rep(b, "Attempt `rom_decision_trail_find_test_a1`, execution `rom_decision_trail_find_test_a1#e1`. You run on claude-opus-5-5 (OW-25).", "Attempt `rom_decision_trail_find_test2_a1`, execution `rom_decision_trail_find_test2_a1#e1`. You run on claude-sonnet-5-5, as a reader only.")
b = b.replace("rom_close\\rom_close_DTF", "rom_close\\rom_close_DTF2")
b = rep(b, "AFTER-CLOSE SCOPE: the decision record of Romans only. No passage, row, close record or shared file changes.", "AFTER-CLOSE SCOPE: a find test only. This lane changes no passage, row, close record or shared file.")
b = rep(b, "Every lane of this book ran on one provider's model family (claude-opus-5-5 and\n  claude-fable-5-2), so", "Every lane of this book ran on one provider's model family (claude-opus-5-5,\n  claude-fable-5-2 and claude-sonnet-5-5), so")
b = rep(b, "`find_test_DTF.json`, and `DTF_result.json`", "`find_test_DTF2.json`, and `DTF2_result.json`")
b = rep(b, "`find_test_DTF.json` is one object", "`find_test_DTF2.json` is one object")
b = rep(b, "rom_close_DTF2\\DTF_result.json", "rom_close_DTF2\\DTF2_result.json")
b = rep(b, "Run it with\n`--help` first; that is not counted.", "Run it with\n`--help` first; that is not counted. The words the tool prints that are this project's own (lane names, tier words and the like) are explained in its glossary, pinned below; reading the glossary is not counted either.")
P = [("Rom/decision_trail/index/README.md", "read whole, if you like. How to ask the index."), ("Rom/decision_trail/index/decision_index_Rom.v1.jsonl", "asked through the tool only. The index: one line for each passage."),
     ("campaign/decision_index/show_decision.py", "run it; its --help is enough. The tool that asks the index."), ("campaign/decision_index/GLOSSARY.v1.md", "read whole, if you like. The project's own words, as the tool prints them.")]
i = b.index("## PINNED INPUTS"); j = b.index("## Budget")
tab = "## PINNED INPUTS\n\n| File | sha256 |\n|---|---|\n" + "".join("| `SP\\%s` | `%s` |\n" % (p.replace("/", "\\"), sha(p)) for p, _ in P) + "\nHow you may use each input:\n\n" + "".join("- `SP\\%s`: %s\n" % (p.replace("/", "\\"), u) for p, u in P) + "\n"
b = b[:i] + tab + b[j:]
assert "DTF_" not in b and "rom_close_DTF\\" not in b and "opus" not in b.split("## GOVERNANCE")[0].lower(), "leftover"
Path("BRIEF_DTF2.md").write_bytes(b.encode()); bs = hashlib.sha256(b.encode()).hexdigest(); print("brief", len(b), bs[:12])
P2 = (SP / "Rom/review/launch_message_DTF.txt").read_text(encoding="utf-8").split("\n\n")
k = [n for n, x in enumerate(P2) if x.startswith("AUTHORITY (")]; assert len(k) == 1; P2[k[0]] = C.after_close_paragraph("Rom", m8, "BRIEF_DTF2.md")
s = "\n\n".join(P2)
s, n = re.subn(r"(?m)^BRIEF: .*$", lambda m: "BRIEF: %s\\BRIEF_DTF2.md sha256 %s" % (str(SP / "Rom/review"), bs), s); assert n == 1
s = s.replace("rom_close\\rom_close_DTF", "rom_close\\rom_close_DTF2"); s = re.sub(r"\bDTF\b", "DTF2", s)
Path("launch_message_DTF2.txt").write_bytes(s.encode()); print("msg", len(s), hashlib.sha256(s.encode()).hexdigest()[:12]); print("words", {w: s.lower().count(w) for w in ("fable", "opus", "sonnet", "dtf2", "dtf ")})
