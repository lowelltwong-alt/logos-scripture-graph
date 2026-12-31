import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W5\work"
out = []
def P(*a): out.append(" ".join(str(x) for x in a))
L = {}
for ln in ["L2", "L2O"]:
    L[ln] = json.load(open(os.path.join(SP, r"Rev\review\landed\lens_%s_W5.json" % ln), encoding="utf-8"))
# 1 claims compare
claims = {}
for ln in L:
    for r in L[ln]["rows_checked"]:
        for x in r.get("layer_recheck", []):
            c = x["claim"]
            key = (r["row_id"], c.get("field"), c.get("text"))
            claims.setdefault(key, {})[ln] = (x["verdict"], x.get("finding_id"), x.get("tokens"))
P("== layer claims: total keys", len(claims), "both", sum(1 for v in claims.values() if len(v) == 2))
for k, v in sorted(claims.items(), key=lambda kv: kv[0][0]):
    vs = {ln: v[ln][0] for ln in v}
    conflict = any(x == "CONFLICTS" for x in vs.values())
    differ = len(v) == 2 and v["L2"][0] != v["L2O"][0]
    if conflict or differ:
        P("CLAIM", k[0], k[1], "|", (k[2] or "")[:230])
        for ln in v:
            P("    ", ln, v[ln][0], "finding", v[ln][1], "tokens", v[ln][2])
P("L2-only claims:", sum(1 for v in claims.values() if list(v) == ["L2"]), "L2O-only:", sum(1 for v in claims.values() if list(v) == ["L2O"]))
for ln in L:
    for r in L[ln]["rows_checked"]:
        for x in r.get("layer_recheck", []):
            if x["verdict"] == "CONFLICTS":
                P("CONFLICT-REC", ln, r["row_id"], json.dumps({k: v for k, v in x.items() if k != "claim"}, ensure_ascii=False)[:900])
# 2 extract
want = set("""rp:Rev.9.20:12 rp:Rev.9.20:13 sbl:Rev.9.20:12 sbl:Rev.9.20:13 rp:Rev.10.4:15 rp:Rev.10.4:22 rp:Rev.10.4:24
rp:Rev.10.9:14 rp:Rev.10.9:16 rp:Rev.10.9:19 rp:Rev.10.10:23 rp:Rev.11.3:1 sbl:Rev.11.3:1 rp:Rev.11.3:7 rp:Rev.11.7:13 sbl:Rev.11.7:13
rp:Rev.11.11:12 sbl:Rev.11.11:12 rp:Rev.11.12:1 sbl:Rev.11.12:1 rp:Rev.11.12:12 sbl:Rev.11.12:12 rp:Rev.11.9:14 rp:Rev.11.9:15 rp:Rev.11.9:16
sbl:Rev.11.9:16 sbl:Rev.11.9:17 rp:Rev.11.6:29 rp:Rev.11.6:32 rp:Rev.11.6:34 rp:Rev.9.1:3 rp:Rev.9.1:4 rp:Rev.8.7:13 sbl:Rev.8.7:13
rp:Rev.8.12:27 sbl:Rev.8.12:31 rp:Rev.8.12:28 sbl:Rev.8.12:32 rp:Rev.9.16:5 sbl:Rev.9.16:5 rp:Rev.9.20:42 sbl:Rev.9.20:42
rp:Rev.9.21:9 sbl:Rev.9.21:9 rp:Rev.11.8:14 sbl:Rev.11.8:14 rp:Rev.11.5:2 rp:Rev.11.5:6 rp:Rev.11.5:19 rp:Rev.11.6:8""".split())
wantlem = {"G3340", "G4972", "G2255", "G4087", "G3740"}
p = os.path.join(SP, r"Rev\review\extracts\W5_word_study.v1.jsonl")
n = 0; kinds = {}; shown_w = shown_l = False
got = {}
with open(p, encoding="utf-8") as f:
    for line in f:
        n += 1
        d = json.loads(line)
        if n == 1:
            P("== extract header keys:", list(d.keys())); P("   range/part:", {k: d[k] for k in d if k in ("part", "verse_range", "range", "schema", "kind")})
            continue
        kind = d.get("kind") or d.get("row_type") or d.get("type") or ("word" if "parse_code" in d else "lemma")
        kinds[kind] = kinds.get(kind, 0) + 1
        idv = d.get("id") or d.get("row_id") or d.get("word_id") or d.get("key") or d.get("lexeme_key")
        if not shown_w and "parse_code" in d:
            shown_w = True; P("== word row keys:", list(d.keys())); P("   sample:", json.dumps(d, ensure_ascii=False)[:900])
        if not shown_l and "parse_code" not in d:
            shown_l = True; P("== lemma row keys:", list(d.keys())); P("   sample:", json.dumps(d, ensure_ascii=False)[:700])
        if idv in want or idv in wantlem:
            got[idv] = d
