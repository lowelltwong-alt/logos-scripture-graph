"""Were any older words of the item of confirm lane FC, sitting 6 (one item: 093's strongest_rejected_alternative), shown to its reader? (R262: "that no older words were in what it was shown")
Older words: every five-word run of an earlier value of the same field (reviewed_rows, rows_fixed.b1 to b8) that stands neither in the value in force (b9) nor in the three text files. Looked for in every tool result of the run and in the messages it was sent. Also lists every project file named in the run's own tool calls that the brief does
not name, and gives when the part was shown and when the verdicts were written.
usage, from SP: older_words_s6.py BRIEF ITEMS.json AGENT.jsonl OUT.json (create-only); exit 1 if any older words were shown or a file outside the brief was opened"""
import hashlib, json, re, sys
from pathlib import Path
brief, items, rec, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
N = lambda s: re.sub(r"\s+", " ", s); W = lambda s: N(s).split(" "); runs = lambda s: {" ".join(w[i:i + 5]) for w in [W(s)] for i in range(len(w) - 4)}
def rows(p):
    d = {}
    for l in Path(p).read_text(encoding="utf-8").split("\n"):
        if l.strip(): r = json.loads(l); d[r["decision_id"]] = r
    return d
R = "Matt/review/r1/"; FILES = [R + "reviewed_rows.jsonl"] + [R + "rows_fixed.b%d.jsonl" % n for n in range(1, 9)]; now = rows(R + "rows_fixed.b9.jsonl"); old = {f: rows(f) for f in FILES}
bt = brief.read_text(encoding="utf-8"); pins = dict(re.findall(r"\| `SP\\([^`]+)` \| `([0-9a-f]{64})` \|", bt)); ok_text = " ".join(N(Path("Matt/" + k).read_text(encoding="utf-8")) for k in ("Matt_rp.txt", "Matt_sbl.txt", "Matt_web_clean.txt"))
IT = json.loads(items.read_text(encoding="utf-8")); IT = IT["items"] if isinstance(IT, dict) else IT; want = []
for i in IT:
    ident, field = "M8-Matt-" + i["decision"], i["where"].removeprefix("row field "); want.append((i["id"], ident, field))
told, calls, times = [], [], []
for l in open(rec, encoding="utf-8"):
    o = json.loads(l); m = o.get("message") or {}; c_ = m.get("content"); ts = o.get("timestamp", "")
    if isinstance(c_, str): told.append((ts, "message", c_)); continue
    for c in c_ or []:
        if c.get("type") == "tool_result": t = c.get("content"); told.append((ts, "tool result", "\n".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t)))
        elif c.get("type") == "text" and m.get("role") == "user": told.append((ts, "message", c["text"]))
        elif c.get("type") == "tool_use": calls.append((ts, c["name"], json.dumps(c["input"], ensure_ascii=False)))
clean = lambda t: N("\n".join(re.sub(r"^\s*\d+\t", "", x) for x in t.replace('\\"', '"').split("\n"))); T = [(ts, k, clean(t)) for ts, k, t in told]
rep = {"schema": "m8_fixconf_older_words.v1", "brief": brief.name, "brief_sha256": hashlib.sha256(brief.read_bytes()).hexdigest(), "run_record": Path(rec).name, "older_values_from": FILES, "in_force_from": R + "rows_fixed.b9.jsonl", "items": []}
bad = 0
for rid, ident, field in want:
    v = now[ident][field]; olds = sorted({r[ident][field] for r in old.values() if ident in r and r[ident][field] != v}); only = set().union(*[runs(x) for x in olds]) if olds else set(); only = {x for x in only if x not in N(v) and x not in ok_text}
    hits = [{"at": ts, "in": k, "words": sorted(x for x in only if x in t)[:3], "count": sum(x in t for x in only)} for ts, k, t in T if any(x in t for x in only)]
    whole = [ts for ts, k, t in T if N(v) in t]; bad += bool(hits)
    if not only: sys.exit("STOP: no older words to look for at %s %s" % (ident, field))
    rep["items"].append({"id": rid, "passage": ident, "field": field, "older_values": len(olds), "older_only_runs_looked_for": len(only), "shown": hits, "words_in_force_shown_whole_first_at": min([x for x in whole if x] or ["shown, but only in records without a time"]) if whole else None}); bad += not whole
named = sorted({p for _, _, a in calls for p in re.findall(r"(?:Matt|campaign|Luke|Mark|Acts|Rom|Rev|Heb)(?:\\\\|/|\\)[\w.\\/-]+\.(?:jsonl?|md|txt|usfm|py|yaml)", a)}); allowed = {k.replace("\\", "/") for k in pins} | {"Matt/review/" + brief.name}
rep["project_files_named_in_its_calls"] = sorted({p.replace("\\\\", "/").replace("\\", "/") for p in named}); rep["files_outside_the_brief"] = [p for p in rep["project_files_named_in_its_calls"] if p not in allowed]
w = [ts for ts, n, a in calls if "check_FC_s" in a and n in ("Write", "Bash", "PowerShell")]; rep["deliverable_written_first_at"] = (min([x for x in w if x]) if any(w) else "written, but only in records without a time") if w else None; rep["tool_calls"] = len(calls)
rep["no_older_words_shown"] = not any(x["shown"] for x in rep["items"]); rep["accepted"] = not bad and not rep["files_outside_the_brief"]
OUT.open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print(json.dumps({k: rep[k] for k in ("no_older_words_shown", "files_outside_the_brief", "deliverable_written_first_at", "accepted")}, ensure_ascii=False)[:900]); print([(x["id"], x["older_values"], x["older_only_runs_looked_for"], len(x["shown"]), x["words_in_force_shown_whole_first_at"]) for x in rep["items"]]); sys.exit(0 if rep["accepted"] else 1)
