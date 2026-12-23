#!/usr/bin/env python3
"""Read the M8 decision index. Read-only.

  show_decision.py --unit M8-Song-025          the whole recorded trail of one unit, in plain text
  show_decision.py --verse Isa.53.1            the unit that holds a verse
  show_decision.py --hardest 10 [--book Dan]   the hardest units, in one book or across M8
  show_decision.py --language [--book John]    units with a recorded or mentioned language question
  show_decision.py --find "inclusio" [--book Song] [--stage ruling]   search the reasons and every trail step
  show_decision.py --moved [--book Jer]        units whose boundary moved after the first saved version
Add --json for the raw rows, --full to print long quotations whole (from the records, when they are on this machine)."""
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


def show(r, m8=None, later=()):
    d = r["difficulty"]
    out = [f"{r['decision_id']}  {r['span']}  confidence: {r['confidence']}  ({r['process']} process, {r['unit_record']['origin']})",
           f"  hardness: {d['rank_in_book']} in {r['book']}" + (f", {d['rank_across_m8']} across M8" if d["rank_across_m8"] else "") + f" (score {d['score']})",
           f"  signals: {', '.join(f'{k} {v}' for k, v in d['signals'].items() if v) or 'none'}", "",
           f"  WHY THIS UNIT: {r['reason']}", "", f"  STRONGEST ALTERNATIVE REJECTED: {r['rejected_alternative']}", "",
           "  WHAT WOULD CHANGE IT: " + ("not recorded" if r["choice"]["what_would_change_it"] == "UNAVAILABLE" else
                                         " / ".join(f"{x['quote']} (step {x['step']})" for x in r["choice"]["what_would_change_it"]))]
    if isinstance(d["reader_doubts"], list) and d["reader_doubts"]:
        out.append("  WHAT THE READERS DOUBTED: " + "; ".join(d["reader_doubts"]))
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
        if s.get("matched_by"):
            out.append(f"        (tied to this unit by: {s['matched_by']})")
        out.append(f"        -> {s['file']} {s['at']}")
    for m in r["language"]["mentions_found_by_word_search"][:6]:
        out.append(f"  language mention ({m['topic']}, {m['in']}): ...{m['quote']}...")
    if r["not_recorded"]:
        out.append("  NOT RECORDED: " + ", ".join(r["not_recorded"]))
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
    for a in ("--language", "--moved", "--thin", "--json", "--full"):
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
    R.sort(key=lambda r: r["difficulty"]["rank_in_book" if a.book or len({r["book"] for r in R}) < 2 else "rank_across_m8"])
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
        print("\n\n".join(show(r, a.m8 if a.full else None, later) for r in R))
    else:
        print(" rank  in-book  unit           verses                   confidence   score  strongest signals")
        print("\n".join(line(r) for r in R))
    return 0


if __name__ == "__main__":
    sys.exit(main())
