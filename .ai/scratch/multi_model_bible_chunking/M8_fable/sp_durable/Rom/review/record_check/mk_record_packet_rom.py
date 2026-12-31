"""Make the reading files of the eight record readers of Romans (KR1-KR8). For each share: KRn_text.md (the verses, in small letters), KRn_reasons.md (each passage's own reasons),
KRn_records_k.md (the viewer's whole view of each hard decision, uncut: the viewer's lines, long lines wrapped, nothing left out) and todo_KRn.json (order and digests).
usage: mk_record_packet_rom.py M8 SHARE_PLAN.json CLAUSES.json OUT_DIR [--cap 38000]"""
import hashlib, importlib.util, json, os, re, subprocess, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
M8, PLAN, CL, OUT = (Path(x).resolve() for x in sys.argv[1:5]); CAP = 38000; W = 1500; SP = M8 / "sp_durable"; B = SP / "Rom"; DI = SP / "campaign/decision_index"; IDX = B / "decision_trail/index/decision_index_Rom.v1.jsonl"
sha = lambda b: hashlib.sha256(b).hexdigest(); jl = lambda p: [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]  # noqa: E731
R = jl(B / "rows_v1_final.jsonl"); ROW = {r["decision_id"]: r for r in R}; ORDER = [r["decision_id"] for r in R]; rows_sha = sha((B / "rows_v1_final.jsonl").read_bytes())
DB = (B / "disputes.json").read_bytes(); D = json.loads(DB.decode("utf-8")); assert D["rows_sha256"] == rows_sha
P = json.loads(PLAN.read_text(encoding="utf-8")); assert P["viewer_sha256"] == sha((DI / "show_decision.py").read_bytes()), "the plan was made on another viewer"
sp = importlib.util.spec_from_file_location("cmt", DI / "check_minimum_trail.py"); C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
HARD = [i for i in ORDER if i in C.hard(jl(IDX), False, None)]; assert sorted(HARD) == sorted({d for s in P["shares"] for d in s["decisions"]}), "the plan's hard decisions are not today's"
REST = [i for i in ORDER if i not in HARD]; n = -(-len(REST) // 10); SAMPLE = sorted(REST, key=lambda i: sha((rows_sha + i).encode()))[:n]
clauses = json.loads(CL.read_text(encoding="utf-8"))["clauses"]; JOINED = ("W5-009", "W6-008", "W6-009")


def load(f): return {(int(m[1]), int(m[2])): m[3].strip() for m in re.finditer(r"(?m)^Rom\.(\d+)\.(\d+)\t(.*)$", (B / f).read_text(encoding="utf-8"))}


def web(t):
    out, c, k = {}, 0, None
    for l in t.split("\n"):
        h = re.match(r"=+ ROMANS (\d+) =+", l)
        if h: c, k = int(h[1]), None; continue
        for q in re.split(r"(?=\[v\] \d)", re.sub(r"\|[a-z]+\d?\s?|\[fn\]", "", l).replace("\u00b6", " ")):
            m = re.match(r"\[v\] (\d+)\s*(.*)", q)
            if m: k = (c, int(m[1])); assert k not in out, k; out[k] = m[2].strip()
            elif k and q.strip(): out[k] = (out[k] + " " + q.strip()).strip()
    return out


RP, SBL, WEB = load("Rom_rp.txt"), load("Rom_sbl.txt"), web((B / "Rom_web_clean.txt").read_text(encoding="utf-8")); V = sorted(set(RP) | set(SBL) | set(WEB)); POS = {v: i for i, v in enumerate(V)}
assert len(WEB) > 430 and all(v in WEB for v in V if v in RP and v not in ((14, 24), (14, 25), (14, 26), (16, 24))), [v for v in V if v not in WEB][:9]
low = lambda s: re.sub(r"\s+", " ", re.sub(r"[\u2e00-\u2e2f\[\]]", "", unicodedata.normalize("NFC", s.lower()))).strip()  # noqa: E731
core = lambda s: re.sub(r"[^\w ]", "", low(s))  # noqa: E731


def ends(span): return [tuple(int(x) for x in e.split(".")[1:]) for e in span.split("-")]


def human(span):
    a, b = ends(span); return "Romans %d:%d" % a + ("-%d:%d" % b if b != a else "")


def verses(k):
    if k not in V: return ""
    r, s = RP.get(k), SBL.get(k); t = "%d:%d\n  RP: %s\n" % (*k, low(r) if r else "(does not print this verse)")
    t += "  SBLGNT: %s\n" % ("(does not print this verse)" if not s else "the same words" if r and core(r) == core(s) else low(s)); return t + "  WEB: %s\n" % WEB.get(k, "(does not print this verse)")


def text_file(K, ids):
    keep = set()
    for i in ids:
        a, b = ends(ROW[i]["span"]); keep |= set(range(max(0, POS[a] - 3), min(len(V), POS[b] + 4)))
    o = ["# %s: the text around your passages\n\nGreek in small letters, without the editors' signs. RP is Robinson-Pierpont, SBLGNT the SBL Greek New Testament (CC BY 4.0), WEB the World English Bible.\n\"The same words\" means that SBLGNT prints the same words as RP; its points may differ, and the lookup shows both as printed.\n" % K]; last = None
    for x in sorted(keep):
        if last is not None and x != last + 1: o.append("\n(some verses are left out here)\n")
        o.append(verses(V[x])); last = x
    return "\n".join(o)


def show(v): return "\n".join("  - " + str(x) for x in v) if isinstance(v, list) else str(v)


def reasons(i, hard):
    r = ROW[i]; p = R.index(r); nb = lambda q: "%s (%s)" % (human(R[q]["span"]), R[q]["decision_id"]) if 0 <= q < len(R) else "none"  # noqa: E731
    t = "## %s, %s\n\nBefore it: %s. After it: %s. Type: %s (%s). Confidence: %s.%s\n\n**Its reasons:** %s\n\n**The evidence it names:**\n%s\n\n**The strongest other division it rejected:** %s\n" % (i, human(r["span"]), nb(p - 1), nb(p + 1), r["unit_type"], r["literature_type_guess"], r["confidence"], "" if hard else " Not a hard decision: step 1 only.", r["boundary_rationale"], show(r["boundary_evidence_refs"]), r["strongest_rejected_alternative"])
    return t + ("\n**Its notes on devices:** %s\n\n**The signals it names:**\n%s\n" % (r["device_notes"], show(r["observed_substrate_signals"])) if i in JOINED else "")


def view(i):
    r = subprocess.run([sys.executable, "-B", str(DI / "show_decision.py"), "--index", str(IDX), "--m8", str(M8), "--unit", i, "--trail", "--full"], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8"))
    assert r.returncode == 0 and r.stdout.strip(), i; return r.stdout


def wrap(t):     # a line over W characters is broken at a space; the continuation is marked, and unwrap() gives the viewer's bytes back
    o = []
    for l in t.split("\n"):
        first = True
        while len(l) > W:
            c = l.rfind(" ", 1, W); c = c if c > W // 2 else W
            o.append(("" if first else "~") + l[:c]); l = l[c:]; first = False
        o.append(("" if first else "~") + l)
    return "\n".join(o)


unwrap = lambda t: t.replace("\n~", "")  # noqa: E731
OUT.mkdir(parents=True, exist_ok=False); sizes = []; views = {i: view(i) for i in HARD}
for i, t in views.items(): assert "\n~" not in t and unwrap(wrap(t)) == t, i
small = sorted(P["shares"], key=lambda s: s["chars"]); extra = {s["lane"]: [] for s in P["shares"]}
for q, i in enumerate(SAMPLE): extra[small[q % len(small)]["lane"]].append(i)
for s in P["shares"]:
    K = s["lane"]; ids = [i for i in ORDER if i in s["decisions"]]; files = {}; allids = [i for i in ORDER if i in ids or i in extra[K]]
    files["%s_text.md" % K] = text_file(K, allids)
    files["%s_reasons.md" % K] = "# %s: the passages' own reasons\n\nThe division was made by several writers, and each passage was reviewed. These are the words that stand in the passages today.\n\n" % K + "\n".join(reasons(i, i in ids) for i in allids)
    parts, cur = [], ""     # whole views, filled into files; a view longer than CAP is split between lines
    for i in ids:
        v = "## %s, %s\n\n" % (i, human(ROW[i]["span"])) + wrap(views[i]).rstrip("\n") + "\n\n"
        while v:
            room = CAP - len(cur)
            if len(v) <= room: cur += v; break
            if cur and len(v) <= CAP: parts.append(cur); cur = ""; continue
            c = v.rfind("\n", 0, room) + 1 if room > 6000 else 0
            if c <= 0: parts.append(cur); cur = ""; continue
            parts.append(cur + v[:c]); cur = ""; v = "## %s, %s (its view goes on)\n\n" % (i, human(ROW[i]["span"])) + v[c:]
    if cur: parts.append(cur)
    for q, t in enumerate(parts, 1): files["%s_records_%d.md" % (K, q)] = "# %s: records, file %d of %d\n\n" % (K, q, len(parts)) + t
    ent = [{"record_no": q, "decision_id": e["decision_id"], "spans": e["spans"], "shown_in": [i for i in ids if "disputes.json /entries/%d\n" % q in views[i] + "\n"]} for q, e in enumerate(D["entries"])]; ent = [e for e in ent if e["shown_in"]]
    lack = [i for i in ids if not any(i in e["shown_in"] for e in ent)]; assert not lack, (K, "no record shown", lack)
    def rest(e):     # what the viewer does not print of an entry: its title, its rival, and who held what
        x = D["entries"][e["record_no"]]; return "## Record %d, on %s (shown under %s; dated %s)\n\n**Title:** %s\n\n**Rival:** %s\n\n**Who held what:**\n%s\n%s" % (e["record_no"], "; ".join(human(s) for s in x["spans"]), ", ".join(e["shown_in"]), x["story_date"], x["title"], x["rival"], "\n".join("  - %s: %s [%s]" % (q["who"], q["view"], q["evidence"]) for q in x["positions"]), "".join("\n**%s:** %s\n" % (k, json.dumps(x[k], ensure_ascii=False)) for k in ("marked_thin", "later", "earlier_entries") if k in x))
    files["%s_records_rest.md" % K] = "# %s: the rest of each record\n\nThe views print a record's reasons, ruling and story. They do not print its title, its rival or the list of who held what: here they are.\n\n" % K + "\n".join(rest(e) for e in ent)
    new = [dict(n=0, decision_id=c["row"], field=c["field"].strip("/"), text=c["clause"]) for i in ids if i in JOINED for c in clauses if c["row"] == i and c["field"] != "/span"]
    for q, c in enumerate(new, 1):
        c["n"] = q; x = ROW[c["decision_id"]]; assert c["text"] in json.dumps(x, ensure_ascii=False).replace('\\"', '"'), c
    if new: files["%s_new_sentences.md" % K] = "# %s: new sentences\n\nOn 2026-12-22 passages were joined, and these words were written into the passages then. No second reader has checked them.\n\n" % K + "\n".join("%d. %s, %s: %s" % (c["n"], c["decision_id"], c["field"], c["text"]) for c in new) + "\n"
    files = {f: t if re.search(r"_records_\d", f) else wrap(t) for f, t in files.items()}
    for f, t in files.items():
        assert max(map(len, t.split("\n"))) <= W + 1 and "\r" not in t, f
        (OUT / f).write_bytes(t.encode("utf-8"))
    todo = {"schema": "rom_record_todo.v1", "reader": K, "rows_sha256": rows_sha, "disputes_sha256": sha(DB), "viewer_sha256": P["viewer_sha256"], "index_sha256": sha(IDX.read_bytes()), "ids": allids, "step_1_only": extra[K], "joined": [i for i in ids if i in JOINED], "step_1_files": ["%s_text.md" % K, "%s_reasons.md" % K], "step_2_files": [f for f in files if "_records_" in f or "_new_" in f], "records": ent, "new_sentences": len(new), "files": {f: sha(t.encode("utf-8")) for f, t in files.items()}}
    leaf = lambda v: [s for x in (v.values() if isinstance(v, dict) else v) for s in leaf(x)] if isinstance(v, (dict, list)) else [str(v)]  # noqa: E731
    prog = {"schema": "rom_record_program_file.v1", "reader": K, "entries": {str(e["record_no"]): {**{k: leaf(v) for k, v in D["entries"][e["record_no"]].items() if k != "ruling"}, **{"ruling/" + k: leaf(v) for k, v in D["entries"][e["record_no"]]["ruling"].items()}} for e in ent}, "new_sentences": new}
    pb = (json.dumps(prog, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); (OUT / ("program_%s.json" % K)).write_bytes(pb); todo["program_sha256"] = sha(pb)
    (OUT / ("todo_%s.json" % K)).write_bytes((json.dumps(todo, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); sizes.append({"lane": K, "hard": len(ids), "step_1_only": extra[K], "records": len(ent), "record_marks": sum(len(e["shown_in"]) for e in ent), "new_sentences": len(new), "files": {f: len(t) for f, t in files.items()}, "chars": sum(map(len, files.values())), "longest_line": max(len(l) for t in files.values() for l in t.split("\n"))})
(OUT / "sizes.json").write_bytes((json.dumps({"schema": "rom_record_packet_sizes.v1", "sample_rule": "a tenth of the %d passages that are not hard, first by sha256(rows digest + id)" % len(REST), "shares": sizes, "total_chars": sum(s["chars"] for s in sizes)}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
for s in P["shares"]:     # what the reader gets is the viewer's own bytes: joined again, each view must stand whole in its files
    F = [f for f in json.loads((OUT / ("todo_%s.json" % s["lane"])).read_text(encoding="utf-8"))["step_2_files"] if re.search(r"_records_\d", f)]; J = re.sub(r"(?m)^(## .*? \(its view goes on\)|# KR\d: records, file .*)\n\n", "", "".join((OUT / f).read_bytes().decode("utf-8") for f in F))
    for i in s["decisions"]: assert re.sub(r"\n+", "\n", views[i]).strip() in re.sub(r"\n+", "\n", unwrap(J)), (s["lane"], i, "view not whole")
for s in sizes: print(s["lane"], s["hard"], s["step_1_only"], "records", s["records"], "new", s["new_sentences"], "chars", s["chars"], "longest", s["longest_line"], [v for v in s["files"].values()])
print("total", sum(s["chars"] for s in sizes))
