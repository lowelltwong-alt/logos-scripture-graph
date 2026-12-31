"""mark_dispositions.v1.json for Matthew: what became of each of the 173 marks the record readers left (decision_trail/readers/batch_inventory.v1.json), by script over filed files only.
 grade thin -> its end-review item (addendum_4 THIN-NN) and any FC item on it (addendum_5 FCTHIN-NN);
 row statements -> the fix item of FIX_LIST.b1-b8 that names the reader and the row, and the FC R item on that row;
 story marks -> the corrections.v13 sentences whose finding names this reader and decision, the worklist state of each quoted text, and the FC S items on that decision;
 entry marks -> dispose_final1's disposition of each finding, and the FC E items on that decision; an OPEN finding is settled by those FC E items (mk_confirm_packets.v4 built E items from its open
   tests), and every version of its text test in open_tests_all.json, run here on the installed entries, is recorded beside it for information only;
 front faults -> the worklist state of each finding (K65 also its end-review item CAPITALS-02).
Every FC verdict other than true is followed to what was done with it: corrections.v14/v15 (finding names the FC item), addendum_5 (from names it), FIX_LIST item 148 (R010), provenance_check_13 (PASS),
or the course C sitting 4 list (shown again once Lowell decides). A mark is 'settled' when all its findings are settled and none of its FC follow-ups waits; 'end review' when an end-review item holds it open.
usage: gen_dispositions.py SP_MATT OUT.json (create-only)"""
import hashlib, json, re, sys
from collections import Counter
from pathlib import Path
B = Path(sys.argv[1]); J = lambda p: json.load(open(B / p, encoding="utf-8")); JL = lambda p: [json.loads(l) for l in (B / p).read_text(encoding="utf-8").splitlines() if l.strip()]; H = lambda p: hashlib.sha256((B / p).read_bytes()).hexdigest()
F = {"inventory": "decision_trail/readers/batch_inventory.v1.json", "addendum_4": "fable_end_review/routed_items.addendum_4.jsonl", "addendum_5": "fable_end_review/routed_items.addendum_5.jsonl", "fix_list": "review/r1/FIX_LIST.b1-b8.json",
     "v13": "decision_trail/stories/corrections.v13.json", "v14": "decision_trail/stories/corrections.v14.json", "v15": "decision_trail/stories/corrections.v15.json", "worklist": "decision_trail/readers/fixconf/worklist_final1.json",
     "dispose": "decision_trail/readers/fixconf/dispose_final1.json", "open_tests": "decision_trail/readers/fixconf/open_tests_all.json", "items": "decision_trail/readers/fixconf/packets.v1/items.json",
     "provenance": "decision_trail/readers/FC/provenance_check_13.v1.json", "fc_s4": "decision_trail/readers/FC/s4/fc_verdicts_FC_s4.json", "addendum_6": "fable_end_review/routed_items.addendum_6.jsonl", "r010_marks": "decision_trail/readers/FC/s4/r010_marks_check.v1.json", "disputes": "disputes.json", **{"fc_s%d" % n: "decision_trail/readers/FC/s%d/fc_verdicts_FC_s%d.json" % (n, n) for n in (1, 2, 3)}}
INV = J(F["inventory"])["items"]; A4 = JL(F["addendum_4"]); A5 = JL(F["addendum_5"]) + JL(F["addendum_6"]); D4 = J(F["fc_s4"]); V4 = {v["id"]: v["verdict"] for v in (D4.get("verdicts") or D4.get("items") or D4)}; RM = J(F["r010_marks"])["verdict"]; FL = J(F["fix_list"])["items"]; V13 = J(F["v13"])["corrections"]; V14 = J(F["v14"])["corrections"]; V15 = J(F["v15"])["corrections"]
WL = J(F["worklist"]); DS = J(F["dispose"]); OT = J(F["open_tests"]); IT = {x["id"]: x for x in J(F["items"])}; PROV = {r["id"] for r in J(F["provenance"])["items"]} if J(F["provenance"])["verdict"] == "PASS" else set()
E = {e["decision_id"][-3:]: e for e in J(F["disputes"])["entries"]}; V = {}
for n in (1, 2, 3):
    D = J(F["fc_s%d" % n]); [V.__setitem__(v["id"], (n, v["verdict"])) for v in (D.get("verdicts") or D.get("items") or D)]
S4 = ["R010", "S069", "S070", "S071", "S114", "S146", "E230", "E237"]  # course C, the orchestrating session's ruling of 2026-12-22
def follow(i):
    w = [c["decision"] + " " + c["field"] for c in V14 + V15 if re.search(r"\bitem %s\b" % i, c.get("finding", ""))]; out = ["story corrected (%s): %s" % ("corrections.v14/v15", "; ".join(w))] if w else []
    out += ["end review: %s" % x["id"] for x in A5 if re.search(r"\bitem %s\b" % i, x["from"])]
    out += ["row fixed: fix item %s" % x["n"] for x in FL if re.search(r"\bitem %s\b" % i, x.get("wrong", ""))]
    if i in PROV: out.append("checked byte for byte: provenance_check_13 PASS")
    if i in S4:
        v4 = V4[i]; out.append("sitting 4 (matt_fixconf_FC_a1#e4): %s" % v4)
        if i == "R010" and v4 == "cannot_tell": out.append("its marks claims checked by script: r010_marks_check %s" % RM)
        if v4 == "false": out += ["end review: %s" % x["id"] for x in A5 if x["id"].startswith("FCPOS") and "M8-Matt-" + IT[i]["decision"] in x["decision_ids"]]
    return list(dict.fromkeys(out))  # v5: one line per follow-up
