"""check.py: the lane's own Greek check and diff check on the deliverable (run against the landed copy)."""
import hashlib, json, re, unicodedata
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + "\\Rev\\"
def load(p):
    return dict(l.rstrip("\n").split("\t", 1) for l in open(R + p, encoding="utf-8") if "\t" in l)
wit = {"rp": load("Rev_rp.txt"), "sbl": load("Rev_sbl.txt")}
raw = open(OUT + r"\fixup_W5_rows.jsonl", "rb").read()
new = [json.loads(l) for l in raw.decode("utf-8").split("\n")[:-1]]
lraw = open(OUT + r"\work\landed_W5_rows.jsonl", "rb").read().decode("utf-8").split("\n")[:-1]
landed = [json.loads(l) for l in lraw]
orders = json.load(open(R + r"review\landed\ruling_PB_W5.json", encoding="utf-8"))["fixup_orders"]
part = json.load(open(OUT + r"\work\changes_partial.json", encoding="utf-8"))
err, res = [], {}
if b"\r" in raw or not raw.endswith(b"\n"):
    err.append("line endings")
# --- Greek: every Greek run in every field of every row, bound to the token that follows it when one does
G = "\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u0300-\u036f\u2019\u02bc"
run = re.compile(rf"[{G}][{G},.\u00b7; ]*[{G}]|[\u0370-\u03ff\u1f00-\u1fff]")
ordered = {(o["row_id"], f) for o in orders for f in o["fields"]}
idm = {m["span"]: m for m in part["id_map"]}
n_all = n_tok = n_chg = web_n = 0
webtxt = open(R + "Rev_web_clean.txt", encoding="utf-8").read()
for r in new:
    for f, v in r.items():
        for s in (v if isinstance(v, list) else [v] if isinstance(v, str) else []):
            lead = re.match(r"(rp|sbl):(Rev\.\d+\.\d+) ", s) if f == "boundary_evidence_refs" else None
            for m in run.finditer(s):
                g = m.group().strip()
                tok = re.match(r" \((rp|sbl):(Rev\.\d+\.\d+)\)", s[m.end():])
                n_all += 1
                if (idm[r["span"]]["landed_id"], f) in ordered:
                    n_chg += 1
                b = tok or lead
                if b:
                    n_tok += 1
                    ok = g in wit[b.group(1)][b.group(2)]
                else:
                    ok = any(g in t for w in wit.values() for k, t in w.items())
                if not ok:
                    err.append(f"greek {r['decision_id']} {f}: {g}")
            for q in re.findall(r"\u201c([^\u201d]+)\u201d \(web:Rev\.\d+\.\d+\)", s):
                web_n += 1
                if q not in webtxt:
                    err.append("web quote " + q)
res["greek"] = f"{n_all} Greek runs in the 14 rows, {n_chg} of them in changed fields; {n_tok} bound to a cited rp: or sbl: verse; {web_n} WEB quotations in curly quotes"
# --- diff, matched by span
IDF = {"decision_id", "writer_decision_id", "chunk_index_in_book"}
by = {r["span"]: r for r in landed}
changed, same_lines, n_fields = set(), [], 0
for n, r in enumerate(new, 1):
    if list(r) != list(landed[0]):
        err.append(f"field order {r['span']}")
    if not (r["decision_id"] == r["writer_decision_id"] == f"W5-{n:03d}" and r["chunk_index_in_book"] == n):
        err.append(f"identity {r['span']}")
    src = by.get(r["span"], landed[0])
    if src is landed[0] and r["span"] not in ("Rev.8.6-Rev.8.6", "Rev.8.7-Rev.8.7"):
        err.append("unknown span " + r["span"])
    for f in r:
        if f in IDF:
            continue
        n_fields += 1
        if r[f] != src[f]:
            changed.add((src["decision_id"], f))
            if (src["decision_id"], f) not in ordered:
                err.append(f"unordered change {src['decision_id']} {f}")
    back = dict(r, **{k: src[k] for k in IDF})
    if json.dumps(back, ensure_ascii=False) == lraw[landed.index(src)]:
        same_lines.append(src["decision_id"])
for o in sorted(ordered - changed):
    err.append(f"ordered and unchanged {o}")
res["diff"] = f"{n_fields} non-identity fields compared; changed (landed row, field) pairs {len(changed)}, every one ordered, every ordered pair changed; landed lines equal apart from the three identity fields: {', '.join(same_lines)}"
# --- each exact span gone, or kept with the ordered words beside it
gone = kept = 0
for o in orders:
    tgt = [r for r in new if idm[r["span"]]["landed_id"] == o["row_id"]]
    q = re.findall(r'"([^"]*)"', o["order"])
    for e in o["exact_spans"]:
        hits = [r for r in tgt for f in o["fields"] if e in (" || ".join(r[f]) if isinstance(r[f], list) else str(r[f])) ]
        if not hits:
            gone += 1
        else:
            txt = " || ".join(" || ".join(r[f]) if isinstance(r[f], list) else str(r[f]) for r in hits for f in o["fields"])
            if any(e + " " + x in txt or x + " " + e in txt for x in q):
                kept += 1
            elif any(x in txt and e in x for x in q):
                gone += 1  # the replacement itself contains the old words
            else:
                err.append(f"span {o['id']}: {e[:60]}")
    for x in q:
        txt = " || ".join(" || ".join(r[f]) if isinstance(r[f], list) else str(r[f]) for r in tgt for f in o["fields"])
        if x not in txt:
            err.append(f"order text absent {o['id']}: {x[:60]}")
res["spans"] = f"{gone} exact spans gone or replaced, {kept} kept with the ordered words directly beside them; every quoted replacement of every order stands in its row"
res["xref"] = [f"{r['decision_id']} {f}" for r in new for f, v in r.items() if f not in IDF and re.search(r"W5-\d", json.dumps(v, ensure_ascii=False))]
res["confidence_unchanged"] = all(r["confidence"] == by.get(r["span"], landed[0])["confidence"] for r in new)
# --- a dotted digit pair not preceded by Rev. (T3B binding 2) and a CR scan
for r in new[:2]:
    for f, v in r.items():
        for m in re.finditer(r"(?<!Rev\.)(?<!CC BY )(?<!\d)\d+\.\d+", json.dumps(v, ensure_ascii=False)):
            err.append(f"decimal {r['decision_id']} {f} {m.group()}")
res["errors"] = err
res["rows_sha256"] = hashlib.sha256(raw).hexdigest()
res["rows"] = len(new)
open(OUT + r"\work\check.out.json", "wb").write(json.dumps(res, ensure_ascii=False, indent=1).encode("utf-8"))
print(json.dumps(res, ensure_ascii=False, indent=1))
