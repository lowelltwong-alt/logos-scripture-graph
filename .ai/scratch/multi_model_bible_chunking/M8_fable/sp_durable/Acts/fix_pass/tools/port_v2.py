"""R209: make the v2 packet builder, brief template and launch builder from the installed v1 files by exact substitutions, each found exactly once.
  packet:  --only-parts LIST (e.g. 1,14-35) keeps those parts, balanced by characters over --readers shares; --first-reader N names them K<N>...
  template: a list of parts instead of a range; a part's reasons file is read in a call of its own and its records file only after its G file is saved;
           seam words copied in the reasons file's small letters; fixes are applied word for word as the reader writes them (R208).
  builder: fills PART_LIST, G_LIST and E_LIST; the share line names the parts.
usage (from SP): port_v2.py OUTDIR"""
import hashlib, sys
from pathlib import Path
out = Path(sys.argv[1]); T = Path("Acts/fix_pass/tools"); sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
def port(src, dst, subs, head):
    s = (T / src).read_text(encoding="utf-8")
    for old, new in subs:
        n = s.count(old); assert n == 1, (src, n, old[:90]); s = s.replace(old, new)
    s = head % sha(T / src) + s; assert "\r" not in s; (out / dst).write_bytes(s.encode("utf-8")); print(dst, len(s), hashlib.sha256(s.encode("utf-8")).hexdigest()[:12])
port("mk_record_packet_acts.py", "mk_record_packet_acts_v2.py", [
  ('ap.add_argument("--readers", type=int, required=True); a = ap.parse_args()',
   'ap.add_argument("--readers", type=int, required=True); ap.add_argument("--only-parts", required=True); ap.add_argument("--first-reader", type=int, required=True); a = ap.parse_args()\n'
   'ONLY = {n for x in a.only_parts.split(",") for n in (range(int(x.split("-")[0]), int(x.split("-")[1]) + 1) if "-" in x else [int(x)])}'),
  ('tot = sum(size[f] for p in parts for f in p["files"]); lanes, cur, acc = [], [], 0',
   'assert ONLY <= {p["part"] for p in parts}, sorted(ONLY - {p["part"] for p in parts}); parts = [p for p in parts if p["part"] in ONLY]\n'
   'tot = sum(size[f] for p in parts for f in p["files"]); lanes, cur, acc = [], [], 0'),
  ('for p in parts:\n    s = sum(size[f] for f in p["files"])\n    if cur and acc + s / 2 > tot * (len(lanes) + 1) / a.readers and len(lanes) < a.readers - 1: lanes.append(cur); cur = []\n    cur.append(p); acc += s\nlanes.append(cur)',
   '# R209: shares of about equal size. Parts need not be consecutive (each share reads its parts in order); every share counts Q_marks.md, and\n'
   '# Q_last.md is one more item (0). Largest first onto the lightest share, then moves and swaps that lower the heaviest share, until none does.\n'
   'R = a.readers; items = [(sum(size[f] for f in p["files"]), p["part"]) for p in parts] + [(size["Q_last.md"], 0)]; bins = [[] for _ in range(R)]; load = [size["Q_marks.md"]] * R\n'
   'for s, k in sorted(items, key=lambda t: (-t[0], t[1])):\n'
   '    j = min(range(R), key=lambda b: (load[b], b)); bins[j].append((s, k)); load[j] += s\n'
   'def better():\n'
   '    hi = max(range(R), key=lambda b: (load[b], -b))\n'
   '    for x in sorted(bins[hi]):\n'
   '        for b in range(R):\n'
   '            for y in ([None] + sorted(bins[b])) if b != hi else []:\n'
   '                d = x[0] - (y[0] if y else 0)\n'
   '                if d > 0 and load[b] + d < load[hi]:\n'
   '                    bins[hi].remove(x); bins[b].append(x); load[hi] -= d; load[b] += d\n'
   '                    if y: bins[b].remove(y); bins[hi].append(y)\n'
   '                    return True\n'
   '    return False\n'
   'while better(): pass\n'
   'byp = {p["part"]: p for p in parts}; ob = sorted(range(R), key=lambda b: min(k or 999 for _, k in bins[b]))\n'
   'lanes = [[byp[k] for _, k in sorted(bins[b], key=lambda t: t[1]) if k] for b in ob]; lastq = [any(k == 0 for _, k in bins[b]) for b in ob]'),
  ('end = i == len(lanes);', 'end = lastq[i - 1];'),
  ('d = {**base, "reader": "K%d" % i,','d = {**base, "reader": "K%d" % (i + a.first_reader - 1),'),
  ('put("todo_K%d.json" % i,', 'put("todo_K%d.json" % (i + a.first_reader - 1),'),
  ('print("K%d" % i, "parts %d-%d" % (pp[0]["part"], pp[-1]["part"])', 'print("K%d" % (i + a.first_reader - 1), "parts %s" % ",".join("%02d" % p["part"] for p in pp)'),
 ], '# v2 (R209), made by port_v2.py from mk_record_packet_acts.py sha256 %s\n')
