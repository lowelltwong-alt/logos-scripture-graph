"""v6 (cp of v5b + edits): data tokens touching a gap edge are checked whole as they stand in the value; a source citation gone from a story sentence is recomputed from the story file's codes. v5b (mk_gaps_v5b.py): adversarial prose from --adv-src FILES. R205 A, stage 2, v5 (v4 + what its 73 UNPROVEN showed): judge every changed value from cover.py's output.
Route (a), copy + template:
 PROVEN_COPY: every character is the value as read or a verbatim copy (>= MIN chars) from a named landed worker file (file, digest, JSON place).
 PROVEN_TEMPLATE / PROVEN_TEMPLATE_DATA: as above, and every gap, once its data tokens are taken out, is a chain of fixed words: whole string constants of the generator and
   the shared code it imports (by digest), or whole short string values of the landed files (a field copied whole, under MIN chars), cut only at the gap's two ends; or
   punctuation. Data tokens must each check out: a file path (or piece of one) names a file in the book's folder; a verse reference names verses of Matthew (Matt_rp.txt);
   any other token (decision, item, run, agent ids, reader and confidence words) stands in a landed file of the pool.
Route (b), recomputed by this script, not the generator:
 PROVEN_RECOMPUTED: a record digest equal to the sha256 of the file it names; a change-list item number whose FIX_LIST item lists that decision; a shown-beforehand flag
   'has_an_entry_here' equal to whether the record has an entry whose span holds that place.
 PROVEN_EMPTY: an empty list that appeared or went (no words).
 UNPROVEN / REMOVED: the rest (REMOVED: a value with words that is gone; listed for the coordinating session).
--adversarial N as in v3/v4. usage (from SP): gaps.v5.py COVER.json LITERALS.json OUT.json [--adversarial N]"""
import collections, hashlib, json, random, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as CM  # noqa: E402
C = json.load(open(sys.argv[1], encoding="utf-8")); LIT = json.load(open(sys.argv[2], encoding="utf-8")); F = LIT["fragments"]; FS = set(F); FRB = "\x00" + "\x00".join(F) + "\x00"
pool, short = [], set()
def walk(v):
    if isinstance(v, str):
        if 3 <= len(v) < 200: short.add(v)
    elif isinstance(v, dict): [walk(x) for x in v.values()]
    elif isinstance(v, list): [walk(x) for x in v]
for f in C["pool_files"]:
    t = Path(f).read_text(encoding="utf-8"); pool.append(t)
    [walk(json.loads(l)) for l in t.splitlines() if l.strip()] if f.endswith(".jsonl") else walk(json.loads(t))
POOL = "\x00".join(pool)
ELEM = collections.defaultdict(list)
for e in {f for f in F if len(f) >= 3} | short: ELEM[e[:3]].append(e)
PATHS = "\x00".join(sorted("Matt/" + p.relative_to("Matt").as_posix() for p in Path("Matt").rglob("*") if p.is_file() and ".pre_" not in p.name))
VERSES = {l.split("\t")[0][5:].replace(".", ":") for l in Path("Matt/Matt_rp.txt").read_text(encoding="utf-8").splitlines() if l.startswith("Matt.")}
TOK = re.compile(r"(?:[\w-]+/)*[\w.-]*\.(?:jsonl|json|md|txt|py)\b|[\w.-]*/[\w./-]*[\w]|M8-Matt-\d{3}|Matt\.\d+\.\d+(?:-Matt\.\d+\.\d+)?|\d+:\d+(?:-\d+(?::\d+)?)?(?:/\d+:\d+)?"
                 r"|claude-[a-z]+-\d-\d|[0-9a-f]{17}|matt_[a-z0-9_]+#e\d+|R\d+-R[SF]-q\d+|[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+|\b[KC]\d+\b|\b[A-Z]{2,}\b|R\d{2,3}|\d+"
                 r"|\b(?:very close|clear|close|medium|high|low|keep|pass|real|thin|false|before|after|Sonnet|Fable)\b")
punct = lambda s: not s.strip(" \t\n,.;:()[]\"'-—/|")  # noqa: E731
def whole(p):
    ok = [True] + [False] * len(p)
    for i in range(len(p)):
        if not ok[i]: continue
        if punct(p[i]) : ok[i + 1] = True
        for e in ELEM.get(p[i:i + 3], ()):
            if p.startswith(e, i): ok[i + len(e)] = True
    return ok[len(p)]
