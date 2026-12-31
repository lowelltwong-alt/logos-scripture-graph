import json, re, collections
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); d = json.load(open("rom_src_cover.json", encoding="utf-8")); out = {}
for lane in ("DTR", "DTR2"):
    use = {}
    for l in (SP / ("Rom/review/BRIEF_%s.md" % lane)).read_text(encoding="utf-8").splitlines():
        m = re.match(r"- `SP\\([^`]+)`: (.*)$", l)
        if m: use[m[1].replace("\\", "/")] = m[2]
    kinds = collections.defaultdict(list)
    for rel, v in d[lane]["per_file"].items():
        u = use.get(rel, "NO USE LINE"); k = "read whole" if re.search(r"read (it )?whole|read every line|read all", u, re.I) and not re.search(r"if you like|only|as needed|look up|consult", u, re.I) else ("if you like / consult / look up" if u != "NO USE LINE" else "NO USE LINE")
        kinds[k].append((v.get("shown_anywhere_pct"), v.get("shown_by_calls_naming_it_pct"), rel, u[:90]))
    out[lane] = {k: sorted(x, key=lambda t: (t[0] is None, t[0] or 0)) for k, x in kinds.items()}
    for k, x in kinds.items():
        vals = [t[0] for t in x if t[0] is not None]; print(lane, k, "files", len(x), "least", min(vals) if vals else None, "under99", sum(v < 99 for v in vals))
json.dump(out, open("rom_src_cover_by_use.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for lane in ("DTR", "DTR2"):
    for t in out[lane].get("read whole", [])[:8]: print(" ", lane, t[0], t[1], t[2][:70], "|", t[3][:60])
