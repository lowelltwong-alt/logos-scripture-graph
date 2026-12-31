"""What the judge is shown before its own division, searched for any pointer to a disputed place. Every source is searched for ANY verse address, so for more than the disputed ones, and for words that would name
a place, a rule or a side. J1's own verse lines and headings are Bible text and are left out; its passage ranges are listed. usage: pointer_search.py SP_MATT WORDS_DIR OUT.json"""
import json, re, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); M = Path(sys.argv[1]); SP = M.parent; M8 = SP.parent; rd = lambda p: p.read_text(encoding="utf-8")
man = json.loads(rd(M / "review/judge/files.json")); led = rd(M8 / "ERROR_PATTERN_LEDGER.v1.md").split("\n"); J1 = rd(M / "review/judge/J1_text.md").split("\n")
rules = subprocess.run([sys.executable, "-B", str(M / "review/word_lookup.py"), sys.argv[2], "rules"], capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL).stdout
src = {"launch message": rd(M / "review/launch_message_JUDGE.txt"), "BRIEF_JUDGE.md": rd(M / "review/BRIEF_JUDGE.md"), "J1_text.md, all but verses and headings": "\n".join(l for l in J1 if not re.match(r"## \d+:\d+$|(RP|SBL|WEB): |# Passage", l)),
 "method v9, lines 171-210": "\n".join(rd(M8 / "BIBLE_CHUNKING_METHOD.v9.md").split("\n")[170:210]), "continuation contract": rd(SP / "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md"), "ledger lines 3412-3434": "\n".join(led[3411:3434]), "ledger lines 4872-4895": "\n".join(led[4871:4895]), "word lookup, rules": rules, "judge_check.py (run, not opened)": rd(M / "review/judge/judge_check.py"), "what the first step prints": '{"step": "first", "pass": true, "passages": 12, "seams": 0, "unsure": 0}'}
ADDR = re.compile(r"\b\d{1,2}[:.]\d{1,2}\b(?!\d|Z|\.\d|:\d)"); NAMES = re.compile(r"\b(?:D1|C1|C7)\b|closing formula|had finished|formula_rule|genealog|exile|builders|welcome|Beelzebul|on the water|Caesarea|\bkeys\b|vineyard|Olive|householder|\bthief\b|virgins|sheep|goats|Sonnet|Opus|row \d{3}|M8-Matt-\d{3}|chapter \d", re.I); rep = {}
for n, t in src.items():
    a = [(m.group(), t[max(0, m.start() - 30):m.end() + 25].replace("\n", " ")) for m in ADDR.finditer(t)]; b = [(m.group(), t[max(0, m.start() - 30):m.end() + 30].replace("\n", " ")) for m in NAMES.finditer(t)]; rep[n] = {"characters": len(t), "addresses": a, "words": b}; print("%-42s %6d chars  addresses %d  words %d" % (n, len(t), len(a), len(b))); [print("      ", x) for x in a + b]
rep["passages shown"] = [l[2:] for l in J1 if l.startswith("# Passage")]; rep["places, for comparison"] = man["stretch"]
Path(sys.argv[3]).write_bytes((json.dumps(rep, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
