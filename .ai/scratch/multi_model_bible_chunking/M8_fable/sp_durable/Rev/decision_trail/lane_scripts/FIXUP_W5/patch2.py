p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5\work\build.py"
t = open(p, encoding="utf-8").read()
for a, b in [
    ("the catalogue that ends it and the change of participants, and has no formula to lean on (INFERRED). ", "the catalogue that ends it and the change of participants (INFERRED). "),
    ("The verse tells that act whole, with its purpose, and tells no sounding (INFERRED). ", "The verse tells that act whole, with its purpose (INFERRED). It tells no sounding (INFERRED). "),
    ("looks to that sounding and the ordinal at 8:7 names no noun (INFERRED). ", "looks to that sounding (INFERRED). fixup_w5_measure.py finds no noun after the ordinal at 8:7 (MEASURED). "),
    ("8:6 itself has no first-person form and no seeing verb (INFERRED). ", "8:6 itself has no first-person seeing verb (INFERRED). "),
    ("book_strategy_Rev.md does not list 8:6 among its one-verse candidates, which also favours the join (INFERRED). ", "8:6 stands outside the one-verse candidates that book_strategy_Rev.md lists (EXTRACTED). That too favours the join (INFERRED). "),
    ("In the series register of book_strategy_Rev.md 8:7 is a trumpet verse, and the text numbers its sounding {Q", "In the series register, section 5 of book_strategy_Rev.md, 8:7 is a trumpet verse, and the text numbers its sounding {Q"),
    ('"What the formula governs runs through the verse:', '"rev_device_inventory.json records no closing family at 8:6 (EXTRACTED). "\n    "The closure that the onset rule of book_strategy_Rev.md asks for is the finished act of 8:6 and the change of participant (INFERRED). "\n    "What the formula governs runs through the verse:'),
]:
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(t)
print("patched")
