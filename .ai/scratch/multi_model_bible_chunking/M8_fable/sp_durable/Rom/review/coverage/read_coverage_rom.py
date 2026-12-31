"""What each Romans run was really shown, measured from the stored record of the run and never from what the run says.
Adapted from sp_durable/Matt/review/read_coverage.py and Rev/review/coverage/read_coverage_rev.py. For Romans the list of what to measure is
each brief's own table of PINNED INPUTS, read at the pinned sha256, with its own line on how to use each file:
  rows       the passages under review or ruling: every text of every row
  neighbour  "READ only the one row": the row that touches the part
  whole      "READ whole": rulings, findings, questions, rules
  rows_lookup passage files the brief gives for looking things up (first-round rows for a second-round judge, the final rows for a close helper)
  other      everything else (word lists, Greek files, tools): the brief asks for a look-up, so the share is given but nothing is expected of it
  brief      the brief itself, which also carries the plan sections the run had to read
  verses     the Greek (Robinson-Pierpont) and English lines of the verses of the rows, whatever file they came from
Measure: a text is cut into pieces of 60 characters after all spaces, backslashes and line numbers are taken out; a piece counts if it stands in any
tool result the run got back. Text the run wrote itself does not count. It shows what was displayed, never whether it was weighed.
control = the rows of a part that the run was never given (for whole-book runs: another book's rows), less pieces that also stand in its own inputs.
usage: read_coverage_rom.py OUT.json [substring of run id ...]   |   read_coverage_rom.py --selftest"""
import collections, hashlib, json, os, re, sys, unicodedata
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rom"
TD = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\8630de85-4b08-4408-acf2-ccbe763580e7\subagents")
H = lambda b: hashlib.sha256(b).hexdigest()
UNI = re.compile(r"\\u([0-9a-fA-F]{4})")
def sq(s):
    s = UNI.sub(lambda m: chr(int(m[1], 16)), s); s = s.replace("\\n", " ").replace("\\t", " ").replace("\\", "")
    return re.sub(r"\s+", "", unicodedata.normalize("NFC", s))