P("== extract rows", n, "kinds", kinds, "found", len(got), "missing", sorted((want | wantlem) - set(got)))
def brief(d):
    o = {}
    for k in ("id", "surface", "form", "word", "text", "strongs", "lemma", "parse_code", "parse_alt", "tier", "src", "twin", "twin_id", "lexeme_keys", "contested_keys"):
        if k in d: o[k] = d[k]
    pd = d.get("parse_decoded")
    if isinstance(pd, dict):
        o["decoded"] = {k: pd[k] for k in pd if k in ("summary", "person", "number", "case", "gender", "tense", "mood", "tier", "src")}
    elif pd is not None:
        o["decoded"] = pd
    return json.dumps(o, ensure_ascii=False)[:600]
def natkey(s):
    m = re.match(r"(\w+):Rev\.(\d+)\.(\d+):(\d+)", s)
    return (int(m.group(2)), int(m.group(3)), int(m.group(4)), m.group(1)) if m else (999, 0, 0, s)
for k in sorted(got, key=natkey):
    d = got[k]
    if k in wantlem:
        lx = d.get("lexicon") or {}
        tb = lx.get("tbesg") if isinstance(lx, dict) else None
        P("LEM", k, "keys", list(d.keys())[:12], "| tbesg:", json.dumps(tb, ensure_ascii=False)[:420])
    else:
        P("W", brief(d))
# 3 inventory position for 10:6
inv = json.load(open(os.path.join(SP, r"Rev\rev_device_inventory.json"), encoding="utf-8"))
f6 = inv["formulae"]["eis_tous_aionas_ton_aionon"]
P("== eis_tous_aionas keys", list(f6.keys()))
for k in ("verses_rp", "positions_rp"):
    v = f6.get(k)
    if isinstance(v, list) and "Rev.10.6" in f6.get("verses_rp", []):
        i = f6["verses_rp"].index("Rev.10.6"); P("  ", k, "@10:6:", v[i] if i < len(v) else None)
    elif isinstance(v, dict): P("  ", k, "@10:6:", v.get("Rev.10.6"))
# 4 MEASURED claims of the rows
def wit(rel):
    d = {}
    for l in open(os.path.join(SP, rel), encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
rp = wit(r"Rev\Rev_rp.txt"); sbl = wit(r"Rev\Rev_sbl.txt")
noun = rp["Rev.8.8"].split()[3]
for name, w in (("rp", rp), ("sbl", sbl)):
    res = []
    for v in ["Rev.8.7", "Rev.8.8", "Rev.8.10", "Rev.8.12", "Rev.9.1", "Rev.9.13", "Rev.11.15"]:
        t = w[v].split()
        res.append((v, t[3].strip(",.·") == noun))
    P("== noun-after-ordinal", name, noun, res)
rows = [json.loads(l) for l in open(os.path.join(W, "W5_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
m = re.search(r"phrase (\S+ \S+) \(rp:Rev\.9\.5\)", rows[5]["boundary_rationale"])
ph = m.group(1)
P("== phrase", ph, "rp verses:", [k for k, v in rp.items() if ph in v], "sbl verses:", [k for k, v in sbl.items() if ph in v])
P("== 8:7 burn-verb count:", rp["Rev.8.7"].count(rp["Rev.8.7"].split()[-1].strip(".")))
open(os.path.join(W, "layer_dump.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("lines", len(out))
