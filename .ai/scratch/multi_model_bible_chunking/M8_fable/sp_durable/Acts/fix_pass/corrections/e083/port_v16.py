"""port_v16: from the v8 record-check tools of Acts, the v9 set for reader K35 (packet_v10, part 37: M8-Acts-083, Acts 15:36-41): brief template v9 (the entries written by the newer
version are named from the record itself), brief builder v9, landing tool v9. Every change is an exact text found once. usage (from SP): port_v16.py TOOLSDIR OUTDIR DISPUTES"""
import hashlib, json, sys
from pathlib import Path
T, O = Path(sys.argv[1]), Path(sys.argv[2]); D = {e["decision_id"]: e for e in json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))["entries"]}
rd = lambda n: (T / n).read_bytes().decode("utf-8"); dg = lambda n: hashlib.sha256((T / n).read_bytes()).hexdigest()  # noqa: E731
def sub(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:80]); return s.replace(a, b)
def put(n, s):
    assert "\r" not in s; (O / n).write_bytes(s.encode("utf-8")); print(n, hashlib.sha256(s.encode("utf-8")).hexdigest()[:12])
new = [k for k, e in D.items() if e["story_by"] != "claude-opus-5-5"]; print("written by the newer version:", {k: D[k]["story_by"] for k in new})
assert {D[k]["story_by"] for k in new} == {"claude-opus-5-6"} and new == ["M8-Acts-048", "M8-Acts-083", "M8-Acts-109", "M8-Acts-114"], new
names = lambda v: "the entries and stories of " + ", ".join(v[:-1]) + " and " + v[-1]  # noqa: E731
n = "BRIEF_RECORD_ACTS.v8.template.md"; t = sub(rd(n), names([k for k in new if k != "M8-Acts-083"]) + " were written later", names(new) + " were written later")
put("BRIEF_RECORD_ACTS.v9.template.md", "<!-- v9 (M8-Acts-083 named among the later entries; reader K35), made by port_v16.py from %s sha256 %s -->\n" % (n, dg(n)) + t)
n = "build_record_launch_acts_v8.py"; b = sub(rd(n), 'TEMPLATE = "BRIEF_RECORD_ACTS.v8.template.md"', 'TEMPLATE = "BRIEF_RECORD_ACTS.v9.template.md"')
b = sub(b, "usage: build_record_launch_acts_v8.py --reader K34 --packet review/record_check/packet_v9", "usage: build_record_launch_acts_v9.py --reader K35 --packet review/record_check/packet_v10")
put("build_record_launch_acts_v9.py", "# v9 (brief template v9, reader K35), made by port_v16.py from %s sha256 %s\n" % (n, dg(n)) + b)
n = "land_record_acts_v8.py"; a = '"packet_v9" if K == "K34"'
put("land_record_acts_v9.py", "# v9: packet_v10 for reader K35 (part 37: M8-Acts-083). Made by port_v16.py from %s sha256 %s\n" % (n, dg(n)) + sub(rd(n), a, '"packet_v10" if K == "K35" else ' + a))