suf = lambda s: not s or (s + "\x00") in FRB or punct(s)  # noqa: E731
pre = lambda s: not s or ("\x00" + s) in FRB or punct(s)  # noqa: E731
def edge(p, first, last):
    if not p or punct(p) and len(p) <= 3 or p in FS or p in short: return True
    if first and last and (p in FRB or punct(p)): return True
    for j in range(len(p) + 1):
        if not ((suf(p[:j]) if first else j == 0)): continue
        for k in range(len(p), j - 1, -1):
            if (pre(p[k:]) if last else k == len(p)) and whole(p[j:k]): return True
    return False
def tok_ok(t):
    if "/" in t and not re.fullmatch(r"\d+:\d+/\d+:\d+", t) or re.search(r"\.(?:jsonl|json|md|txt|py)$", t): return t in PATHS or t in POOL
    vs = re.findall(r"(\d+):(\d+)", t)
    if vs: return all(f"{a}:{b}" in VERSES for a, b in vs) and all(f"{vs[0][0]}:{x}" in VERSES for x in re.findall(r"-(\d+)$", t) if ":" not in t.split("-")[-1])
    return t in POOL
def full_tok(val, a, m):
    """v6: a token touching the gap's edge may be cut by the copy beside it; check the whole token as it stands in the value."""
    s, e = a + m.start(), a + m.end()
    for x in TOK.finditer(val):
        if x.start() <= s and x.end() >= e: return x.group(0)
    return m.group(0)
def judge(g, val=None, a=None):
    if edge(g, True, True): return "template", []
    toks = TOK.findall(g); rest = TOK.split(g)
    if toks and all(edge(x, i == 0, i == len(rest) - 1) for i, x in enumerate(rest)):
        full = [full_tok(val, a, m) if val is not None and (m.start() == 0 or m.end() == len(g)) else m.group(0) for m in TOK.finditer(g)]
        return ("data" if all(tok_ok(t) for t in full) else "data_unseen"), full
    return "other", toks
def spans_of(val, cover):
    out, pos = [], 0
    for c in sorted(cover, key=lambda c: c[1]):
        if c[1] > pos: out.append(pos)
        pos = max(pos, c[1] + c[2])
    if pos < len(val): out.append(pos)
    return out
STORY = {k: s for p in sorted(Path("Matt/decision_trail/stories/third_writing").glob("b[0-9][0-9].json")) for k, s in json.loads(p.read_text(encoding="utf-8")).items()}
def removed_ok(p):
    """v6: a source citation gone from sources/<field>/<i>/<j> follows the story file, whose codes for sentence i are now fewer than j + 1."""
    m = re.fullmatch(r"M8-Matt-(\d{3})/sources/(\w+)/(\d+)/(\d+)", p)
    if not m or m.group(1) not in STORY: return None
    codes = ((STORY[m.group(1)].get("sources") or {}).get(m.group(2)) or [])
    return int(m.group(3)) < len(codes) and int(m.group(4)) >= len(codes[int(m.group(3))])
if "--adversarial" in sys.argv:
    n = int(sys.argv[sys.argv.index("--adversarial") + 1]); random.seed(7)
    # v5: prose from outside the pool (the record readers' own reports, which the generator never reads), so a pass cannot be a true copy of a pool field
    src = sys.argv[sys.argv.index("--adv-src") + 1:]
    prose = [s for f in src for s in re.findall(r'"([^"\\]{90,})"', Path(f).read_text(encoding="utf-8"))]
    W = [s[i:i + L] for s in random.sample(prose, min(n, len(prose))) for L in [random.randint(30, 90)] for i in [random.randint(0, len(s) - L)]]
    res = collections.Counter(judge(w)[0] for w in W); print("adversarial windows", len(W), dict(res)); sys.exit(0)
