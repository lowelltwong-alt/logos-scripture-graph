"""Checks of Matthew's disputes record by script, before any reader reads it: (1) the counts against the campaign's own list of hard decisions, the final rows and the change list; (2) who asked for what: every story sentence that says a reader or side asked for a change, beside who the change list and the readers' own verdicts say asked; (3) "nothing is open" only where the confidence is not held down and nothing was sent on.
usage, from SP: check_record.py DISPUTES.json FINAL_ROWS FIX_LIST OUT.json   (exit 1 on a count that fails or a "nothing open" that may not stand; the who-asked list is for reading by hand)"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, "campaign/decision_index"); import check_minimum_trail as C  # noqa: E402
G = C.G; D = json.load(open(sys.argv[1], encoding="utf-8")); E = D["entries"]; R = {json.loads(l)["decision_id"]: json.loads(l) for l in open(sys.argv[2], encoding="utf-8")}; FI = json.load(open(sys.argv[3], encoding="utf-8"))["items"]
bad, out = [], {}
# (1) counts
ids = [e["decision_id"] for e in E]; out["entries"] = len(E); out["entries_unique"] = len(set(ids))
out["moved"] = sum(e["outcome"].startswith("boundary changed") for e in E); out["judged"] = sum(any("judge" in p["who"] for p in e["positions"]) for e in E)
out["rows_sha256_matches"] = D["rows_sha256"] == __import__("hashlib").sha256(Path(sys.argv[2]).read_bytes()).hexdigest()
refd = {z["n"] for e in E for z in e["before_after"].get("fix_list_items") or []}; hard = set(ids)
need = [i["n"] for i in FI if set("M8-Matt-%s" % r[-3:] if not r.startswith("M8") else r for r in i["rows"] if isinstance(r, str)) & hard and i["n"] not in refd]
out["fix_items"] = len(FI); out["fix_items_in_entries"] = len(refd); out["fix_items_on_hard_rows_not_in_any_entry"] = need
for k, v in (("entries_unique", out["entries"]), ("rows_sha256_matches", True)):
    if out[k] != v: bad.append("count: %s is %s, should be %s" % (k, out[k], v))
if need: bad.append("count: change-list items on hard rows that no entry names: %s" % need[:10])
miss = [d for d in ids if d not in R]; out["entries_not_in_final_rows"] = miss
if miss: bad.append("count: entries for decisions not in the final rows: %s" % miss)
# (2) who asked for what
WHO = (("the Sonnet reader", r"\bSonnet reader\b"), ("the Fable reader", r"\bFable reader\b"), ("both readers", r"\b[Bb]oth (?:blind )?readers\b|\b[Bb]oth of them\b"), ("a confirm reader", r"[Cc]onfirm reader"), ("our side", r"\bour (?:side|own check)\b|\bwriters' side\b"), ("Lowell", r"\bLowell\b|\bthe owner\b"))
ASK = re.compile(r"\b(asked for|asked that|asked to|wanted|called for|proposed|requested)\b")
rows_ask = []
for e in E:
    said = " ".join(z.get("asked_by", "") for z in e["before_after"].get("fix_list_items") or [])
    views = {p["who"].split(",")[0].split(" (")[0]: p.get("view", "") for p in e["positions"]}
    wrong = {w for w, v in views.items() if re.search(r"\bboundary wrong\b|\bchange\b|asked for", v)}
    for s in re.split(r"(?<=[.?!])\s+", e["story"]):
        if not ASK.search(s): continue
        who = [n for n, rx in WHO if re.search(rx, s)]
        if not who: continue
        ok = all((n in said) or (n == "both readers" and "Sonnet" in " ".join(wrong) and "Fable" in " ".join(wrong)) or (n.split()[-2] if n.startswith("the ") else n) in " ".join(wrong) or (n == "our side" and "our own check" in said) for n in who)
        rows_ask.append({"decision_id": e["decision_id"], "names": who, "agrees_with_records": ok, "sentence": s, "change_list_asked_by": said.strip(), "readers_whose_verdict_asked_for_a_change": sorted(wrong)})
out["who_asked_sentences"] = len(rows_ask); out["who_asked_to_read"] = [x for x in rows_ask if not x["agrees_with_records"]]
# (3) nothing open
NOP = re.compile(r"\bnothing (?:is |was |remains )?(?:left )?open\b|\bnothing remains\b|\bno (?:doubt|question) (?:is|remains) open\b|\bnothing is left\b", re.I)
for e in E:
    so = e["still_open"]; conf = e["before_after"].get("confidence_after"); sent = any("sent on" in x for x in e["listed_because"]) or "Sent on to the end review" in e["escalation"]
    if NOP.search(so) and (conf in ("low", "medium_low") or sent): bad.append("nothing open: %s says it, but confidence %s, sent on %s" % (e["decision_id"], conf, sent))
    if not so.strip(): bad.append("nothing open: %s has an empty still_open" % e["decision_id"])
out["nothing_open_entries"] = [e["decision_id"] for e in E if NOP.search(e["still_open"])]
out["failures"] = bad
Path(sys.argv[4]).open("x", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in out.items()}, ensure_ascii=False)); [print("FAIL", b) for b in bad]; sys.exit(1 if bad else 0)
