# PB W7: apply a patch spec to my own fragment files (exact, counted replacements at the JSON-value level).
# usage: s12_patch.py SPEC.json     ops: {"frag","ruling","old","new"} | {"frag","ruling","set":{}} | {"frag","correction","set":{}}
#                                        | {"frag","verification_add":{}} | {"frag","layer":N,"old","new"} | {"frag","seam":KEY,"field","old","new"}
import json, os, sys

WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W7\work"
spec = json.load(open(os.path.join(WORK, sys.argv[1]), encoding="utf-8"))
files = {}
done = 0
for op in spec:
    fr = files.get(op["frag"])
    if fr is None:
        fr = files[op["frag"]] = json.load(open(os.path.join(WORK, op["frag"]), encoding="utf-8"))
    if "ruling" in op:
        hit = [r for r in fr["rulings"] if r["finding_id"] == op["ruling"]]
        assert len(hit) == 1, ("ruling not found", op["ruling"])
        if "set" in op:
            hit[0].update(op["set"])
        else:
            n = hit[0]["reason"].count(op["old"])
            assert n == 1, ("old matches %d times" % n, op["ruling"], op["old"][:60])
            hit[0]["reason"] = hit[0]["reason"].replace(op["old"], op["new"], 1)
    elif "correction" in op:
        hit = [c for c in fr["corrections"] if c["key"] == op["correction"]]
        assert len(hit) == 1, ("correction not found", op["correction"])
        for k, v in op["set"].items():
            if v is None:
                hit[0].pop(k, None)
            else:
                hit[0][k] = v
    elif "verification_add" in op:
        fr.setdefault("verification", []).append(op["verification_add"])
    elif "layer" in op:
        x = fr["layer_rulings"][op["layer"]]
        n = x["reason"].count(op["old"])
        assert n == 1, ("layer old matches %d times" % n, op["old"][:60])
        x["reason"] = x["reason"].replace(op["old"], op["new"], 1)
    elif "seam" in op:
        x = fr["seam_decisions"][op["seam"]]
        n = x[op["field"]].count(op["old"])
        assert n == 1, ("seam old matches %d times" % n, op["old"][:60])
        x[op["field"]] = x[op["field"]].replace(op["old"], op["new"], 1)
    else:
        raise SystemExit("unknown op %r" % op)
    done += 1
for name, fr in files.items():
    b = (json.dumps(fr, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    assert b"\r" not in b
    with open(os.path.join(WORK, name), "wb") as f:
        f.write(b)
print("ops applied", done, "| files rewritten", sorted(files))
