"""One plain sentence for every entry whose edge had been shown to the two blind readers before their own division; and the sentence for 151, where the confirm reader's own mark at 23:16 is cited and the plan's witness section, which it had read, names 23:16.
v2 (mk_seen_note_v2.py): every way the break had been shown is named. usage: seen_note.v2.py SEEN.json ROWS OUT.json"""
import json, re, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))["readers"]; A, B = d["blind Sonnet reader"]["shown_places"], d["blind Fable reader"]["shown_places"]; assert set(A) == set(B)
W3 = [({"context", "ends"}, "a page of their text began or ended there"), ({"list"}, "their list of pages named it"), ({"named", "plan"}, "their instructions named its first verse")]
def how(w):
    ks = [s for z, s in W3 if z & set(w)]
    if ks == ["their instructions named its first verse"]: return "their instructions named the verse because its number differs between the editions"
    return ks[0] if len(ks) == 1 else ", ".join(ks[:-1]) + " and " + ks[-1]
o = {}
for l in open(sys.argv[2], encoding="utf-8"):
    r = json.loads(l); a = ["%s:%s" % x for x in re.findall(r"\.(\d+)\.(\d+)", r["span"])]; pl = [p for p in A if p.split("/")[1] == a[0] or p.split("/")[0] == a[-1]]
    if not pl: continue
    H = {p: how(set(A[p]) | set(B[p])) for p in pl}
    if len(pl) == 1: s = "The break at %s had been shown to both readers before they made their own division, by our mistake: %s." % (pl[0], H[pl[0]])
    elif len(set(H.values())) == 1: s = "The breaks at %s and %s had been shown to both readers before they made their own division, by our mistake: %s." % (*pl, H[pl[0]].replace("a page of their text began or ended there", "pages of their text began or ended there"))
    else: s = "The breaks at %s and %s had been shown to both readers before they made their own division, by our mistake: at %s, %s; at %s, %s." % (pl[0], pl[1], pl[0], H[pl[0]], pl[1], H[pl[1]])
    o[r["decision_id"]] = {"places": pl, "sentence": s}
json.dump(o, open(sys.argv[3], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(len(o)); [print(k[-3:], v["sentence"]) for k, v in o.items()]
