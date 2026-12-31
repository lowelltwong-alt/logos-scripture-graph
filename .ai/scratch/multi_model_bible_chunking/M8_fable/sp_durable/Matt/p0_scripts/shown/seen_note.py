"""One plain sentence for every entry whose edge had been shown to the two blind readers before their own division; and the sentence for 151, where the confirm reader's own mark at 23:16 is cited and the plan's witness section, which it had read, names 23:16.
usage: seen_note.py SEEN.json ROWS OUT.json"""
import json, re, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))["readers"]; A, B = d["blind Sonnet reader"]["shown_places"], d["blind Fable reader"]["shown_places"]; assert set(A) == set(B)
how = lambda w: "a page of their text began or ended there" if {"context", "ends"} & set(w) else "their list of pages named it" if "list" in w else "their instructions named the verse because its number differs between the editions"
o = {}
for l in open(sys.argv[2], encoding="utf-8"):
    r = json.loads(l); a = ["%s:%s" % x for x in re.findall(r"\.(\d+)\.(\d+)", r["span"])]; pl = [p for p in A if p.split("/")[1] == a[0] or p.split("/")[0] == a[-1]]
    if not pl: continue
    H = {p: how(set(A[p]) | set(B[p])) for p in pl}
    if len(pl) == 1: s = "The break at %s had been shown to both readers before they made their own division, by our mistake: %s." % (pl[0], H[pl[0]])
    elif len(set(H.values())) == 1: s = "The breaks at %s and %s had been shown to both readers before they made their own division, by our mistake: %s." % (*pl, H[pl[0]].replace("a page of their text began or ended there", "pages of their text began or ended there"))
    else: s = "The breaks at %s and %s had been shown to both readers before they made their own division, by our mistake: %s at the first, and %s at the second." % (*pl, H[pl[0]].replace(" there", "").replace(" it", " it"), H[pl[1]].replace(" there", ""))
    o[r["decision_id"]] = {"places": pl, "sentence": s}
json.dump(o, open(sys.argv[3], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(len(o)); [print(k[-3:], v["sentence"]) for k, v in o.items()]
