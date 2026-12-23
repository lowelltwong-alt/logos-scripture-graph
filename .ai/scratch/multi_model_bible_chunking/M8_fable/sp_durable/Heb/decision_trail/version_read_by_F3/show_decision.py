#!/usr/bin/env python3
"""Read the M8 decision index. Read-only.

  show_decision.py --unit M8-Song-025          one passage on one page: is it settled, the story, who decided, the other way
  show_decision.py --verse Isa.53.1            the same, for the passage that holds a verse
  show_decision.py --unit M8-Song-025 --trail  every recorded step of it, with the writer's full reason
  show_decision.py --hardest 10 [--book Dan]   the hardest units, in one book or across M8
  show_decision.py --language [--book John]    units with a recorded or mentioned language question
  show_decision.py --find "inclusio" [--book Song] [--stage ruling]   search the reasons and every trail step
  show_decision.py --moved [--book Jer]        units whose boundary moved after the first saved version
Add --json for the raw rows, --full for every step with long quotations whole (from the records, when they are on this machine)."""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORDS = {"writes": "wrote the first saved version", "supports": "agreed", "objects": "OBJECTED", "answers": "answered",
         "rules_for_the_objection_or_proposal": "ruled FOR the objection or proposal", "escalates": "sent it up",
         "rules_against_the_objection_or_proposal": "ruled AGAINST the objection or proposal", "rules": "ruled", "assesses": "assessed",
         "states_its_ground": "gave the ground", "confirms": "confirmed", "moves_a_boundary": "BOUNDARY MOVED", "changes": "changed the text",
         "checks": "checked", "leaves_open": "left open", "audits_after_close": "audited after the close", "orders_a_change": "ordered a change",
         "language_disagreement": "LANGUAGE DISAGREEMENT", "records": "recorded", "asks": "asked", "confirms_the_fix": "confirmed that the earlier objection has been put right", "checks_the_seam": "checked the seam", "checks_the_row": "checked the unit"}


def verse(s):
    m = re.fullmatch(r"([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)", s)
    return (m[1], int(m[2]), int(m[3])) if m else None


def holds(span, v):
    a, _, b = span.partition("-")
    a, b = verse(re.sub(r"[a-z]$", "", a)), verse(re.sub(r"[a-z]$", "", b or a))
    return a and b and a[0] == v[0] and a[1:] <= v[1:] <= b[1:]


LIMIT = 6000                                                # bytes on one page, so that no tool cuts it off


def size(t):
    return len(t.encode("utf-8"))


def trim(t, room):
    """The text up to the last sentence that fits, and a plain word on how to read the rest. Never a cut in mid-sentence, never a silent one."""
    if size(t) <= room:
        return t
    head = t.encode("utf-8")[:max(room - 90, 0)].decode("utf-8", "ignore")
    ends = [m.end() for m in re.finditer(r"[.!?][\"'\u201d\u2019)\]]*(?=\s)", head)]
    head = head[:ends[-1]] if ends else ""
    return f"{head} [{len(head)} of {len(t)} characters; --full prints all of it]".strip()


def record(step, m8):
    """The record a step was taken from, whole, and the fields that have changed since the index was made: those keep the index's text.
    None if the record isn't on this machine, or if another one stands in its place now."""
    if not m8:
        return None
    sys.path.insert(0, str(HERE))
    from check_decision_index import Files, jp
    try:
        f = Files(m8, None, None).get(step["file"], "this checkout")
        o = jp(f[0], step["at"], step["file"].endswith(".jsonl") or step["file"].endswith(".md") and ".md") if f else None
    except (KeyError, IndexError, ValueError, TypeError, OSError):
        return None
    if not isinstance(o, dict):
        return None
    text = lambda v: v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)        # noqa: E731
    new = [k for k, v in step["said"].items() if not (k in o and text(o[k]).startswith(text(v)))]
    return None if 2 * len(new) > len(step["said"]) else ({**o, **{k: step["said"][k] for k in new}}, new)


def entry(step, m8):
    """One entry of the disputes record: its fields, and those the index had to shorten and this page can't complete."""
    e, new = record(step, m8) or (dict(step["said"]), list(step["said"]))
    for k in ("ruling", "spans"):
        if isinstance(e.get(k), str) and e[k][:1] in "{[":
            try:
                e[k] = json.loads(e[k])
            except ValueError:
                pass
    return e, new, [k for k in new if k in (step.get("cut") or {})]


