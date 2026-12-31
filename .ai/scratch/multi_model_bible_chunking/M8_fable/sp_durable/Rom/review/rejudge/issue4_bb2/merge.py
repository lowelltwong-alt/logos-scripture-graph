"""One file per part for the whole-book judge: the new judge's own division, its ruling, and its comparison with the earlier ruling (part 2 also its part-3 rulings), whole and unchanged."""
import json,sys
from pathlib import Path
O=Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close"); here=Path(__file__).parent
for w in ("W2","W4","W5"):
    d=O/("rom_judge2_J2_"+w); L=json.loads
    m={"what":"The new judge of part %s (after the close): its own division made before it saw any passage, its ruling, and its comparison with the earlier ruling, each whole."%w,
       "its_own_division_first":L((d/"division.json").read_text(encoding="utf-8")),"its_ruling":L((d/"ruling.json").read_text(encoding="utf-8")),"its_comparison_with_the_earlier_ruling":L((d/"differences.json").read_text(encoding="utf-8"))}
    if w=="W2": m["its_ruling_on_five_part3_findings"]=L((d/"part3.json").read_text(encoding="utf-8")); m["its_comparison_with_the_earlier_part3_rulings"]=L((d/"part3_differences.json").read_text(encoding="utf-8"))
    (here/("new_%s.json"%w)).write_text(json.dumps(m,ensure_ascii=False,indent=1)+"\n",encoding="utf-8",newline="\n")
