import io
p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W5\work\s04_build.py"
s = io.open(p, encoding="utf-8").read()
a = 'for s in re.split(r"(?<=\\.)\\s+(?=[A-Z])", alltext):'
b = 'for s in re.split(r"(?<=[a-z)]\\.)\\s+", alltext):'
assert s.count(a) == 1
io.open(p, "w", encoding="utf-8", newline="\n").write(s.replace(a, b))
print("patched")