SEAM = ("Copy every seam word from the reasons file letter for letter, in its small letters, a name too: the assembler refuses a capital the file does not "
        "print, and a G file may not be changed after it is saved.\n\n")
port("BRIEF_RECORD_ACTS.template.md", "BRIEF_RECORD_ACTS.v2.template.md", [
  ("**Then work through your {{N_PARTS}} parts, {{FIRST}} to {{LAST}}, in order.", "**Then work through your {{N_PARTS}} parts, {{PART_LIST}}, in that order."),
  ("Read `Q{{FIRST}}_reasons.md` whole, and do not open its records file yet.",
   "Read the part's reasons file (`Q{{FIRST}}_reasons.md` for part {{FIRST}}) whole, in a tool call of its own: never open its records file in the same batch of calls, and not at all until the part's G file is saved."),
  ("Save `{{OUT}}\\G{{FIRST}}.json` before you go on,", "Save the part's G file (`{{OUT}}\\G{{FIRST}}.json` for part {{FIRST}}) before you go on,"),
  ("Only now read `Q{{FIRST}}_records.md` whole.", "Only now read the part's records file (`Q{{FIRST}}_records.md` for part {{FIRST}}) whole."),
  ("Then save `{{OUT}}\\E{{FIRST}}.json`, and only then open the next part.", "Then save the part's E file (`{{OUT}}\\E{{FIRST}}.json` for part {{FIRST}}), and only then open the next part."),
  ("`{{OUT}}\\G{{FIRST}}.json` to `{{OUT}}\\G{{LAST}}.json`, one entry", "One G file in `{{OUT}}` for each of your parts ({{G_LIST}}), one entry"),
  ('"seam_words": ["<words at the edge you judged by, exactly as printed>"]', '"seam_words": ["<words at the edge you judged by, copied from the reasons file in its small letters>"]'),
  ("```\n\n`{{OUT}}\\E{{FIRST}}.json` to `{{OUT}}\\E{{LAST}}.json`, one `records` entry for each passage that has an entry, and every fault as a finding:",
   "```\n\n" + SEAM + "One E file in `{{OUT}}` for each of your parts ({{E_LIST}}), one `records` entry for each passage that has an entry, and every fault as a finding. "
   "Each fix gives `old`, the words exactly as they stand (empty to add), and `new`, the words to put there: the record is corrected with your `new` words, word for word, so write them as they should stand:"),
 ], "<!-- v2 (R209), made by port_v2.py from BRIEF_RECORD_ACTS.template.md sha256 %s -->\n")
port("build_record_launch_acts.py", "build_record_launch_acts_v2.py", [
  ('usage: build_record_launch_acts.py --reader K1..K9 --packet REL', 'usage: build_record_launch_acts_v2.py --reader K4..K8 --packet review/record_check/packet_v2'),
  ('TEMPLATE = "BRIEF_RECORD_ACTS.template.md"', 'TEMPLATE = "BRIEF_RECORD_ACTS.v2.template.md"'),
  ('SHARE = "**Your share.** The record is read by %d fresh readers. You are %s, with parts %02d to %02d: %d hard decisions%s. Do not open any other part.\\n\\n" % (T["readers"], K, p1, p2, n_dec, " and %d others" % len(T["sample"]) if T["sample"] else "")',
   'PL = ", ".join("%02d" % p["part"] for p in T["parts"])\n'
   'SHARE = "**Your share.** The record is read by fresh readers, each with a share of about equal size. You are %s, with parts %s: %d hard decisions%s. Do not open any other part.\\n\\n" % (K, PL, n_dec, " and %d others" % len(T["sample"]) if T["sample"] else "")'),
  ('"{{LAST}}": "%02d" % p2,', '"{{PART_LIST}}": PL, "{{G_LIST}}": ", ".join("`G%02d.json`" % p["part"] for p in T["parts"]), "{{E_LIST}}": ", ".join("`E%02d.json`" % p["part"] for p in T["parts"]),'),
 ], "# v2 (R209), made by port_v2.py from build_record_launch_acts.py sha256 %s\n")
