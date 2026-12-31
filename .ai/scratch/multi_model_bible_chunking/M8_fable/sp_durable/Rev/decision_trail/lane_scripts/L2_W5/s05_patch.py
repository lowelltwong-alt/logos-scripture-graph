import io
p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W5\work\s04_build.py"
s = io.open(p, encoding="utf-8").read()
reps = [
 ('for s in re.split(r"(?<=\\)\\.)\\s", alltext):', 'for s in re.split(r"(?<=\\.)\\s+(?=[A-Z])", alltext):'),
 ('"disclosure duty", dis))', '"SBLGNT wording owed under rule 10", dis))'),
 ('they disagree in %s; neither is chosen" % (', 'they disagree in %s; neither is chosen%s" % ('),
 ('words[tw]["parse_decoded"]["src"], ", ".join(dis))})', 'words[tw]["parse_decoded"]["src"], ", ".join(dis), "; the verse is an RP/SBLGNT difference verse, so the two parsings may follow different wording beside the token" if v in diffs else "")})'),
 ('RV("AS-unnumbered keys', 'g1520 = lexinfo("G1520")[1]\nfor mm in list(re.finditer(r"ordinal|first", g1520))[:6]: RV("G1520 ctx: " + g1520[max(0, mm.start() - 110):mm.end() + 110].replace("\\n", " ").replace("\\r", " "))\nfor nm, ents in lem["G1520"]["lexicon"].items(): RV("G1520 lex %s n=%d keys=%s" % (nm, len(ents), [e.get("key") for e in ents]))\nRV("AS-unnumbered keys'),
]
for a, b in reps:
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched", len(reps))
