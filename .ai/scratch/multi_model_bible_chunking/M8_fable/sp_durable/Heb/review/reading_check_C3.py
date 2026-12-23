"""Was confirm reader C3 shown its packets, whole and in order? Read from the harness record, never from what the reader says. It counts only what tools returned.
Four shares, each on its own, must reach 99%: the rows (every string of every field), RP, SBLGNT and WEB (every verse of the rows judged). The changes must reach 99% too.
ORDER: for each group, the file edges_GNN.json must have been written before the first tool result that holds a piece found only in that group's rows (not in another row, a verse or the strategy). The saved edges file must agree with the final record.
It shows what was displayed and when, never whether it was weighed.
usage: reading_check_C3.py RECORD.jsonl HEB_FOLDER ROWS.jsonl CHANGES.json COVERAGE_TOOL OUT.json [--record-json CONFIRM.json] [--cut GROUP] ; exit 0 only if all hold"""
import importlib.util, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
def tool(p): s = importlib.util.spec_from_file_location("cov", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def events(rec):
    """(kind, text) in order: 'use' = what the reader asked for, 'result' = what came back."""
    out = []
    for line in rec.split("\n"):
        try: r = json.loads(line)
        except ValueError: continue
        c = (r.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if not isinstance(b, dict): continue
            if b.get("type") == "tool_use": out.append(("use", json.dumps(b.get("input"), ensure_ascii=False)))
            if b.get("type") == "tool_result":
                t = b.get("content"); t = t if isinstance(t, str) else "\n".join(x.get("text", "") for x in t or [] if isinstance(x, dict)); out.append(("result", re.sub(r"(?m)^ *\d+[\t\u2192]", "", t)))
    return out


def check(M, rec, H, rows, C, cut=None):
    ev = events(rec); ids = [x["decision_id"] for x in C["rows_to_check"]]; R = {r["decision_id"]: r for r in rows}
    if cut:  # planted: this group's rows came back cut in half
        n = next(i for i, (k, t) in enumerate(ev) if k == "result" and "# Group %02d, the rows whole" % cut in t); ev[n] = ("result", ev[n][1][:len(ev[n][1]) // 2])
    norm = [(k, M.norm(t)) for k, t in ev]; seen = "\n".join(t for k, t in norm if k == "result"); vs = M.verses(H); order = [u for u, e, t in vs if e == "RP Greek"]; at = {u: i for i, u in enumerate(order)}; mine = set()
    for x in C["rows_to_check"]: s = x["span"].split("-"); mine |= set(order[at[s[0]]:at[s[-1]] + 1])
    J = [("rows", M.rowitems([R[d] for d in ids])), ("changes", [("change %d" % x["change"], k, x[k]) for x in C["changes"] for k in ("before", "after")])] + [(e, [v for v in vs if v[1] == e and v[0] in mine]) for e in ("RP Greek", "SBLGNT Greek", "WEB English")]; out = {"shares": {}, "unseen": {}, "order": {}}
    for name, items in J:
        T, un = M.measure(items, seen); a, b = T[("all",)]; out["shares"][name] = round(b / a, 4) if a else 0.0; out["unseen"][name] = sorted({"%s | %s" % (u, p) for u, p, x in un})
    P = {d: set(p for u, f, s in M.rowitems([R[d]]) for p in M.pieces(s)) for d in ids}; whole = {d: " \n ".join(M.norm(s) for u, f, s in M.rowitems([R[d]])) for d in R}
    text = " ".join(M.norm(t) for u, e, t in vs) + " \n " + M.norm((H / "book_strategy_Heb.md").read_text(encoding="utf-8"))  # the brief tells the reader to read parts of the strategy: its words prove nothing about a row
    for g, G in enumerate(C["groups"], 1):
        rest = " \n ".join(v for d, v in whole.items() if d not in G); own = [p for d in G for p in P[d] if p not in rest and p not in text]; first = next((i for i, (k, t) in enumerate(norm) if k == "result" and any(p in t for p in own)), None)
        saved = next((i for i, (k, t) in enumerate(ev) if k == "use" and "edges_G%02d.json" % g in t and all(d in t for d in G)), None); txt = next((i for i, (k, t) in enumerate(ev) if k == "result" and "# Group %02d, the text" % g in t), None)
        out["order"]["G%02d" % g] = {"text_shown": txt, "edges_saved": saved, "rows_first_shown": first, "ok": None not in (txt, saved, first) and txt < saved < first}
    out["under_99"] = [k for k, v in out["shares"].items() if v < 0.99]; out["out_of_order"] = [k for k, v in out["order"].items() if not v["ok"]]; out["pass"] = not out["under_99"] and not out["out_of_order"]; return out


if __name__ == "__main__":
    a = sys.argv[1:]; opt = lambda k: a[a.index(k) + 1] if k in a else None; rec, H, rowsf, chf, cov, outf = a[:6]; M = tool(cov); C = json.loads(Path(chf).read_text(encoding="utf-8")); rows = [json.loads(l) for l in Path(rowsf).read_text(encoding="utf-8").split("\n") if l]
    o = check(M, Path(rec).read_bytes().decode("utf-8"), Path(H), rows, C, int(opt("--cut")) if opt("--cut") else None)
    if opt("--record-json"):
        p = Path(opt("--record-json")); J = json.loads(p.read_text(encoding="utf-8")); E = {}
        for g in range(1, len(C["groups"]) + 1):
            e = json.loads((p.parent / "work" / ("edges_G%02d.json" % g)).read_text(encoding="utf-8")); e = e if isinstance(e, list) else e.get("rows") or e.get("edges") or [dict(v, decision_id=k) for k, v in e.items() if isinstance(v, dict)]
            for x in e: E[x["decision_id"]] = {k: x[k] for k in ("opening", "closing")}
        o["edges_differ_from_saved"] = [x["decision_id"] for x in J["rows"] if x.get("edge_from_text") != E.get(x["decision_id"])]; o["pass"] = o["pass"] and not o["edges_differ_from_saved"]
    Path(outf).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("PASS" if o["pass"] else "REFUSED", o["shares"], "| out of order:", o["out_of_order"], "| edges differ:", o.get("edges_differ_from_saved")); [print("  unseen", k, v[:8]) for k, v in o["unseen"].items() if v]; sys.exit(0 if o["pass"] else 1)
