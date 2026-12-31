# PB W7: assemble the ruling from the saved fragments.  usage: s07_build.py diag | build | peek FILE KEY... [--cap N]
import json, os, re, sys, hashlib, subprocess, importlib.util, collections

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W7"
WORK = os.path.join(OUT, "work")
ROWS_REL = "Rev/writer_landed/W7/W7_rows.jsonl"
ROWS_SHA = "bd314dc22277ad7b6bb473d59c0770ccec19f0fe8fc70174e36b97c5dbc5a629"
LANES = ["L1", "L1F", "L2", "L2O"]
ROW_IDS = ["W7-%03d" % i for i in range(1, 16)]
ATTEMPT = "rev_review_pb_w7_a1"
STRFIELDS = ("boundary_rationale", "strongest_rejected_alternative", "device_notes")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rb(p):
    with open(p, "rb") as f:
        return f.read()


def jl(p):
    return json.loads(rb(p).decode("utf-8"))


def wr(p, text):
    b = text.encode("utf-8")
    assert b"\r" not in b
    with open(p, "wb") as f:
        f.write(b)
    return sha(b)


spec = importlib.util.spec_from_file_location("rev_lib", os.path.join(SP, r"Rev\tools\rev_lib.py"))
rev_lib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rev_lib)
WIT = rev_lib.load_witnesses()
RP, SBL, WEB = WIT["rp"], WIT["sbl"], WIT["web"]

PINS = jl(os.path.join(WORK, "pins.json"))
PIN = {os.path.basename(p["path"]): p for p in PINS}
LENS = {ln: jl(os.path.join(SP, r"Rev\review\landed\lens_%s_W7.json" % ln)) for ln in LANES}
F = {}
for ln in LANES:
    for f in LENS[ln]["findings"]:
        F[f["id"]] = (ln, f)
FRAGS = [jl(os.path.join(WORK, "frag_%s.json" % r)) for r in ROW_IDS]
BASE = rb(os.path.join(SP, ROWS_REL.replace("/", "\\")))
assert sha(BASE) == ROWS_SHA and b"\r" not in BASE

PH = re.compile(r"\{\{(rp|sbl):(\d+)\.(\d+):(\d+)-(\d+)\}\}")


def fill(s):
    def sub(m):
        src = RP if m.group(1) == "rp" else SBL
        line = src[(int(m.group(2)), int(m.group(3)))]
        piece = " ".join(line.split(" ")[int(m.group(4)):int(m.group(5)) + 1])
        assert piece and piece in line
        return piece
    return PH.sub(sub, s) if isinstance(s, str) else s


def resolve(c):
    if "use" in c:
        ln, f = F[c["use"]]
        ec = f["exact_correction"]
        fld = ec.get("field", f["field"])
        assert fld == c["field"] and f["row_id"] == c["row_id"], ("field/row mismatch", c["key"], fld)
        return ec["old"], ec["new"]
    return fill(c["old"]), fill(c["new"])


def apply_all():
    """Mirror of apply_part_ruling.apply: returns (result bytes, corrections resolved, problems, rows by id)."""
    lines = BASE.decode("utf-8").split("\n")
    trail = lines and lines[-1] == ""
    body = lines[:-1] if trail else lines
    rows = [json.loads(x) for x in body]
    ids = [r["decision_id"] for r in rows]
    out, problems = [], []
    n = 0
    for fr in FRAGS:
        for c in fr.get("corrections", []):
            n += 1
            old, new = resolve(c)
            r = rows[ids.index(c["row_id"])]
            v = r[c["field"]]
            if c["field"] == "span":
                problems.append("%s: span" % c["key"])
                continue
            if isinstance(v, str) and isinstance(old, str):
                k = v.count(old) if old else 0
                if k != 1 or not isinstance(new, str):
                    problems.append("%s: old matches %d times" % (c["key"], k))
                    continue
                r[c["field"]] = v.replace(old, new, 1)
            else:
                if v != old:
                    problems.append("%s: old is not the whole value" % c["key"])
                    continue
                r[c["field"]] = new
            for q in c.get("web_quotes", []):
                if q["text"] not in WEB[tuple(q["verse"])] or q["text"] not in r[c["field"]]:
                    problems.append("%s: web quote not found" % c["key"])
            body[ids.index(c["row_id"])] = json.dumps(r, ensure_ascii=False)
            out.append({"n": n, "key": c["key"], "row_id": c["row_id"], "field": c["field"], "old": old, "new": new,
                        "from_findings": c["from_findings"], "reason": c["reason"]})
    res = ("\n".join(body) + ("\n" if trail else "")).encode("utf-8")
    return res, out, problems, dict(zip(ids, rows))