D = json.loads(Path("Matt/disputes.json").read_text(encoding="utf-8")); (now, _) = CM.leaves(D); (old, _) = CM.leaves(json.loads(Path(C["read_copy"]).read_text(encoding="utf-8")))
RIF = ["routed_items.v1.jsonl"] + sorted(q.name for q in Path("Matt/fable_end_review").glob("routed_items.addendum_*.jsonl") if ".pre_" not in q.name)
RECF = {"attachments": "Matt/decision_trail/entry_attachments.v1.json", "fix_list": "Matt/review/r1/FIX_LIST.b1-b8.json", "fix_log": "Matt/review/r1/FIX_LOG.b1-b8.json", "shown_beforehand": "Matt/decision_trail/readers/seen_note.v4.json"}
FL = {str(i["n"]): i for i in (lambda x: x.get("items") or x)(json.loads(Path(RECF["fix_list"]).read_text(encoding="utf-8")))}
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
def recompute(path, val):
    if path == "rows_sha256": return val == sha("Matt/review/r1/rows_fixed.b8.jsonl"), "Matt/review/r1/rows_fixed.b8.jsonl"
    m = re.fullmatch(r"records/(attachments|fix_list|fix_log|shown_beforehand)", path)
    if m: return val == sha(RECF[m.group(1)]), RECF[m.group(1)]
    m = re.fullmatch(r"records/stories/(b\d\d\.json)", path)
    if m: return val == sha("Matt/decision_trail/stories/third_writing/" + m.group(1)), "Matt/decision_trail/stories/third_writing/" + m.group(1)
    m = re.fullmatch(r"records/end_review_items/(\d+)", path)
    if m: return int(m.group(1)) < len(RIF) and val == sha("Matt/fable_end_review/" + RIF[int(m.group(1))]), "Matt/fable_end_review/" + (RIF[int(m.group(1))] if int(m.group(1)) < len(RIF) else "?")
    m = re.fullmatch(r"(M8-Matt-\d{3})/before_after/fix_list_items/(\d+)/n", path)
    if m: return isinstance(val, int) and m.group(1) in (FL.get(str(val)) or {}).get("rows", []), f"FIX_LIST item {val}"
    m = re.fullmatch(r"shown_beforehand/(\d+)/has_an_entry_here", path)
    if m:
        sb = D["shown_beforehand"][int(m.group(1))]; at = json.dumps({k: v for k, v in sb.items() if k != "has_an_entry_here"}, ensure_ascii=False)
        ids = set(re.findall(r"M8-Matt-\d{3}", at)); have = {e["decision_id"] for e in D["entries"]}
        return bool(ids) and val == bool(ids & have), f"shown_beforehand[{m.group(1)}] names {sorted(ids)[:3]}"
    return None, None
out, V = [], collections.Counter()
for v in C["values"]:
    p = v["path"]; rec = {"path": p, "frozen": v["frozen"]}
    ok, basis = recompute(p, now.get(p))
    if ok is not None:
        rec.update({"verdict": "PROVEN_RECOMPUTED" if ok else "UNPROVEN", "basis": basis})
    elif v.get("kind") != "str":
        ov, nv = old.get(p, None), now.get(p, None)
        if ov in ([], None) and nv in ([], None): rec["verdict"] = "PROVEN_EMPTY"
        elif p not in now: rec.update({"verdict": "PROVEN_RECOMPUTED" if removed_ok(p) else "REMOVED", "was": ov, "basis": "the story file's source codes for that sentence (third_writing)" if removed_ok(p) else None})
        else: rec.update({"verdict": "UNPROVEN", "kind": v.get("kind")})
    else:
        sp = spans_of(now[p], v["cover"]); assert len(sp) == len(v["gaps"]) and all(now[p][a:a + len(g)] == g for a, g in zip(sp, v["gaps"])), p
        js = [judge(g, now[p], a) for g, a in zip(v["gaps"], sp)]; ks = {k for k, _ in js}
        rec["verdict"] = "UNPROVEN" if ks & {"other", "data_unseen"} else "PROVEN_TEMPLATE_DATA" if "data" in ks else "PROVEN_TEMPLATE" if ks else "PROVEN_COPY"
        rec["gaps"] = [[g, k, t] for g, (k, t) in zip(v["gaps"], js)]; rec["copies"] = sorted({c[3] for c in v["cover"] if c[0] == "copy"})
    V[rec["verdict"]] += 1; out.append(rec)
rep = {"schema": "m8_r205a_judge.v4", "cover": {"path": sys.argv[1], "sha256": sha(sys.argv[1])}, "record_now": sha("Matt/disputes.json"), "read_copy": C["read_copy"], "literals": LIT["files"],
       "pool_files": C["pool_files"], "counts": dict(V), "frozen_counts": dict(collections.Counter(o["verdict"] for o in out if o["frozen"])), "values": out}
Path(sys.argv[3]).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False) + "\n"); print(dict(V), "| frozen", rep["frozen_counts"])
