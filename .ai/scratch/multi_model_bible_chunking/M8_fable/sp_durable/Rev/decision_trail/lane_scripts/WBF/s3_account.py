import sys, re, json, os, unicodedata
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work")
from wlib import *
TIER = r"\((?:MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)"
def ws(s): return re.sub(r"\s+", " ", s).strip()
B = {r["decision_id"]: r for r in rows("before.jsonl")}; A = {r["decision_id"]: r for r in rows("after.jsonl")}
L = json.load(open(os.path.join(WORK, "label_only.v1.json"), encoding="utf-8"))
# parse packets
P = []
for n in (1, 2, 3, 4):
    txt = open(os.path.join(SP, "Rev", "review", "coverage", "WBF", "F_%d.md" % n), encoding="utf-8").read()
    rid = None; cur = None; key = None
    for ln in txt.split("\n"):
        m = re.match(r"## (\d+:\d+) to (\d+:\d+) \((W\d+-\d+)\)", ln)
        if m: rid = m.group(3); vs = m.group(1) + "-" + m.group(2); continue
        m = re.match(r"### (C\d+), field (\w+)", ln)
        if m: cur = {"id": m.group(1), "field": m.group(2), "row": rid, "verses": vs, "packet": n}; P.append(cur); key = None; continue
        m = re.match(r"- (OLD|NEW|Sentence before|Sentence after): (.*)", ln)
        if m and cur is not None: key = m.group(1); cur[key] = m.group(2); continue
        if ln.startswith("## ") or ln.startswith("Greek (") or ln.startswith("- "): key = None; continue
        if key and cur is not None and ln.strip(): cur[key] += "\n" + ln
print("packet changes parsed:", len(P), "ids ok:", [p["id"] for p in P] == ["C%02d" % i for i in range(1, 91)], "per packet", [sum(1 for p in P if p["packet"] == n) for n in (1, 2, 3, 4)])
unlisted = []; missing = []; unequal = []; idxch = 0; fdiff = []
for rid in B:
    for k in B[rid]:
        if B[rid][k] != A[rid][k]:
            if k == "chunk_index_in_book": idxch += 1
            else: fdiff.append((rid, k))
print("fields changed", len(fdiff), "rows changed", len(set(r for r, _ in fdiff)), "index changes", idxch)
# label-only equality after removing tier words
for i, e in enumerate(L):
    o = ws(re.sub(TIER, "", e["old"][0])); nw = ws(re.sub(TIER, "", e["new"][0]))
    o2 = re.sub(r"\s+([,.;:])", r"\1", o); n2 = re.sub(r"\s+([,.;:])", r"\1", nw)
    if o2 != n2: unequal.append((i, e["row_id"], e["field"]))
print("label_only entries", len(L), "unequal after tier removal", len(unequal), unequal[:5])
used_L = set(); used_P = set()
for rid, k in fdiff:
    b = B[rid][k]; a = A[rid][k]
    Ls = [(i, e) for i, e in enumerate(L) if e["row_id"] == rid and e["field"] == k]
    Ps = [p for p in P if p["row"] == rid and p["field"] == k]
    if isinstance(b, list):
        t = list(b)
        for i, e in Ls:
            if t.count(e["old"][0]) == 1: t[t.index(e["old"][0])] = e["new"][0]; used_L.add(i)
            else: missing.append(("L%d" % i, rid, k))
        if Ps: unlisted.append(("packet change on list field", rid, k))
        if t != a: unlisted.append((rid, k, "list residue"))
        continue
    t = b
    for i, e in Ls:
        if t.count(e["old"][0]) >= 1 and e["new"][0] in a: t = t.replace(e["old"][0], e["new"][0], 1); used_L.add(i)
        else: missing.append(("L%d" % i, rid, k))
    for p in Ps:
        if p["OLD"] != "(no such sentence)":
            if p["OLD"] in t and p["NEW"] in a: t = t.replace(p["OLD"], p["NEW"], 1); used_P.add(p["id"])
            else: missing.append((p["id"], rid, k, "old in before: %s new in after: %s" % (p["OLD"] in b, p["NEW"] in a)))
    for p in Ps:
        if p["OLD"] == "(no such sentence)":
            if p["NEW"] in a and p["NEW"] not in b:
                sb = p.get("Sentence before", "(none)")
                if sb != "(none)" and sb in t: t = t.replace(sb, sb + " " + p["NEW"], 1)
                else: t = p["NEW"] + " " + t
                used_P.add(p["id"])
            else: missing.append((p["id"], rid, k, "insert"))
    if t != a:
        if ws(t) == ws(a): unlisted.append((rid, k, "spaces only"))
        else:
            # first point of difference
            j = next((x for x in range(min(len(t), len(a))) if t[x] != a[x]), min(len(t), len(a)))
            unlisted.append((rid, k, "residue at %d: recon[%s] after[%s]" % (j, t[j - 40:j + 60], a[j - 40:j + 60])))
print("label entries applied", len(used_L), "of", len(L), "| packet changes applied", len(used_P), "of", len(P))
print("not applied L:", [i for i in range(len(L)) if i not in used_L][:10], "P:", [p["id"] for p in P if p["id"] not in used_P])
print("missing", missing[:8]); print("unlisted", len(unlisted)); [print("  ", u) for u in unlisted[:8]]
json.dump({"fields_changed": len(fdiff), "rows_changed": len(set(r for r, _ in fdiff)), "index_changes": idxch, "unlisted": [list(u) for u in unlisted], "missing": [list(m) for m in missing], "label_only_unequal": [list(u) for u in unequal], "packet_meta": [{"id": p["id"], "row": p["row"], "verses": p["verses"], "field": p["field"]} for p in P]}, open(os.path.join(WORK, "account.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False)
# 20 label-only samples spread over the book
out = []
for i in range(4, 180, 9):
    e = L[i]; o = e["old"][0]; nw = e["new"][0]
    j = next((x for x in range(min(len(o), len(nw))) if o[x] != nw[x]), 0)
    out.append("#%d %s %s %s\n   NEW: %s\n   OLDTAIL: %s" % (i, e["row_id"], e["verses"], e["field"], nw[:520], o[max(0, j - 30):j + 60]))
open(os.path.join(WORK, "label_sample.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
# packet 4 checks
print("--- p4")
info("22:10 22:16 22:17 22:18 22:19 22:20 22:21".split())
strat(r"cross-tradition|canon", 330)
def sk(s): return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()
print("testify stem:", [v for v in ("22:16", "22:18", "22:19", "22:20") if "μαρτυρ" in sk(RP[v])])
vs = PM.get("sbl_variant_sites"); print("sbl_variant_sites type", type(vs).__name__, len(vs), "18:9/18:10 in:", [x for x in (vs if isinstance(vs, list) else list(vs)) if x in ("Rev.18.9", "Rev.18.10")])
print("cal_no_onset keys", list(PLAN["cal_no_onset"].keys()), "8:2 in verses_web:", any(str(x) in ("Rev.8.2", "8:2") for x in PLAN["cal_no_onset"].get("verses_web", [])), str(PLAN["cal_no_onset"].get("verses_web", ""))[:120])