def verses(spans, book):
    """Rom.12.9-Rom.12.13 -> 12:9-13"""
    out = []
    for s in spans:
        a = [x.split(".")[-2:] for x in s.split("-")]
        out.append(f"{a[0][0]}:{a[0][1]}" + ("" if len(a) < 2 or a[0] == a[1] else f"-{a[1][1]}" if a[0][0] == a[1][0] else f"-{a[1][0]}:{a[1][1]}"))
    return " and ".join([", ".join(out[:-1])] * (len(out) > 1) + out[-1:])


def named(by):
    """The role, and the model beside it."""
    return by["role"] + (" (model not recorded)" if by["model"] == "UNAVAILABLE" else "" if by["model"].startswith("none") else f" ({by['model']})")


DONE = re.compile(r"settled|disposed|ruled", re.I)


def page(r, m8=None, later=(), stories=None):
    """One passage on one page, the story first. Everything else that is on record is in show(), by --trail."""
    T, entries = r["trail"], []
    for s in T:
        if "story" in s["said"]:
            entries.append((s, *entry(s, m8)))
    entries.sort(key=lambda x: x[1].get("decision_id") != r["decision_id"])
    ruled = [s for s in T if s["stage"] == "ruling" and "story" not in s["said"]]
    moved = next((s for s in T if s["act"] == "moves_a_boundary"), None)
    before = verses(moved["said"]["before"], r["book"]) if moved else ""
    waiting, lists = {}, {}
    for s in T:
        if s["stage"] == "open_item" and "routed" in s["by"]["role"] and not DONE.match(str(s["said"].get("status") or "")):
            waiting[s.get("ref") or f"step {s['n']}"] = s       # the same item stands in every version of the list: the last one counts
        elif s["stage"] == "open_item" and s["act"] == "leaves_open" and "routed" not in s["by"]["role"]:
            lists.setdefault(s["by"]["role"], []).append(str(s["n"]))
    parts = []                                              # title, text, the room it keeps when the page is too long

    def part(title, text, keep=None):
        parts.append([title, text, keep])

    nothing = entries and all(re.match(r"nothing|none|no (?:numbered )?(?:item|question)\b", str(e.get("still_open")), re.I) for _, e, *_ in entries)
    if entries:
        head = "Decided, and no question about it was sent on." if nothing and not waiting else \
            "Decided. The record names no question about this boundary that was sent on; only the items below still wait." if nothing else "Decided, but something is still open."
    else:
        head = ("Ruled on" if ruled else f"No ruling on record. The writer's first draft, {before}, was changed later" if moved else "No ruling on record: the writer's division stands") + (", but something is still open." if waiting else ". It is also listed for a later look." if lists else ", and nothing is marked as open.")
    part("IS IT SETTLED?", head)
    for _, e, *_ in entries:
        if not str(e.get("still_open")).lower().startswith("nothing.") or len(str(e["still_open"])) > 8:
            part("  Still open" + (f" on {verses(e['spans'], r['book'])}" if len(entries) > 1 and e.get("spans") else "") + ":", str(e["still_open"]), 500)
    if waiting:
        near = sorted(waiting.items(), key=lambda x: (x[1].get("units_this_record_names", 1), x[1]["n"]))
        say = [f"{k} (step {s['n']}): " + trim(" ".join(str(s["said"].get(x) or "").strip() for x in (("what", "why") if s["said"].get("what") else ("order",) if s["said"].get("order") else ("decision",))), 300) for k, s in near[:3]]
        rest = f" And {len(near) - 3} more: {', '.join(k for k, _ in near[3:15])}{' ...' if len(near) > 15 else ''}." if len(near) > 3 else ""
        part("  Sent to the end review, no answer yet:", " | ".join(say) + rest, 400)
    if lists:
        part("  Also listed for a later look in:", "; ".join(f"the {k} (step {', '.join(v)})" for k, v in lists.items()))
    part("", "")
    saved = (stories or {}).get("stories", {}).get(r["decision_id"])
    for s, e, new, short in entries:
        about = f", about {verses(e['spans'], r['book'])}" if e.get("spans") and (len(entries) > 1 or len(e["spans"]) > 1) else ""
        part(f"THE STORY{about}:", str(e["story"]) + (f" [shortened in the index; the whole text is in {s['file']} {s['at']}]" if "story" in short else ""))
        part("  Told by", f"{e.get('story_by', 'a writer the record does not name')}, {e.get('story_date', 'no date')}." + (f" The record ({s['file']}) was changed after this index was made, in: {', '.join(new)}. This page shows the index's text." if new and len(new) < len(s["said"]) else ""))
    if not entries and saved:
        part("THE STORY:", saved if isinstance(saved, str) else str(saved.get("story") or saved))
        part("  Told by", f"{stories['story_by']}, {stories['story_date']}, from the recorded steps.")
    elif not entries:
        part("THE STORY:", "no story on record. The writer's reason, as it stands in the final row:")
        part(" ", r["reason"], 1500)
    if r["record_depth"]["causes"]:
        part("  Thin record:", "; ".join(r["record_depth"]["causes"]) + ".", 300)
    for e in later:
        if e["about"] == r["verse_key"]:
            part(f"  LATER ENTRY, {e['kind']}, {e['date']}:", str(e.get("text") or e["reason"]), 600)
    part("", "")
    for s, e, new, short in entries:
        g = e.get("ruling")
        on = f" on {verses(e['spans'], r['book'])}" if len(entries) > 1 and e.get("spans") else ""
        if isinstance(g, dict):
            part(f"WHO DECIDED{on}:", f"{g.get('by')}. Decision: {g.get('decision')}")
            part("  The reason given:", str(g.get("reason")), 500)
        else:
            part(f"WHO DECIDED{on}:", str(g), 500)
    if not entries and ruled:
        best = []
        for s in ruled:
            o = (record(s, m8) or [None])[0] if s.get("cut") else None
            v = [o[k] if o and isinstance(o.get(k), str) else v for k, v in s["said"].items() if isinstance(v, str) and k not in ("claim", "quote", "bytes")]
            best.append((len(max(v or [""], key=len)), -s["n"], s, max(v or [""], key=len)))
        _, _, s, words = max(best, key=lambda x: x[:2])
        part("WHO DECIDED:", f"{named(s['by'])}, step {s['n']}" + (f"; other rulings in steps {', '.join(str(x['n']) for x in ruled if x is not s)}" if len(ruled) > 1 else "") + ".", 300)
        part("  The longest reason given:", words or "none in words", 900)
    elif not entries:
        w = next((s for s in T if s["stage"] == "writer"), None)
        told = [T[n - 1] for n in moved["rulings_that_speak_of_a_boundary"]] if moved and isinstance(moved.get("rulings_that_speak_of_a_boundary"), list) else []
        if told:
            part("WHO DECIDED:", f"the {named({**told[0]['by'], 'role': told[0]['by']['role'].replace('lean_reviewer', 'blind reader')})} asked for the change from {before} (step {told[0]['n']}), and the final rows carry it. No one above the readers ruled on it.")
        elif moved:
            part("WHO DECIDED:", f"no record says who asked for the change from {before}.")
        else:
            part("WHO DECIDED:", f"the {named(w['by']) if w else 'writer, whose model this index does not name'}. No one above the readers ruled on it.")
    part("", "")
    rival = next((e["rival"] for _, e, *_ in entries if e.get("rival") and e.get("decision_id") == r["decision_id"]), None) or next((e["rival"] for _, e, *_ in entries if e.get("rival")), None)
    part("THE OTHER WAY, AND WHY IT LOST" + (f" ({rival})" if rival else "") + ", in the writer's words:", r["rejected_alternative"] or "none on record", 700)
    part("", "")
    change = [str(e["would_change_it"]) for _, e, *_ in entries if str(e.get("would_change_it") or "UNAVAILABLE") != "UNAVAILABLE"]
    if not change and r["choice"]["what_would_change_it"] != "UNAVAILABLE":
        change = [f"{x['quote']} (step {x['step']})" for x in r["choice"]["what_would_change_it"] if x["quote"] != "UNAVAILABLE"]
    part("WHAT WOULD CHANGE IT:", " / ".join(change) or "no separate record. What is still open, the reason or the other way may say it.", 400)
    if isinstance(r["difficulty"]["reader_doubts"], list) and r["difficulty"]["reader_doubts"] and not entries:
        part("WHAT THE READERS DOUBTED:", doubts(r), 400)
    if older(r):
        part("AN OLDER PASSAGE:", older(r), 400)
    d = r["difficulty"]
    top = f"{verses([r['span']], r['book'])} in {r['book']}  ({r['decision_id']}, {r['span']})\nconfidence: {r['confidence']}; number {d['rank_in_book']} of the hardest in {r['book']}\n"
    maybe = len(r.get("uncertain_records") or [])
    last = f"\nThis passage has {len(T)} recorded steps" + (f", and {maybe} more records that may be about it" if maybe else "") + \
        ". --trail prints them all, with the writer's full reason; --full also prints long quotations whole."
    put = lambda: top + "\n" + "\n".join(f"{a} {b}".rstrip() for a, b, _ in parts) + "\n" + last        # noqa: E731
    while size(put()) > LIMIT:
        over = size(put()) - LIMIT
        x = max((x for x in parts if x[2] and size(x[1]) > x[2] and "--full prints" not in x[1][-40:]), key=lambda x: size(x[1]) - x[2], default=None)
        if not x:
            break
        x[1] = trim(x[1], max(x[2], size(x[1]) - over))
    return put()


