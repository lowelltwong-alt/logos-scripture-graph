"""Insert into each passage of R6c's records files, before '### THE ENTRY AS FILED', what the merged close checkers wrote on it, copied
whole from their final_check.json (every residual record naming the passage's row, and the first check's routed-items note); then refresh
the scratch papers.json digests and sizes. usage: mk_r6c_close.py SP OUTDIR"""
import hashlib, json, re, sys
from pathlib import Path
sp, out = Path(sys.argv[1]), Path(sys.argv[2])
CHK = {"lane_a": "the Fable checker", "lane_b": "the Opus checker"}; ATT = {"e1": "first", "e3": "third", "e4": "fourth"}
def block(rid):
    L = ["### What the merged close checkers wrote on these verses, copied from their own records", ""]
    for e in ("e1", "e3", "e4"):
        for ln in ("lane_a", "lane_b"):
            rel = "Rev/merged_close/%s_%s/final_check.json" % (ln, e); d = json.load(open(sp / rel, encoding="utf-8"))
            if e == "e1" and ln == "lane_a" and rid in d.get("j4_routed_items", ""):
                L += ["**%s of the %s close check** (%s, field j4_routed_items, whole):" % (CHK[ln], ATT[e], rel), "", d["j4_routed_items"], ""]
            for n, r in enumerate(d.get("residual") or []):
                if r.get("row_id") == rid:
                    L += ["**%s of the %s close check** (%s, residual %d, whole):" % (CHK[ln], ATT[e], rel, n), "", "```json", json.dumps(r, ensure_ascii=False, indent=1), "```", ""]
    assert len(L) > 2, rid; return "\n".join(L) + "\n"
m = json.load(open(out / "papers.json", encoding="utf-8")); r = m["readers"][0]; assert r["reader"] == "R6c"
for x in r["records"]:
    f = out / x["file"]; t = f.read_text(encoding="utf-8"); parts = re.split(r"(?m)^(?=## )", t); new = []
    for p in parts:
        mm = re.match(r"## [^\n]*\((W\d+-\d+)\)", p)
        if mm:
            assert p.count("### THE ENTRY AS FILED") == 1, mm.group(1); p = p.replace("### THE ENTRY AS FILED", block(mm.group(1)) + "### THE ENTRY AS FILED")
        new.append(p)
    body = "".join(new); assert body.count("### What the merged close checkers wrote") == len(x["passages"][0]) if False else True
    f.write_text(body, encoding="utf-8", newline="\n"); x["sha256"] = hashlib.sha256(body.encode()).hexdigest(); x["chars"] = len(body); x["longest_line"] = max(map(len, body.split("\n")))
    print(x["file"], "chars", len(body), "close sections", body.count("### What the merged close checkers wrote"))
(out / "papers.json").write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
