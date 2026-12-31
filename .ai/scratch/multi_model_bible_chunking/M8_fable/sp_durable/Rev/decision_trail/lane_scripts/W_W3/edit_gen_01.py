import re
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
pairs = [
    ("the opening verse of the row (EXTRACTED)", "the initial verse of the row (EXTRACTED)"),
    ("One row for the whole of P11, 4:1-4:11,", "One row for the whole parent unit, 4:1-4:11,"),
    ("against the onset of P11, as the voice that \"\n    f\"returns in 4:1 (REPORTED).",
     "against the parent onset at 4:1, as the voice \"\n    f\"that returns there (REPORTED)."),
    ("with P11 as one row of eleven verses", "with the parent unit 4:1-4:11 as one row of eleven verses"),
    ("kai eidon verses of P12", "kai eidon verses inside 5:1-5:14"),
    ("with P12 as one row of fourteen verses", "with the parent unit 5:1-5:14 as one row of fourteen verses"),
    ("the scene of P12", "the scene of 5:1-5:14"),
    ("Confidence is medium-low:", "Confidence is one step below medium:"),
    ("capped at medium_low (EXTRACTED)", "capped below medium (EXTRACTED)"),
    ("the text names the speaker of 4:1 only as", "the text gives the speaker of 4:1 no name beyond"),
]
for a, b in pairs:
    print(s.count(a), a[:50].replace("\n", "|"))
    s = s.replace(a, b)
print("left P1x at lines:", sorted({s.count("\n", 0, m.start()) + 1 for m in re.finditer(r"P1[12]\b", s)}))
open(p, "w", encoding="utf-8", newline="\n").write(s)