def shown(text, until=None):
    out = []; info = collections.Counter(); first_reply = None; resumed = False
    for line in text.split("\n"):
        try: r = json.loads(line)
        except ValueError: continue
        if until and (r.get("timestamp") or "") > until: break
        if r.get("isCompactSummary"): info["compacted"] += 1
        c = (r.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if isinstance(b, dict) and b.get("type") == "tool_result":
                t = b.get("content"); t = t if isinstance(t, str) else " ".join(x.get("text", "") for x in t or [] if isinstance(x, dict))
                info["results"] += 1; out.append(sq(re.sub(r"(?m)^\s*\d+(\t|\u2192)", "", t)))
    return "\n".join(out), dict(info)
def resumed_at(text):
    """time of the first message that resumed the run after it had given its result; what it saw later could not inform that result"""
    n = 0
    for line in text.split("\n"):
        try: r = json.loads(line)
        except ValueError: continue
        c = (r.get("message") or {}).get("content")
        if r.get("type") == "user" and isinstance(c, str) and not r.get("isCompactSummary") and not c.startswith("This session is being continued"):
            n += 1
            if n == 2: return r.get("timestamp")
    return None
def leaves(o):
    if isinstance(o, dict):
        for v in o.values(): yield from leaves(v)
    elif isinstance(o, list):
        for v in o: yield from leaves(v)
    elif isinstance(o, str): yield o
def pieces(s, n=60):
    s = sq(s); return [p for p in (s[i:i + n] for i in range(0, len(s), n)) if len(p) >= 12 or (len(s) < 12 and len(p) >= 8)]
def share(texts, seen, skip=""):
    P = [p for t in texts for p in pieces(t) if not (skip and p in skip)]; tot = sum(map(len, P)); got = sum(len(p) for p in P if p in seen); return (round(got / tot, 4) if tot else None), tot
def norm(p):
    i = p.find("sp_durable\\"); return (p[i + 11:] if i >= 0 else p).replace("\\", "/")
def orders(t):
    pins, use = {}, {}
    for m in re.finditer(r"(?m)^\|\s*`([^`]+)`\s*\|\s*`?([0-9a-f]{64})`?", t): pins[norm(m[1])] = m[2]
    for m in re.finditer(r"(?m)^- `([^`]+)`:\s*(.+)$", t):
        if norm(m[1]) in pins: use[norm(m[1])] = m[2]
    return pins, use
def texts_of(name, b):
    t = b.decode("utf-8", "replace")
    try:
        if name.endswith(".jsonl") or ".jsonl." in name: return [x for l in t.splitlines() if l.strip() for x in leaves(json.loads(l))]
        if name.endswith(".json") or ".json." in name: return list(leaves(json.loads(t)))
    except ValueError: pass
    return t.split("\n")
rows_of = lambda b: [json.loads(l) for l in b.decode("utf-8").splitlines() if l.strip()]
rid = lambda r: r.get("row_id") or r.get("decision_id") or r.get("proposal_id") or "?"
span = lambda r: r["span"] if isinstance(r.get("span"), str) else "%s-%s" % (r["span"]["start"], r["span"]["end"]) if isinstance(r.get("span"), dict) else "%s-%s" % (r.get("osis_start") or r.get("start") or "", r.get("osis_end") or r.get("end") or "")
def verses(r, order):
    m = re.findall(r"Rom\.\d+\.\d+", json.dumps(r.get("span") or span(r))); return order[order.index(m[0]):order.index(m[-1]) + 1] if m and m[0] in order and m[-1] in order else []
def index():
    ix = {}
    for base in (R, SP / "campaign", SP.parent):
        for d, ds, fs in os.walk(base):
            if base == SP.parent: ds[:] = [x for x in ds if x in ("greek_substrate", "tools")]
            ds[:] = [x for x in ds if x != "orchestrator_scratch"]
            for f in fs:
                p = os.path.join(d, f)
                if os.path.getsize(p) < 6e7: ix.setdefault(H(open(p, "rb").read()), p)
    return ix
def one(a):
    o, ix = a; run = o["execution_id"]; out = {"run": run, "lane": o["lane"], "agent_id": o["agent_id"], "launched_at": o["launched_at"]}
    f = TD / ("agent-%s.jsonl" % o["agent_id"])
    if not f.exists(): return {**out, "measured": False, "why": "the record of the run no longer exists"}
    raw = f.read_text(encoding="utf-8", errors="replace"); cut = resumed_at(raw) if "review_" in run else None; out["resumed_at"] = cut; seen, info = shown(raw, cut); after = shown(raw)[0] if cut else None; bp = SP.parent / o["brief"]; bb = bp.read_bytes()
    if H(bb) != o["brief_sha256"]: bb = Path(ix[o["brief_sha256"]]).read_bytes() if o["brief_sha256"] in ix else b""
    out.update(measured=True, record=info, brief_is_the_launched_one=bool(bb)); t = bb.decode("utf-8"); pins, use = orders(t); out["brief"] = share(t.split("\n"), seen)[0]
    order = [l.split("\t")[0] for l in (R / "Rom_rp.txt").read_text(encoding="utf-8").splitlines() if "\t" in l]; RP = dict(l.split("\t", 1) for l in (R / "Rom_rp.txt").read_text(encoding="utf-8").splitlines() if "\t" in l)
    out["files"] = []; mine = []; vs = []; own = []
    for p, h in pins.items():
        u = use.get(p, ""); e = {"file": p, "sha256": h[:12], "use": u[:90]}; b = open(ix[h], "rb").read() if h in ix else None
        k = "neighbour" if re.search(r"only the one row", u) else "whole" if re.search(r"READ (it )?(in full|whole)", u) else "rows" if re.search(r"rows", p) and p.endswith(".jsonl") and "THE ROWS" in u else "rows_lookup" if re.search(r"rows", p) and p.endswith(".jsonl") and "receipts" not in p else "other"
        e["class"] = k
        if b is None: e["share"] = None; e["why"] = "these bytes are no longer kept"; out["files"].append(e); continue
        isrows = p.endswith(".jsonl") and re.search(r"rows", p) and not p.endswith("receipts.jsonl") and all(isinstance(x, dict) and rid(x) != "?" for x in rows_of(b))
        if isrows and k in ("rows", "whole", "rows_lookup"):
            D = rows_of(b); own += D if k == "rows" else []; L = [x for r in D for x in leaves(r)]; mine += L; e["share"], e["chars"] = share(L, seen); e["n_rows"] = len(D); e["share_at_the_end"] = share(L, after)[0] if after else None
            low = {"%s %s" % (rid(r), span(r)): share(list(leaves(r)), seen)[0] for r in D}; e["rows_under_99"] = {a: b for a, b in low.items() if b is not None and b < .99}
            if e["rows_under_99"]:
                fl = collections.defaultdict(lambda: [0, 0])
                for r in D:
                    for key, v in r.items():
                        s, n = share(list(leaves(v)), seen)
                        if n: fl[key][0] += n; fl[key][1] += round(n * (1 - s))
                e["unseen_by_field"] = {a: b[1] for a, b in sorted(fl.items(), key=lambda x: -x[1][1]) if b[1]}
        elif k == "neighbour":
            D = rows_of(b); pn = int(re.search(r"W(\d)_rows", p)[1]); parts = [int(x) for q in pins for x in re.findall(r"W(\d)_rows", q) if "only the one row" not in use.get(q, "")]
            r = D[-1] if parts and pn < min(parts) else D[0]; e["row"] = "%s %s" % (rid(r), span(r)); e["share"], _ = share(list(leaves(r)), seen); e["share_in_brief"], _ = share(list(leaves(r)), sq(t)); mine += list(leaves(r))
        else:
            T = texts_of(p, b); e["share"], e["chars"] = share(T, seen)
            if k == "whole" and p.endswith(".json"):
                j = json.loads(b); e["parts"] = {}
                for a, v in j.items() if isinstance(j, dict) else [("", j)]:
                    it = v if isinstance(v, list) and any(isinstance(x, dict) for x in v) else [v]; S = [(x, *share(list(leaves(x)), seen)) for x in it]; S = [x for x in S if x[2]]
                    if not S: continue
                    tot = sum(n for _, _, n in S); q = {"chars": tot, "share": round(sum(c * n for _, c, n in S) / tot, 4), "items": len(S), "in_full": sum(c >= .99 for _, c, _ in S), "not_at_all": sum(c == 0 for _, c, _ in S)}
                    if a == "findings" and all(isinstance(x, dict) for x, _, _ in S): q["under_99"] = {"%s %s" % (x.get("id") or x.get("finding_id"), x.get("row_id") or ""): c for x, c, _ in S if c < .99}
                    e["parts"][a] = q
        out["files"].append(e)
    for r in own: vs += [v for v in verses(r, order) if v not in vs]
    if vs: out["verses"] = len(vs); out["greek_verses"] = share([RP[v] for v in vs], seen)[0]
    given = {int(x) for p in pins for x in re.findall(r"W(\d)_rows", p)}; other = next((n for n in (7, 3, 5, 9, 1) if n not in given), None)
    whole = other is None or any(re.search(r"rows_v1|draft_rows|accepted_rows|book", p) and "rows" in p for p in pins)
    cf = R / ("writer/W%s_rows.jsonl" % other) if not whole else next((SP / "Rev" / "writer_landed").glob("W3/W3_rows.jsonl")); out["control_file"] = cf.relative_to(SP).as_posix()
    out["control"] = share([x for r in rows_of(cf.read_bytes()) for x in leaves(r)], seen, sq(" ".join(mine)) + sq(t))[0]
    return out
def runs():
    out = []
    for n in ("rom_phase0_attempt_receipts.jsonl", "rom_writer_attempt_receipts.jsonl", "rom_review_attempt_receipts.jsonl", "rom_merged_close_attempt_receipts.jsonl"):
        for l in open(R / n, encoding="utf-8"):
            o = json.loads(l)
            if o.get("record_kind") == "launch" and o["agent_id"] not in {x["agent_id"] for x in out}: out.append(o)
    return out
def selftest():
    row = {"row_id": "W1-001", "a": " ".join("wort%d" % (i * 37) for i in range(300)), "b": " ".join("\u03b1\u03b3\u03ac\u03c0\u03b7%d" % (i * 41) for i in range(300))}
    rec = lambda s, kind="tool_result": json.dumps({"message": {"content": [{"type": kind, "content": s, "text": s}]}})
    L = list(leaves(row)); full = json.dumps(row); c = lambda s: share(L, shown(s)[0])[0]; g = {}
    g["shown as escaped JSON"] = c(rec(full)) == 1; g["shown plain, wrapped at 71"] = c(rec("\n".join(full[i:i + 71] for i in range(0, len(full), 71)))) == 1 or c(rec("\n".join((row["a"] + row["b"])[i:i + 71] for i in range(0, 9000, 71)))) == 1
    g["with line numbers"] = c(rec("     1\t" + full)) == 1; h = c(rec(full[:len(full) // 2])); g["cut in half is partial"] = .3 < h < .8; g["its own words do not count"] = c(rec(full, "text")) == 0; g["empty"] = c("") == 0
    print("selftest", "PASS" if all(g.values()) else "FAIL", g, "half=%s" % h); return 0 if all(g.values()) else 1
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if "--selftest" in sys.argv: sys.exit(selftest())
    pick = sys.argv[2:]; W = [o for o in runs() if not pick or any(p in o["execution_id"] for p in pick)]; ix = index()
    with ProcessPoolExecutor(6) as ex: O = list(ex.map(one, [(o, ix) for o in W]))
    Path(sys.argv[1]).write_text(json.dumps(O, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(len(O), "runs, measured", sum(o["measured"] for o in O))
    pc = lambda x: "-" if x is None else "%.1f" % (100 * x)
    for o in O:
        if not o["measured"]: print(o["run"], "CANNOT BE MEASURED:", o["why"]); continue
        g = lambda k: [e for e in o["files"] if e["class"] == k]; print("%-28s brief %s | rows %s | nb %s | whole %s | greek %s | control %s %s" % (o["run"].replace("rom_", "").replace("_a1#e1", ""), pc(o["brief"]), " ".join(pc(e["share"]) + ("(%s)" % pc(e["share_at_the_end"]) if e.get("share_at_the_end") not in (None, e["share"]) else "") for e in g("rows")) or "-", " ".join(pc(e["share"]) for e in g("neighbour")) or "-", " ".join("%s=%s" % (Path(e["file"]).name.split(".")[0][:18], pc(e["share"])) for e in g("whole") if e["share"] is None or e["share"] < .99) or "all >= 99", pc(o.get("greek_verses")), pc(o["control"]), "COMPACTED" if o["record"].get("compacted") else ""))
