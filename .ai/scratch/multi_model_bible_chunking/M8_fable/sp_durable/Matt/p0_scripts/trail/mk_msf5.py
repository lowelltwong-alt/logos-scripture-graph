"""Make mk_story_files.v5.py from v3: CORRECTIONS may be several files joined by commas; each file that corrected the entry adds v3's own clause ("; N sentence(s) corrected afterwards in decision_trail/stories/<file>"), so entries one file corrected read as before.
usage: mk_msf5.py V3.py V5.py (create-only)"""
import sys
t = open(sys.argv[1], encoding="utf-8").read()
def rep(old, new):
    global t; assert t.count(old) == 1, (t.count(old), old[:60]); t = t.replace(old, new)
rep('C = json.load(open(sys.argv[4], encoding="utf-8"))["corrections"]', 'CF = [(Path(p).name, json.load(open(p, encoding="utf-8"))["corrections"]) for p in sys.argv[4].split(",")]')
rep('n = sum(x["decision"] == k[-3:] for x in C)', 'ns = [(nm, sum(x["decision"] == k[-3:] for x in C)) for nm, C in CF]')
rep('''        if n: by += "; %d sentence%s corrected afterwards in decision_trail/stories/%s" % (n, "s" if n > 1 else "", Path(sys.argv[4]).name)''',
    '''        for nm, n in ns:
            if n: by += "; %d sentence%s corrected afterwards in decision_trail/stories/%s" % (n, "s" if n > 1 else "", nm)''')
rep('usage: mk_story_files.v3.py STORIES_DIR CORRECTED.json RECEIPTS.jsonl CORRECTIONS.json OUTDIR', 'v5 (from v3 by mk_msf5.py): CORRECTIONS may be several files joined by commas, each named in v3\'s own clause.\nusage: mk_story_files.v5.py STORIES_DIR CORRECTED.json RECEIPTS.jsonl CORRECTIONS.json[,MORE.json] OUTDIR')
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(t); print("ok")
