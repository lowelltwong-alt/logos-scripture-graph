"""The breaks that the first count (shown_before.v1) listed as drawn first only by readers who had been shown them, and that a later confirm reader, shown none of our breaks, drew itself: listed for the end review as answered, with that reader's own words. Kept out of the routed lists, which ask open questions.
usage: shown_answered.py SHOWN_V1.json SHOWN_NOW.json FINAL_ROWS CONFIRM_DIR OUT.jsonl (create-only)"""
import json, re, sys
from pathlib import Path
v1, now = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3]); R = [json.loads(l) for l in open(sys.argv[3], encoding="utf-8")]; CD = Path(sys.argv[4])
gone = [x for x in v1["drawn_first_only_by_readers_who_had_been_shown_it"] if x["break"] not in {y["break"] for y in now["drawn_first_only_by_readers_who_had_been_shown_it"]}]
pt = lambda s: tuple(map(int, s.split(":")))  # noqa: E731
sp = lambda r: [tuple(map(int, x)) for x in re.findall(r"Matt\.(\d+)\.(\d+)", r["span"])]  # noqa: E731
out = []
for n, x in enumerate(gone, 1):
    a, b = x["break"].split("/"); ids = [r["decision_id"] for r in R if sp(r)[-1] == pt(a) or sp(r)[0] == pt(b)]; ev = []
    for c, info in now["readers"].items():
        if not c.startswith("confirm reader") or info["shown_places"]: continue
        for f in info["division_files"]:
            e = json.load(open(CD / c.split()[-1] / f, encoding="utf-8"))
            for i, p in enumerate(e["passages"]):
                for j, s in enumerate(p.get("starts", [])):
                    if s["at"] == b: ev.append({"reader": c, "file": "Matt/review/r1/confirm/%s/%s" % (c.split()[-1], f), "at": "passages[%d].starts[%d]" % (i, j), "sure": s["sure"], "why": s["why"], "shown_of_ours": "%s of %s" % (info["shown_before"], info["our_breaks_in_its_text"])})
    assert ev, x["break"]
    out.append({"schema": "m8_fable_end_review_item.v1", "book": "Matt", "id": "SHOWN-ANSWERED-%02d" % n, "from": "the orchestrating session, from the count of breaks shown beforehand (decision_trail/readers/shown_before.v1.json listed it; the later counts do not)",
                "ruling": "answered", "status": "answered", "decision_ids": ids,
                "order": "Should there be a break at %s? It was drawn first only by readers who had been shown it, by our mistake (%s). It is answered: %s, shown none of our breaks in its stretch (%s), drew a start at %s in its own division and called it %s: \"%s\"." % (x["break"], ", ".join(sorted(x["drawn_first_by"])), ev[0]["reader"], ev[0]["shown_of_ours"], b, ev[0]["sure"], ev[0]["why"]),
                "evidence": ev, "source": "Matt/decision_trail/readers/shown_before.v1.json; Matt/decision_trail/readers/shown_before.v3.json; " + "; ".join(e["file"] for e in ev)})
Path(sys.argv[5]).open("x", encoding="utf-8", newline="\n").write("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out)); [print(o["id"], o["decision_ids"], o["order"][:260]) for o in out]
