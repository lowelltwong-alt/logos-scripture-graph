"""The three landing scripts of confirm sitting 7, made from those of sitting 6 by exact replacements, each old text standing exactly as often as said. usage, from SP: mk_s7_landing.py S6_FOLDER OUTDIR"""
import sys
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2])
ED = {
 ("older_words_s6.py", "older_words_s7.py"): [
  ("093's strongest_rejected_alternative", "150's device_notes", 1), ("sitting 6", "sitting 7", 1), ("rows_fixed.b1 to b8", "rows_fixed.b1 to b9", 1), ("in force (b9)", "in force (b10)", 1), ("older_words_s6.py", "older_words_s7.py", 1),
  ("range(1, 9)", "range(1, 10)", 1), ("rows_fixed.b9.jsonl", "rows_fixed.b10.jsonl", 2),
  ('w = [ts for ts, n, a in calls if "check_FC_s" in a and n in ("Write", "Bash", "PowerShell")]; rep["deliverable_written_first_at"]', 'w = [ts for ts, n, a in calls if n == "SubagentHandback"]; rep["final_message_sent_at"]', 1), ('"deliverable_written_first_at", "accepted"', '"final_message_sent_at", "accepted"', 1)],
 ("mk_final_message_s6.py", "mk_final_message_s7.py"): [
  ('"""final_message_FC_s6.json: the reader\'s hand-back message, taken from its own transcript. usage: mk_final_message_s6.py TRANSCRIPT OUT"""', '"""final_message_FC_s7.json (the reader\'s hand-back message, taken from its own transcript) and fc_verdicts_FC_s7.json (the same object: in this sitting the final message was the verdict file, and no other was asked for).\nusage: mk_final_message_s7.py TRANSCRIPT OUTDIR"""', 1),
  ('d = json.loads(m[0]); open(sys.argv[2], "x", encoding="utf-8", newline="\\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\\n"); print(d["counts"], d["false"])', 'd = json.loads(m[0])\nfor n in ("final_message_FC_s7.json", "fc_verdicts_FC_s7.json"): open(sys.argv[2] + "/" + n, "x", encoding="utf-8", newline="\\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\\n")\nprint([(i["id"], i["verdict"]) for i in d["items"]], d["verdict"])', 1)],
 ("mk_outcome_s6.py", "mk_outcome_s7.py"): [
  ("FC sitting 6", "FC sitting 7", 1), ("mk_outcome_s6.py", "mk_outcome_s7.py", 1), ("_FC_s6.json", "_FC_s7.json", 3), ("confirm lane FC sitting 6, the one confirm read of fix batch 9 ruled in R265 and R269", "confirm lane FC sitting 7, the one confirm read of fix batch 10 ruled in R284", 1), ("readers/FC/s6/packet", "readers/FC/s7/packet", 1), ("fixconf/s6/older_words_s6.py", "fixconf/s7/older_words_s7.py", 1),
  (" The brief's budget of 4 calls was passed (7 by the reader's own count, among them one read of the continuation contract); the part was shown whole.", " Within the ruling's stop of 200,000 tokens. The reader noted that one witness line of our paper calls the word at 23:13 the third where it is the fourth counted from one; the row does not say it, and no verdict rests on it.", 1)]}
for (a, b), L in ED.items():
    s = (src / a).read_bytes().decode("utf-8")
    for old, new, n in sorted(L, key=lambda x: -len(x[0])):
        if s.count(old) != n: sys.exit("REFUSED: %s: stands %d times, not %d: %s" % (a, s.count(old), n, old[:70]))
        s = s.replace(old, new)
    if (out / b).exists(): sys.exit("REFUSED: there already: " + b)
    (out / b).write_bytes(s.encode("utf-8")); print("written", b, len(s))
