"""Byte collation and witness-difference test of every Greek run in the copy of W5_rows.jsonl."""
import json, re, sys
sys.dont_write_bytecode = True
SP = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
W = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5/work"
sys.path.insert(0, SP + "/Rev/tools")
import rev_lib as R
wit = R.load_witnesses()
pm = R.load_pmarks()
diff = set(pm["rp_sbl_differences"]); sites = set(pm["sbl_variant_sites"])
rows = [json.loads(l) for l in open(W + "/W5_rows.jsonl", encoding="utf-8")]
# a Greek quotation: Greek letters/marks/signs plus inner spaces and punctuation
G = r"[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05\u2019\u02BC]"
RUN = re.compile(G + r"(?:" + G + r"|[ ,·;.](?=[ ]?" + G + r"))*")
TOK = re.compile(r"\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
def strings(o, path):
    if isinstance(o, str):
        yield path, o
    elif isinstance(o, list):
        for i, x in enumerate(o):
            yield from strings(x, "%s[%d]" % (path, i))
def skel(s):
    return " ".join(R.skeleton(s).split())
tot = bad = web = webbad = 0
res = []
for r in rows:
    n = 0
    for f, val in r.items():
        for path, s in strings(val, f):
            for m in RUN.finditer(s):
                q = m.group(0)
                if f == "boundary_evidence_refs":
                    mm = re.match(r"(rp|sbl|web):Rev\.(\d+)\.(\d+)", s)
                    face, ref = mm.group(1), (int(mm.group(2)), int(mm.group(3)))
                    bind = "entry"
                else:
                    t = TOK.match(s[m.end():].lstrip(" "))
                    if not t:
                        res.append((r["decision_id"], path, q, "NO TOKEN AFTER", s[m.end():m.end() + 40])); bad += 1; tot += 1
                        continue
                    face, ref = t.group(1), (int(t.group(2)), int(t.group(3)))
                    bind = "token"
                tot += 1; n += 1
                if face == "web":
                    res.append((r["decision_id"], path, q, "GREEK BOUND TO WEB")); bad += 1; continue
                txt = wit[face][ref]
                okb = q in txt and R.bounded_in(q, txt)
                if not okb:
                    res.append((r["decision_id"], path, q, "NOT A SUBSTRING", face, ref)); bad += 1
                if face == "rp":
                    rs = "Rev.%d.%d" % ref
                    sb = wit["sbl"][ref]
                    sq, ss = skel(q), skel(sb)
                    contig = (" " + sq + " ") in (" " + ss + " ")
                    # sign test: does the aligned SBL stretch carry a sign (before a word of it, or inside)?
                    on = False
                    if contig:
                        words = sb.split()
                        sk = [skel(w) for w in words]
                        qn = sq.split()
                        for i in range(len(words)):
                            if sk[i:i + len(qn)] == qn:
                                on = any(c in R.SIGLA for c in " ".join(words[i:i + len(qn)]))
                                span_ctx = " ".join(words[i:i + len(qn)])
                                # inside an open span?
                                before = " ".join(words[:i])
                                if before.count("\u2E02") > before.count("\u2E03"):
                                    on = True
                                break
                    if (rs in diff) and (on or not contig):
                        res.append((r["decision_id"], path, q, "RULE10 %s contig=%s onsign=%s" % (rs, contig, on), span_ctx if contig else ""))
                    elif on:
                        res.append((r["decision_id"], path, q, "SIGN-ONLY %s" % rs, ""))
            # web quotes
            for m in re.finditer("\u201c([^\u201d]+)\u201d", s):
                web += 1
                if f == "boundary_evidence_refs":
                    mm = re.match(r"(rp|sbl|web):Rev\.(\d+)\.(\d+)", s); ref = (int(mm.group(2)), int(mm.group(3)))
                else:
                    t = TOK.match(s[m.end():].lstrip(" ")); ref = (int(t.group(2)), int(t.group(3))) if t else None
                ok = ref and R.web_quote_found(m.group(1), [wit["web"][ref]])
                webbad += (not ok)
                res.append((r["decision_id"], path, m.group(0), "WEB", ref, bool(ok)))
    print(r["decision_id"], "greek runs bound:", n)
print("TOTAL runs", tot, "bad", bad, "| web quotes", web, "bad", webbad)
for x in res:
    print(x)
# ordinals claim of W5-001
for ref in pm and [(8, 7), (8, 8), (8, 10), (8, 12), (9, 1), (9, 13), (11, 15)]:
    print(ref, "RP", wit["rp"][ref].split(",")[0], "| SBL", wit["sbl"][ref].split("\u00B7")[0][:45])
print("menas pente RP", [k for k, v in wit["rp"].items() if "\u03BC\u1FC6\u03BD\u03B1\u03C2 \u03C0\u03AD\u03BD\u03C4\u03B5" in v], "SBL", [k for k, v in wit["sbl"].items() if "\u03BC\u1FC6\u03BD\u03B1\u03C2 \u03C0\u03AD\u03BD\u03C4\u03B5" in v])
for ref in [(8, 7), (8, 13), (9, 16), (10, 11), (11, 1), (11, 12), (11, 3)]:
    print("WEB", ref, wit["web"][ref])
inv = json.load(open(SP + "/Rev/rev_device_inventory.json", encoding="utf-8"))
c = inv["citation_sweep_constants"]
print("AUDITION pairs 11:12?", [11, 12] in c["AUDITION_PAIRS"], "SBL only:", c.get("AUDITION_SBL_ONLY_PAIRS"))
F = inv["formulae"]
it = F.items() if isinstance(F, dict) else [(x.get("key"), x) for x in F]
for a, b in it:
    if a == "kai_ekousa":
        print("kai_ekousa", json.dumps({x: (y if len(json.dumps(y)) < 900 else json.dumps(y, ensure_ascii=False)[:900]) for x, y in b.items()}, ensure_ascii=False)[:3500])
