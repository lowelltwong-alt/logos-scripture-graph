# PB W7: inspect the shapes of the helper inputs (summary only).
import json, os, re, ast

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W7\work"
out = []


def P(*a):
    out.append(" ".join(str(x) for x in a))


def shape(v, d=0):
    if isinstance(v, dict):
        if d >= 2:
            return "{%d keys}" % len(v)
        ks = list(v.items())
        s = ", ".join("%s: %s" % (k, shape(x, d + 1)) for k, x in ks[:14])
        return "{" + s + (", ...+%d" % (len(ks) - 14) if len(ks) > 14 else "") + "}"
    if isinstance(v, list):
        return "list[%d]" % len(v) + ((" of " + shape(v[0], d + 1)) if v else "")
    if isinstance(v, str):
        return "str[%d]" % len(v) if len(v) > 50 else repr(v)
    return repr(v)


def J(rel):
    return json.load(open(os.path.join(SP, rel), encoding="utf-8"))


# rev_lib function names
src = open(os.path.join(SP, r"Rev\tools\rev_lib.py"), encoding="utf-8").read()
tree = ast.parse(src)
P("REV_LIB defs:")
for n in tree.body:
    if isinstance(n, ast.FunctionDef):
        doc = (ast.get_docstring(n) or "").split("\n")[0][:90]
        P("  def %s(%s)  # %s" % (n.name, ", ".join(a.arg for a in n.args.args), doc))
    elif isinstance(n, ast.Assign):
        for t in n.targets:
            if isinstance(t, ast.Name) and t.id.isupper():
                P("  const", t.id)

for rel in [r"Rev\pmarks_Rev.json", r"Rev\rev_device_inventory.json", r"Rev\rev_web_departures.v1.json",
            r"Rev\web_greek_offset_map.json", r"Rev\verse_inventory.json"]:
    d = J(rel)
    P("")
    P(rel, ":", shape(d)[:1800])

for rel, key in [(r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"),
                 (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"),
                 (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")]:
    d = J(rel)[key]
    P("")
    P(rel, key, ":", shape(d)[:300], "chars", len(json.dumps(d, ensure_ascii=False)))

# extract header and samples
ex = os.path.join(SP, r"Rev\review\extracts\W7_word_study.v1.jsonl")
with open(ex, encoding="utf-8") as f:
    hdr = json.loads(f.readline())
    P("")
    P("EXTRACT header:", shape(hdr)[:900])
    kinds = {}
    n = 0
    for line in f:
        n += 1
        r = json.loads(line)
        k = r.get("kind") or r.get("row_kind") or r.get("type") or ("word" if "verse" in r or "ref" in r else "lemma")
        if k not in kinds:
            kinds[k] = [0, r]
        kinds[k][0] += 1
    P("extract rows", n)
    for k, (c, r) in kinds.items():
        P("  kind", k, "count", c, "sample:", shape(r)[:1500])
        P("    sample json head:", json.dumps(r, ensure_ascii=False)[:700])

# lens samples
for lane in ["L1", "L2", "L2O"]:
    d = J(r"Rev\review\landed\lens_%s_W7.json" % lane)
    f0 = d["findings"][0]
    P("")
    P(lane, "finding0:", json.dumps(f0, ensure_ascii=False)[:900])
    rc = d["rows_checked"][0]
    P(lane, "rows_checked0.checks:", shape(rc["checks"])[:500])
    if "layer_recheck" in rc:
        P(lane, "layer_recheck0:", shape(rc["layer_recheck"])[:900])
        lr = rc["layer_recheck"]
        P(lane, "layer_recheck0 head:", json.dumps(lr, ensure_ascii=False)[:1200])
    if "end_review" in d:
        P(lane, "end_review:", json.dumps(d["end_review"], ensure_ascii=False))

# applier usage
src = open(os.path.join(SP, r"Rev\review\apply_part_ruling.py"), encoding="utf-8").read()
P("")
P("apply_part_ruling.py chars", len(src))
for m in re.finditer(r"add_argument\([^\n]*", src):
    P("  ", m.group(0)[:160])
doc = ast.get_docstring(ast.parse(src)) or ""
P("  doc:", doc[:1500])

open(os.path.join(WORK, "inspect.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("wrote inspect.txt lines", len(out), "chars", sum(len(x) for x in out))
