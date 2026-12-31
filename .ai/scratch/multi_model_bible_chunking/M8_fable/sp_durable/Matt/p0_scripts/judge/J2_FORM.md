# How to write your ruling: DRAFT.json now, RULING.json in step 3

```
{"formula_rule": "<the one rule you applied to 7:28, 11:1, 13:53, 19:1 and 26:1, and the evidence for it>",
 "formula_exceptions": "<only if one of the five is treated otherwise: which, and why from the text>",
 "places": [{"place": "A", "division": ["Matt.C.V-Matt.C.V", "Matt.C.V-Matt.C.V"], "closeness": "clear | close | very close",
             "why": "<the reasons from the text, on both sides of each edge>",
             "words": [{"ref": "C:V", "words": "<the words your reason leans on most>"}, {"ref": "C:V", "words": "..."}],
             "against": "<the strongest other division, and why it loses>",
             "would_change": "<what, if it were shown, would change this ruling>",
             "own_first": "<how this compares with your own division in FIRST.json, and why it moved if it did>",
             "changed_after_rows": "<RULING.json only, and only where it differs from DRAFT.json>"}],
 "rows_false": [{"decision_id": "M8-Matt-nnn", "text": "<exact words>", "why": "..."}],
 "open_questions": [{"verse": "C:V", "what": "..."}]}
```

The thirteen places are A, B, C, D, E, F, G, H, I, J, K1, K2 and L, each once; a place's letter is its passage in J1. `division` lists the units of the place in
order, without a gap; it may run on past the place's end where your ruling needs it, but in step 3 it must then reach the end of the last row it touches. A
division of one unit is a list of one. `words` are copied from J1, two entries or more, and the checker refuses words that do not stand in that verse. `closeness`:
`clear`, no other division is a serious one; `close`, a real rival, and you can say why it loses; `very close`, you could have gone the other way. `rows_false`
belongs to step 3 and names only statements that are false about the text; an empty list is a good answer.
