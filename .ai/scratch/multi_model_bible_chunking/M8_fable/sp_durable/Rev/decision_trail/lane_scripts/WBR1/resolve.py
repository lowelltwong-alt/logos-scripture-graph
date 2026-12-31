# Resolve quoted strings in a spec against packet files and write the answer file with LF bytes.
# usage: python -B resolve.py <spec.json> <out.json> <packet file> [<packet file> ...]
# Fields resolved (copied from the packet bytes, accent-insensitive match): grades[].seam_words[],
# findings[].text, findings[].fixes[].old, row_statements_false[].text. Others are left as typed.
import json, sys, unicodedata

def norm_map(s):
    out = []; idx = []
    for i, ch in enumerate(s):
        for d in unicodedata.normalize("NFD", ch):
            if unicodedata.combining(d):
                continue
            d = d.casefold()
            if d in "\u2019\u2018\u02bc\u1fbd'":
                d = "'"
            if d in "\u201c\u201d":
                d = '"'
            if d == "\u03c2":
                d = "\u03c3"
            out.append(d); idx.append(i)
    return "".join(out), idx

def main():
    spec_path, out_path = sys.argv[1], sys.argv[2]
    texts = []
    for p in sys.argv[3:]:
        with open(p, "r", encoding="utf-8", newline="") as f:
            texts.append(f.read())
    big = "\n".join(texts)
    nbig, idx = norm_map(big)
    problems = []

    def res(s, tag):
        if not s:
            return s
        if s in big:
            return s
        ns, _ = norm_map(s)
        k = nbig.find(ns)
        if k < 0:
            problems.append(tag + " :: " + s[:80])
            return s
        if nbig.find(ns, k + 1) >= 0:
            pass
        a = idx[k]; b = idx[k + len(ns) - 1] + 1
        return big[a:b]

    import re
    grk = re.compile("[\u0370-\u03ff\u1f00-\u1fff]+(?:[ ,]+[\u0370-\u03ff\u1f00-\u1fff]+)*")

    def greek_fix(s, tag):
        def rep(m):
            w = m.group(0)
            if w in big:
                return w
            nw, _ = norm_map(w)
            k = nbig.find(nw)
            if k < 0:
                problems.append("greek " + tag + " :: " + w)
                return w
            return big[idx[k]:idx[k + len(nw) - 1] + 1]
        return grk.sub(rep, s)

    def walk(o, tag):
        if isinstance(o, str):
            return greek_fix(o, tag)
        if isinstance(o, list):
            return [walk(x, tag) for x in o]
        if isinstance(o, dict):
            return {k: walk(v, tag + "/" + k) for k, v in o.items()}
        return o

    with open(spec_path, "r", encoding="utf-8") as f:
        spec = json.load(f)
    spec = walk(spec, "")
    for g in spec.get("grades", []):
        g["seam_words"] = [res(w, "seam " + g["decision_id"]) for w in g.get("seam_words", [])]
    for fd in spec.get("findings", []):
        if fd.get("where") != "reasons" or fd.get("text"):
            fd["text"] = res(fd.get("text", ""), "text " + fd["id"])
        for fx in fd.get("fixes", []):
            fx["old"] = res(fx.get("old", ""), "old " + fd["id"])
    for r in spec.get("row_statements_false", []):
        r["text"] = res(r["text"], "row " + r["decision_id"])
    data = json.dumps(spec, ensure_ascii=False, indent=1) + "\n"
    with open(out_path, "wb") as f:
        f.write(data.encode("utf-8"))
    print("wrote", out_path, "unresolved:", len(problems))
    for p in problems:
        print("  UNRESOLVED", p.encode("unicode_escape").decode("ascii")[:160])

main()