def base_rows():
    return {json.loads(x)["decision_id"]: json.loads(x) for x in BASE.decode("utf-8").split("\n") if x.strip()}


def span_of(f, rows):
    ec = f.get("exact_correction")
    if not ec:
        return None
    fld = ec.get("field", f["field"])
    v = rows[f["row_id"]].get(fld)
    if isinstance(v, str) and isinstance(ec.get("old"), str):
        p = v.find(ec["old"])
        return (p, p + len(ec["old"])) if p >= 0 else None
    return None


def all_rulings():
    out = []
    for fr in FRAGS:
        for r in fr["rulings"]:
            out.append((fr["row_id"], r))
    return out


def diag():
    L = []
    P = lambda *a: L.append(" ".join(str(x) for x in a))
    rows = base_rows()
    res, corr, problems, after = apply_all()
    P("## corrections resolved:", len(corr), "| problems:", problems, "| result sha:", sha(res), "| bytes", len(res))
    per = collections.Counter(c["row_id"] for c in corr)
    P("   per row:", dict(per))
    lists = collections.Counter(c["row_id"] for c in corr if not isinstance(c["old"], str))
    P("   list corrections per row:", dict(lists))
    RU = all_rulings()
    P("## rulings:", len(RU), "| findings in lenses:", len(F), "| missing:", sorted(set(F) - {r["finding_id"] for _, r in RU}))
    P("   by disposition:", dict(collections.Counter(r["disposition"] for _, r in RU)))
    P("   by lane x disposition:", dict(collections.Counter(r["lane"] + ":" + r["disposition"] for _, r in RU)))
    P("## END-REVIEW rulings (id | row | lens kind | lens tier-class | has exact text | field)")
    for rid, r in RU:
        if r["disposition"] == "for_fable_end_review":
            f = F[r["finding_id"]][1]
            P("  ", r["finding_id"], "|", rid, "|", f["kind"], "|", f["tier"], "|", bool(f.get("exact_correction")), "|", f["field"],
              "|", r["reason"][:110].replace("\n", " "))
    P("## DISMISSED rulings")
    for rid, r in RU:
        if r["disposition"] == "dismissed":
            f = F[r["finding_id"]][1]
            P("  ", r["finding_id"], "|", rid, "|", f["kind"], "|", f["tier"], "|", f["field"], "|", r["reason"][:110])
    P("## L2 / L2O findings: pairing on the same row and field (ov = overlapping spans)")
    manual = {}
    for fr in FRAGS:
        for x in fr.get("layer_rulings", []):
            for fid in x.get("finding_ids", []):
                manual.setdefault(fid, []).append(x["what"] + "/" + x["ruling"])
    disp = {r["finding_id"]: r for _, r in RU}
    for ln, other in (("L2", "L2O"), ("L2O", "L2")):
        for f in LENS[ln]["findings"]:
            sp = span_of(f, rows)
            fld = (f.get("exact_correction") or {}).get("field", f["field"])
            mates = []
            for g in LENS[other]["findings"]:
                gf = (g.get("exact_correction") or {}).get("field", g["field"])
                if g["row_id"] == f["row_id"] and gf == fld:
                    gs = span_of(g, rows)
                    ov = bool(sp and gs and sp[0] < gs[1] and gs[0] < sp[1])
                    mates.append(g["id"].replace(other + "-W7-", "") + ("(ov)" if ov else ""))
            d = disp[f["id"]]
            P("  ", f["id"], "|", f["row_id"][3:], "|", fld[:14], "|", f["kind"][:4], f["tier"], "|", d["disposition"][:6], d.get("ref"),
              "| mates:", ",".join(mates) or "-", "| manual:", ";".join(manual.get(f["id"], [])) or "-")
    P("## LAYER records that are not HOLDS or carry a finding id")
    for ln in ("L2", "L2O"):
        for rc in LENS[ln]["rows_checked"]:
            for x in rc.get("layer_recheck", []):
                if x.get("verdict") != "HOLDS" or x.get("finding_id"):
                    P("  ", ln, rc["row_id"], x.get("verdict"), x.get("finding_id"), "| tok", ",".join(x.get("tokens", []))[:90],
                      "| manual:", ";".join(manual.get(x.get("finding_id"), [])) or "-")
    P("## manual layer rulings:", sum(len(fr.get("layer_rulings", [])) for fr in FRAGS))
    for fr in FRAGS:
        for x in fr.get("layer_rulings", []):
            P("  ", x["row_id"], x["lane"], x["what"], x["ruling"], x["finding_ids"], "|", x["claim"][:70])
    P("## seam decisions:", [k for fr in FRAGS for k in fr.get("seam_decisions", {})])
    P("## end_review in fragments:", [(fr["row_id"], x.get("rule"), x.get("tokens")) for fr in FRAGS for x in fr.get("end_review", [])])
    P("## unresolved in fragments:", sum(len(fr.get("unresolved_uncertainty", [])) for fr in FRAGS))
    P("## verification entries:", sum(len(fr.get("verification", [])) for fr in FRAGS), "| those promising a final check:")
    for fr in FRAGS:
        for v in fr.get("verification", []):
            if "final" in v["how"]:
                P("  ", fr["row_id"], "|", v["claim"], "|", v["how"])
    P("## placeholder test: RP 16:18 tokens 0-1 =", json.dumps(fill("{{rp:16.18:0-1}}"), ensure_ascii=True)[:80],
      "| SBL 16:18 tokens 0-1 has sign:", any(0x2E00 <= ord(ch) <= 0x2E0F for ch in " ".join(SBL[(16, 18)].split(" ")[:2])),
      "| equal ignoring case:", " ".join(SBL[(16, 18)].split(" ")[:2]).lower() == fill("{{rp:16.18:0-1}}").lower())
    P("## refs entry type:", type(rows["W7-015"]["boundary_evidence_refs"][0]).__name__,
      json.dumps(rows["W7-015"]["boundary_evidence_refs"][3], ensure_ascii=True)[:200])
    P("## reason lengths: min", min(len(r["reason"]) for _, r in RU), "| any reason holding Greek:",
      [r["finding_id"] for _, r in RU if re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", json.dumps(r, ensure_ascii=False))])
    wr(os.path.join(WORK, "diag.txt"), "\n".join(L) + "\n")
    print("wrote diag.txt lines", len(L), "| problems", len(problems))


def peek(args):
    cap = 1200
    if "--cap" in args:
        cap = int(args[args.index("--cap") + 1])
        args = args[:args.index("--cap")]
    node = jl(os.path.join(WORK, args[0]))
    for k in args[1:]:
        node = node[int(k)] if isinstance(node, list) else node[k]
    if isinstance(node, dict):
        print("dict keys:", list(node)[:60])
    elif isinstance(node, list):
        print("list len", len(node))
    s = json.dumps(node, ensure_ascii=False)
    with open(os.path.join(WORK, "peek.txt"), "wb") as f:
        f.write((s[:cap] + "\n").encode("utf-8"))
    print("peek.txt chars", min(len(s), cap), "of", len(s))


if __name__ == "__main__":
    if sys.argv[1] == "diag":
        diag()
    elif sys.argv[1] == "peek":
        peek(sys.argv[2:])
    elif sys.argv[1] == "build":
        import s08_final
        s08_final.main(sys.modules[__name__])
