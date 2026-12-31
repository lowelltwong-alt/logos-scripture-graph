"""v_k14 thirteenth step.
 P14b: from the neighbouring row's review, a rival or note also counts when it names this passage's own verse at the seam (036: the Sonnet reader's answer on 7:6/7:7 names 7:7, not the seam).
 P17: the writer's notes (device_notes, without the witness-credit sentences every row carries) join the writer's first-draft position, and the row's notes as they stand now join the fact on the row now; the fix pass's later changes to device_notes are marked as P6 marks the others. Readers K7 (011), K11 (045), K53 (078, 082) and K69 (113) found points of the notes left out.
usage: mk_vk14m.py V_K14L OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('hit = [t_ for t_ in [r_.get("strongest_rival"), r_.get("note")] if t_ and seam in t_ and t_ not in own_t]', 'hit = [t_ for t_ in [r_.get("strongest_rival"), r_.get("note")] if t_ and (seam in t_ or VX.search(t_)) and t_ not in own_t]')
rep('"evidence": " || ".join(before[s]["boundary_rationale"] for s in S) + LATER(S)})', '"evidence": " || ".join(before[s]["boundary_rationale"] for s in S) + DNW(S) + LATER(S)})')
rep('set(i_.get("fields") or []) & {"boundary_rationale", "strongest_rejected_alternative"}', 'set(i_.get("fields") or []) & {"boundary_rationale", "strongest_rejected_alternative", "device_notes"}')
rep('"rival": r["strongest_rejected_alternative"]}', '"rival": r["strongest_rejected_alternative"], "notes": DNS(r.get("device_notes", ""))}')
rep('e["row_now"]["why"], e["row_now"]["rival"])}', 'e["row_now"]["why"], e["row_now"]["rival"]) + (" Its notes: " + e["row_now"]["notes"] if e["row_now"]["notes"] else "")}')
L = t.split("\n"); i = next(n for n, l in enumerate(L) if l.startswith("HALF = "))
L[i + 1:i + 1] = ['CREDIT = re.compile(r"\\s*Greek witnesses: Robinson-Pierpont Byzantine Textform \\(Unlicense\\), primary; SBLGNT \\(CC BY 4\\.0\\), secondary; their attribution terms travel with any quotation(?: \\(EXTRACTED\\))?\\.?(?:\\s*World English Bible \\(WEB\\); its attribution terms travel with any quotation(?: \\(EXTRACTED\\))?\\.)?", re.S); DNS = lambda t_: CREDIT.sub("", t_ or "").strip()  # P17',
                  'DNW = lambda S_: (lambda z: " Its notes: " + z if z else "")(" || ".join(x_ for x_ in (DNS(before[s_].get("device_notes", "")) for s_ in S_) if x_))  # P17']
t = "\n".join(L); rep('mk_vk14k.py, mk_vk14l.py): P1-P16, P2 widened', 'mk_vk14k.py, mk_vk14l.py, mk_vk14m.py): P1-P17, P2 and P14 widened')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
