"""From a confirm run's record: were all its own divisions saved before it saw the plan's witness section or any rows? Needs, in order: every text shown, every E file saved, then the plan section, the Greek files with their capitals or the word lookup, then the rows. A later write to an E file is a fault too, unless the folder of the finished files is given and every start in them is the start first saved, with the same surety and reason: then only the form was mended, and the first versions are kept beside it as E<n>.first_saved.json.
usage: order_all_first.py RECORD TODO.json OUT.json [FOLDER] (exit 0 PASS, 2 FAIL)"""
import json, re, sys
T = json.load(open(sys.argv[2], encoding="utf-8")); N = [p["part"] for p in T["parts"]]; use, ev, n, FIRST = {}, [], 0, {}
for l in open(sys.argv[1], encoding="utf-8"):
    x = json.loads(l)
    if x.get("type") not in ("user", "assistant"): continue
    c = (x.get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        n += 1
        if b.get("type") == "tool_use":
            s = json.dumps(b["input"], ensure_ascii=False); use[b["id"]] = (b["name"], s)
            for k in N:
                if b["name"] == "Write" and re.search(r"E%02d\.json" % k, b["input"].get("file_path", "")): FIRST.setdefault(k, []).append((n, b["input"]["content"]))
                if b["name"] == "Write" and re.search(r"E%02d\.json" % k, b["input"].get("file_path", "")) or b["name"] in ("Edit", "Bash", "PowerShell") and re.search(r"E%02d\.json" % k, s) and re.search(r"passages|Set-Content|Out-File|WriteAll|>\s*\S*E%02d|old_string|copy|Move" % k, s): ev.append((n, x["timestamp"], "save", k))
        elif b.get("type") == "tool_result":
            t = b.get("content"); t = t if isinstance(t, str) else "\n".join(q.get("text", "") for q in t or [] if isinstance(q, dict)); w, s = use.get(b.get("tool_use_id"), ("", ""))
            for k in N:
                if re.search(r"Confirm packet %d of \d+, text" % k, t): ev.append((n, x["timestamp"], "text", k))
                if re.search(r"Confirm packet %d of \d+, rows" % k, t) or '"read_now"' in t and "P%02d_rows" % k in t: ev.append((n, x["timestamp"], "rows", k))
            if w != "" and re.search(r"Matt_(rp|sbl|web_clean)\.txt|word_lookup\.py", s) and "BRIEF_" not in s and "Get-FileHash" not in s and "sha256" not in s: ev.append((n, x["timestamp"], "greek", 0))
            if "Numbering, witness and language discipline" in t: ev.append((n, x["timestamp"], "plan", 0))
first = lambda a, k=None: min((e for e in ev if e[2] == a and (k is None or e[3] == k)), default=None); E = []; saves = [e for e in ev if e[2] == "save"]
for k in N:
    a, b = first("text", k), first("save", k)
    if not a or not b: E.append("part %d: no text shown or no division saved" % k)
    elif b < a: E.append("part %d: the division was saved before its text was shown" % k)
shut = min((e for e in (first("rows"), first("plan"), first("greek")) if e), default=None); late = [e for e in saves if shut and e > shut]
mended = []
if late and len(sys.argv) > 4:
    F = lambda s: [(p["from"], p["to"], p["starts"]) for p in json.loads(s)["passages"]]; D = lambda s: [d["at"] for p in json.loads(s)["passages"] for d in p.get("doubts") or []]
    for k in sorted({e[3] for e in late}):
        a = [c for m, c in FIRST.get(k, []) if m < shut[0]]; z = open("%s/E%02d.json" % (sys.argv[4], k), encoding="utf-8").read()
        if a and F(a[-1]) == F(z): mended.append({"part": k, "starts": "as first saved, before the plan section or any rows", "doubts_taken_out": [v for v in D(a[-1]) if v not in D(z)], "doubts_added": [v for v in D(z) if v not in D(a[-1])]}); open("%s/E%02d.first_saved.json" % (sys.argv[4], k), "xb").write(a[-1].encode("utf-8")); late = [e for e in late if e[3] != k]
if late: E.append("division files written after the plan section, the Greek files, the word lookup or rows were shown: %s" % sorted({e[3] for e in late}))
if not first("rows"): E.append("no rows were opened")
o = {"schema": "m8_confirm_order.v2", "status": "FAIL" if E else "PASS", "errors": E, "form_mended_later": mended, "last_division_saved": max(saves)[1] if saves else None, "plan_section_first_shown": (first("plan") or [0, None])[1], "rows_first_shown": (first("rows") or [0, None])[1], "events": [{"at": e[1], "what": e[2], "part": e[3]} for e in sorted(ev)]}
open(sys.argv[3], "wb").write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps({k: v for k, v in o.items() if k != "events"}, ensure_ascii=False)); sys.exit(2 if E else 0)
