"""Disposition of every entry finding against a rebuilt disputes file, by measured rules; prints what no rule settles.
usage: dispose.py WORKLIST DISPUTES OUT.json"""
import json, re, sys, collections
W = json.load(open(sys.argv[1], encoding="utf-8")); E = {e["decision_id"][-3:]: e for e in json.load(open(sys.argv[2], encoding="utf-8"))["entries"]}
ADJ = {"004", "041", "064", "077", "087", "093", "096", "108", "123", "127", "157", "174"}
def pos(d, pre): return " ".join(p["view"] + " || " + p["evidence"] for p in E[d]["positions"] if p["who"].startswith(pre))
out = []; c = collections.Counter()
for w in W:
    if w["kind"] != "entry": continue
    d = w["decision"]; t = (w["text"] or "").strip(); why = (w["why"] or "") + " " + str(w["record"]); r = None
    wr = pos(d, "the writer"); cf = pos(d, "the confirm reader"); esc = E[d]["escalation"]
    if t and re.search(r"(Back edge, \d+:\d+/\d+:\d+\.|For it:.*)$", t) and not re.search(re.escape(t.rstrip(".")) + r"\.?\s*$", wr) or re.search(r"second rival|cut off|cuts? (?:it|the)|stops (?:after|mid)|mid-thought|first (?:two|three|2|3) sentences", why) and "writer" in why and "[The fix pass later" not in t:
        r = "P1 whole rival and reason"
    elif "since settled: R40-" in t and t not in esc: r = "P7 settled sentence item kept to its own rows"
    elif t.startswith("Sent on to the end review") and "filed under" in esc and re.search(r"asked \(R178-", esc): r = "P9 question with its R178 id and where it is filed"
    elif d in ADJ and re.search(r"\bjudge\b", why) and "asked about the place next to this passage" in json.dumps(E[d], ensure_ascii=False): r = "P11 judge place next to the passage"
    elif re.search(r"confirm|\bC[1-6]\b|\b[EA]\d\d\b", why) and cf and set(w["verses_named"]) and all(v in cf for v in w["verses_named"] if v not in (E[d]["spans"][0],)): r = "P2/P3/P4/P10 confirm reader's marks, doubts and notes"
    elif "fix item" in why and "[The fix pass later changed" in wr: r = "P6 later change marked"
    c[r or "OPEN"] += 1; out.append({**w, "disposition": r or "OPEN"})
json.dump(out, open(sys.argv[3], "x", encoding="utf-8"), ensure_ascii=False, indent=1)
for k_, v in c.most_common(): print(v, k_)
