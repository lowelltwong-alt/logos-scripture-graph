import sys
s=open("Acts/fix_pass/corrections/gen_worker_runs_v2.py",encoding="utf-8",newline="").read(); assert "\r" not in s
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
sub("Version 2 adds the roles of the record readers and of the find test; nothing else differs from gen_worker_runs.py.","Version 2 adds the roles of the record readers and of the find test; version 3 those of the prose readers and of the outside wording check. Nothing else\ndiffers from gen_worker_runs.py.")
sub('        (r"FIND_(FT?','        (r"PROSE_(V\\d+)(_e\\d+)?$", "prose reader of the decision record, share %s: reads the finished sentences after the corrections; grades nothing"),\n        (r"EDIT_(E\\d+)(_e\\d+)?$", "outside wording check %s: reads only the texts changed after the prose readers; grades nothing"),\n        (r"FIND_(FT?')
open(sys.argv[1],"w",encoding="utf-8",newline="\n").write(s)