def doubts(r):
    return "; ".join(re.sub(r"^(\S+) (called a change wrong|left something)", r"the confirm reader, \1, \2",
                            re.sub(r"^(\S+) (said|objected|first|called the|could go)", r"the blind reader, \1, \2", x)) for x in r["difficulty"]["reader_doubts"])


def older(r):
    """The verses some of these reviews were written about, where the passage was split, joined or lost a verse afterwards."""
    old = list(dict.fromkeys(m[1] for s in r["trail"] for m in [re.match(r"written about ([\d:-]+), ", s.get("matched_by") or "")] if m))
    return f"some of what stands here was written about {' and '.join(old)}, before the passage changed. Read it as said of those verses, not of this passage alone." if old else ""


def show(r, m8=None, later=()):
    d = r["difficulty"]
    out = [f"{r['decision_id']}  {r['span']}  confidence: {r['confidence']}  ({r['process']} process, {r['unit_record']['origin']})",
           f"  hardness: {d['rank_in_book']} in {r['book']}" + (f", {d['rank_across_m8']} across M8" if d["rank_across_m8"] else "") + f" (score {d['score']})",
           f"  signals: {', '.join(f'{k} {v}' for k, v in d['signals'].items() if v) or 'none'}", "",
           f"  WHY THIS UNIT (the writer's reason): {r['reason']}", "", f"  STRONGEST ALTERNATIVE REJECTED (the writer's): {r['rejected_alternative']}", "",
           "  WHAT WOULD CHANGE IT: " + ("not recorded" if r["choice"]["what_would_change_it"] == "UNAVAILABLE" else
                                         " / ".join(f"{x['quote']} (step {x['step']})" for x in r["choice"]["what_would_change_it"]))]
    if isinstance(d["reader_doubts"], list) and d["reader_doubts"]:
        out.append("  WHAT THE READERS DOUBTED: " + doubts(r))
    if r["record_depth"]["causes"]:
        out.append("  THIN RECORD: " + "; ".join(r["record_depth"]["causes"]))
    rul = []
    for s in r["trail"]:
        if s["stage"] == "ruling":
            best = max([str(v) for k, v in s["said"].items() if isinstance(v, str) and k not in ("claim", "quote", "bytes")] or [""], key=len)
            if len(best.split()) >= 12:
                rul.append((len(best), s["n"], s["by"]["role"], best))
    if rul:
        _, n, who, best = max(rul)
        more = [str(x[1]) for x in rul if x[1] != n]
        out += ["", f"  THE RULING IN ITS OWN WORDS (step {n}, {who}; the longest reason given): {best[:1800]}" + (" [...] use --full for the rest" if len(best) > 1800 else "")
                + (f"  Other rulings: steps {', '.join(more[:12])}" if more else "")]
    elif not any(s["stage"] == "ruling" for s in r["trail"]):
        out += ["", "  THE RULING: none on record"]
    out += [f"  LATER ENTRY, {e['kind']}, {e['date']}: {e.get('text') or e['reason']}" for e in later if e["about"] == r["verse_key"]]
    out += ["", "  TRAIL"]
    for s in r["trail"]:
        by = s["by"]
        model = "" if by["model"] == "UNAVAILABLE" or by["model"].startswith("none") else f", {by['model']}"
        out.append(f"  {s['n']:>2}. {by['role']}{model}: {WORDS.get(s['act'], s['act'])}" + (f" [{s['ref']}]" if s.get("ref") else ""))
        about_old = (s.get("matched_by") or "").startswith("written about ")
        if about_old:
            out.append(f"        ({s['matched_by']})")
        src = None
        if m8 and s.get("cut"):
            sys.path.insert(0, str(HERE))
            from check_decision_index import Files, jp
            f = Files(m8, None, None).get(s["file"], "this checkout")
            src = jp(f[0], s["at"], s["file"].endswith(".jsonl") or s["file"].endswith(".md") and ".md") if f else None
        for k, v in s["said"].items():
            if src is not None and k in s.get("cut", {}):
                v = src[k]
            v = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
            more = f" ... [{s['cut'][k] - len(v)} more characters in the record]" if k in s.get("cut", {}) and src is None else ""
            out.append(f"        {k}: {v}{more}")
        if s.get("warning"):
            out.append(f"        WARNING: {s['warning']}")
        if s.get("units_this_record_names", 1) > 3:
            out.append(f"        (this record speaks of {s['units_this_record_names']} units)")
        if s["act"] == "moves_a_boundary":
            ok = s.get("rulings_that_speak_of_a_boundary")
            out.append("        decided in step(s): " + (", ".join(map(str, ok)) if isinstance(ok, list) else
                       ", ".join(map(str, s["rulings_none_naming_a_boundary_move"])) + " (none of them names a boundary move in so many words)" if "rulings_none_naming_a_boundary_move" in s
                       else "none recorded for this unit") + (f"; same change: {', '.join(s['other_units_of_this_change'])}" if s["other_units_of_this_change"] else ""))
        if s.get("matched_by") and not about_old:
            out.append(f"        (tied to this unit by: {s['matched_by']})")
        out.append(f"        -> {s['file']} {s['at']}")
    for m in r["language"]["mentions_found_by_word_search"][:6]:
        out.append(f"  language mention ({m['topic']}, {m['in']}): ...{m['quote']}...")
    for x in r.get("uncertain_records") or []:
        out.append(f"  MAY BE ABOUT THIS PASSAGE, not certain: {x['file']} {x['at']} says {x['number']}; {x['why']}")
    if r["not_recorded"]:
        out.append("  No separate step found for: " + ", ".join(r["not_recorded"]) + " (it may still be recorded, for example in the disputes record)")
    return "\n".join(out)