def fc(d, cls):
    r = []
    for i, x in IT.items():
        if x["decision"] == d and i[0] in cls:
            n, v = V[i]; f = follow(i) if v != "true" else []; r.append({"item": i, "sitting": n, "verdict": v, "follow_up": f, "waits": False, "unhandled": v != "true" and not f})
    return r
OPEN = [x for x in DS if x["disposition"] == "OPEN"]
def otests(k):
    r = []
    for n, d, f, rx, why in OT:
        if re.fullmatch(r"%d[a-z]?" % k, str(n)): t = " ".join(json.dumps(E[d].get(z), ensure_ascii=False) for z in f.split("|")); r.append({"n": n, "fields": f, "pass_now": bool(re.search(rx, t, re.S)), "meaning": why})
    return r
GONE = {"quoted_text_gone", "false_text_gone"}; out = []; tally = Counter()
for n, x in enumerate(INV, 1):
    d = (x.get("decision_id") or "")[-3:] or None; k, m, L = x["kind"], x["mark"], x["lane"]; rec = {"n": n, "lane": L, "decision": d, "kind": k, "mark": m, "findings": [], "fc": [], "end_review": []}
    if k == "grade":
        th = [y["id"] for y in A4 if y["id"].startswith("THIN-") and y["decision_ids"] == ["M8-Matt-" + d] and L in y["from"]]; rec["end_review"] = th + [y["id"] for y in A5 if y.get("linked_item") in th]; rec["fc"] = fc(d, "A")
    elif k == "row_statements_false":
        fx = [y["n"] for y in FL if "M8-Matt-" + d in y["rows"] and re.search(r"\b%s\b" % L, y.get("wrong", ""))]; rec["findings"] = [{"fix_items": fx, "settled": bool(fx)}]; rec["fc"] = fc(d, "R")
    elif k in ("story", "entry", "front_faults"):
        wl = [w for w in WL if w["lane"] == L and w["kind"] == k and (w.get("decision") or None) == d]
        if d: rec["fc"] = fc(d, "S" if k == "story" else "E")
        fcE = rec["fc"] and not any(z["unhandled"] for z in rec["fc"])
        for w in wl:
            f = {"text": w["text"][:160], "state": w["state"]}
            if k == "story": f["v13"] = [c["field"] for c in V13 if c.get("finding", "").startswith("%s on M8-Matt-%s" % (L, d))]; f["settled"] = w["state"] in GONE or bool(f["v13"]) or w["state"] == "no_quote"
            elif k == "entry":
                ds = [y for y in DS if y["lane"] == L and y["decision"] == d and y["text"] == w["text"]]; f["disposition"] = ds[0]["disposition"] if ds else None
                if ds and ds[0]["disposition"] == "OPEN": f["open_tests"] = otests(OPEN.index(ds[0])); f["settled_by"] = "FC E items on this decision: " + ", ".join("%s %s" % (z["item"], z["verdict"]) for z in rec["fc"]); f["settled"] = bool(fcE)
                else: f["settled"] = bool(ds) or w["state"] in GONE
            else: f["settled"] = w["state"] in GONE
            rec["findings"].append(f)
        if k == "front_faults" and L == "K65": rec["end_review"] = [y["id"] for y in A4 if y["id"] == "CAPITALS-02"]
    fs = rec["findings"]; waits = any(z["waits"] for z in rec["fc"]); unh = any(z["unhandled"] for z in rec["fc"])
    rec["status"] = "end review" if rec["end_review"] and k == "grade" else ("unrouted" if k != "grade" and not fs else ("unsettled" if not all(z.get("settled") for z in fs) or unh else ("settled; an FC follow-up waits on sitting 4" if waits else "settled")))
    if k == "front_faults" and rec["end_review"]: rec["status"] += "; also in the end review (%s)" % ", ".join(rec["end_review"])
    tally[rec["status"]] += 1; out.append(rec)
reached = {z["item"] for r in out for z in r["fc"]}; NM = []
for i in sorted(IT):
    if i not in reached: n, v = V[i]; f = follow(i) if v != "true" else []; NM.append({"item": i, "decision": IT[i]["decision"], "sitting": n, "verdict": v, "follow_up": f, "unhandled": v != "true" and not f})
tally["FC items no mark reaches"] = len(NM); tally["of them other than true"] = sum(z["verdict"] != "true" for z in NM); tally["of them without a follow-up"] = sum(z["unhandled"] for z in NM)
rep = {"schema": "m8_mark_dispositions.v1", "book": "Matt", "rule": __doc__.split("usage:")[0].strip() + " FC items that no mark reaches are listed apart (fc_not_on_a_mark), each other-than-true verdict with its follow-up.", "inputs": {k: {"path": p, "sha256": H(p)} for k, p in F.items()}, "tally": dict(tally), "marks": out, "fc_not_on_a_mark": NM}
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print(len(out), dict(tally))
for r in out:
    if r["status"] in ("unrouted", "unsettled"): print(" ", r["n"], r["lane"], r["decision"], r["kind"], r["mark"], "| findings", [(z.get("state"), z.get("disposition")) for z in r["findings"]][:3], "| unhandled FC", [z["item"] for z in r["fc"] if z["unhandled"]])
