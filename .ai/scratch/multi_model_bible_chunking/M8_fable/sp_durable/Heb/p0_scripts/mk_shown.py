"""How much of each passage's Byzantine text each confirm reader's tools showed it. usage: mk_shown.py HEB_FOLDER RECORDS_FOLDER C3_RECORD OUT.json"""
import importlib.util, json, re, sys
from pathlib import Path
H, A = Path(sys.argv[1]), Path(sys.argv[2]); s = importlib.util.spec_from_file_location("cov", H / "freeze/read_coverage_2026-12-21/read_coverage_heb.py"); T = importlib.util.module_from_spec(s); s.loader.exec_module(T); V = {u: t for u, e, t in T.verses(H) if e == "RP Greek"}; order = list(V); out = {}
rec = {"C1": (A / "agent-aa00ae234a92f19d5.jsonl", "C1/confirm_C1.json"), "C2": (A / "agent-ab81177d80808d968.jsonl", "C2/confirm_C2.json"), "C3": (Path(sys.argv[3]), None)}; tot = {}
for n, (p, c) in rec.items():
    seen = []
    for l in p.open(encoding="utf-8"):
        m = (json.loads(l).get("message") or {}).get("content")
        for b in m if isinstance(m, list) else []:
            if b.get("type") == "tool_result": t = b.get("content"); t = t if isinstance(t, str) else "\n".join(x.get("text", "") for x in t or [] if isinstance(x, dict)); seen.append(T.norm(re.sub(r"(?m)^ *\d+[\t\u2192]", "", t)))  # the Read tool's line numbers fall inside wrapped lines
    al = "\n".join(seen); c = H / "decision_trail/readers" / c if c else H / "freeze/confirm_C3_2026-12-21/confirm_C3.json"; o = out[n] = {}; a = b_ = 0
    for r in json.loads(c.read_text(encoding="utf-8"))["rows"]:
        x, y = r["span"].split("-"); q = [z for v in order[order.index(x):order.index(y) + 1] for z in T.pieces(V[v])]; h = sum(len(z) for z in q if z in al); k = sum(map(len, q)); a += h; b_ += k; o[r["decision_id"][7:]] = "%.0f%%" % (100 * h / k)
    tot[n] = "%.1f%%" % (100 * a / b_)
Path(sys.argv[4]).write_bytes((json.dumps({"schema": "m8_heb_shown_to_confirm_readers.v1", "what": "The share of each passage's Byzantine text that stands in the reader's own tool results. It measures what was shown, not what was weighed.", "all_its_passages": tot, "byzantine_text_by_passage": out}, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(tot, {n: sorted(set(v.values()))[:8] for n, v in out.items()})
