"""Port four of Mark's reader tools to Luke: mk_reader_packets, mk_reader_words, word_lookup, check_extract. Create-only.
The book's name is replaced wherever no letter touches it (Mark, Mark_rp, plan_Mark) and as a file prefix (mark_ -> luke_); nothing quoted from the owner stands in
these files. mk_reader_words also moves to Luke's corrected extract tool, v2. Every other difference is refused.
usage: port_reader_kit.py"""
import hashlib, json, re
from pathlib import Path
H = Path(__file__).resolve().parent; M = H.parents[1] / "Mark/review"; sha = lambda b: hashlib.sha256(b).hexdigest()
V2 = H.parent / "reader_extract/make_reader_extract.v2.py"; rep = []
for n in ("mk_reader_packets", "mk_reader_words", "word_lookup", "check_extract"):
    b = (M / (n + ".py")).read_bytes(); t = b.decode("utf-8")
    t, k1 = re.subn(r"(?<![A-Za-z])Mark(?![A-Za-z])", "Luke", t); t, k2 = re.subn(r"\bmark_(?=lib|words|lemmas|reader)", "luke_", t); k3 = 0
    if n == "mk_reader_words":
        t, k3 = re.subn(r"make_reader_extract\.py", "make_reader_extract.v2.py", t)
        t, k4 = re.subn(r'TOOL_SHA = "[0-9a-f]{64}"', 'TOOL_SHA = "%s"' % sha(V2.read_bytes()), t); assert k3 == 3 and k4 == 1, (k3, k4)
    left = [x for x in re.findall(r"\w*[Mm]ark\w*", t) if x not in ("mark", "marks", "Marks", "marked", "Marked")]
    assert not left, (n, left)
    with open(H / (n + ".py"), "xb") as fh: fh.write(t.encode("utf-8"))
    rep.append({"tool": n, "from_sha256": sha(b), "to_sha256": sha(t.encode("utf-8")), "names": k1, "prefixes": k2, "tool_name": k3})
print("\n".join(json.dumps(x) for x in rep))
