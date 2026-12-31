import re
import sys
sys.stdout.reconfigure(encoding="utf-8")
t = open(sys.argv[1], encoding="utf-8").read()
ch = None
NOTE = re.compile(r"\\f .*?\\f\*", re.S)
want = set(sys.argv[2:])
for line in t.splitlines():
    m = re.match(r"\\c\s+(\d+)", line)
    if m:
        ch = m.group(1)
    mv = re.match(r"\\v\s+(\d+)", line)
    if mv and ch and "%s:%s" % (ch, mv.group(1)) in want:
        for f in NOTE.findall(line):
            print(ch + ":" + mv.group(1), re.sub(r"\\\+?w ([^|\\]*)(?:\|[^\\]*)?\\\+?w\*", r"\1", f)[:400])