def line(r):
    d = r["difficulty"]
    return f"{d['rank_across_m8'] or '-':>5}  {d['rank_in_book']:>3}  {r['decision_id']:<14} {r['span']:<24} {r['confidence']:<11} {d['score']:>6}  " + \
        ", ".join(k for k, v in d["signals"].items() if v >= 0.5)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for a in ("--unit", "--verse", "--find", "--book", "--stage"):
        ap.add_argument(a)
    ap.add_argument("--hardest", type=int)
    for a in ("--language", "--moved", "--thin", "--json", "--trail", "--full"):
        ap.add_argument(a, action="store_true")
    ap.add_argument("--index", default=str(HERE / "decision_index.v1.jsonl"))
    ap.add_argument("--m8", default=str(HERE.parents[2]) if len(HERE.parents) > 2 else None)
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    R = [json.loads(l) for l in open(a.index, encoding="utf-8")]
    if a.book:
        R = [r for r in R if r["book"] == a.book]
    if a.unit:
        R = [r for r in R if r["decision_id"] == a.unit]
    elif a.verse:
        R = [r for r in R if verse(a.verse) and holds(r["span"], verse(a.verse))]
    elif a.find:
        rx = re.compile(a.find, re.I)
        R = [r for r in R if (not a.stage and rx.search(r["reason"] + "\n" + (r["rejected_alternative"] or ""))) or
             any(rx.search(json.dumps(s["said"], ensure_ascii=False)) for s in r["trail"] if not a.stage or s["stage"] == a.stage)]
    elif a.thin:
        R = [r for r in R if r["record_depth"]["grade"] == "THIN"]
    elif a.moved:
        R = [r for r in R if r["difficulty"]["signals"]["boundary_moved"]]
    elif a.language:
        R = [r for r in R if r["language"]["structured_disagreements"] != "UNAVAILABLE" or r["language"]["mentions_total"]]
    across = not a.book and len({r["book"] for r in R}) > 1
    R.sort(key=lambda r: r["difficulty"]["rank_across_m8" if across else "rank_in_book"])
    if a.hardest:
        R = R[:a.hardest]
    if not R:
        print("nothing matches")
        return 1
    if a.json:
        print("\n".join(json.dumps(r, ensure_ascii=False) for r in R))
    elif a.unit or a.verse:
        f = Path(a.index).parent / "later_entries.v1.jsonl"
        later = [json.loads(x) for x in f.read_text(encoding="utf-8").split("\n") if x] if f.is_file() else []
        f = HERE / "hardest_stories.v1.json"
        stories = json.loads(f.read_text(encoding="utf-8")) if f.is_file() else None
        print("\n\n".join(show(r, a.m8 if a.full else None, later) if a.trail or a.full else page(r, a.m8, later, stories) for r in R))
    else:
        print("Sorted by " + ("the score alone, across all books. With --book, the lowest confidence comes first." if across else
                             "the lowest confidence; then a question sent on and not ruled on yet; then a boundary a reader called very close or first drew\n"
                             "elsewhere; and only then the score. Equal ones stand in the order of the verses."))
        print(" rank  in-book  unit           verses                   confidence   score  strongest signals")
        print("\n".join(line(r) for r in R))
    return 0


if __name__ == "__main__":
    sys.exit(main())
