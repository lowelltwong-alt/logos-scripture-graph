"""Amend SP/Rom/_stage_phase0_rom.py for WEB empty verse markers (Rom 16:25 carries only a footnote).
Count-asserted replacements; pre-image kept as .pre_<sha12>; tmp + atomic replace."""
import hashlib, os, shutil
from pathlib import Path

P = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\SP\Rom\_stage_phase0_rom.py")
BEFORE = "af0f8199e04555d2850f61f0c4e5c4741b04e757dfe8fa989ec6df1ad8c8a219"
b = P.read_bytes(); d = hashlib.sha256(b).hexdigest()
assert d == BEFORE, d
s = b.decode("utf-8")
R = [
    ("XREF_SITES = [0]\n",
     "XREF_SITES = [0]\n"
     "# amended 2026-12-09 (Romans staging): the WEB member prints `\\v 25` in Rom 16 carrying only a footnote (the\n"
     "# doxology sits at 14:24-26 in WEB, as in RP). greek_lib.load_web records such a marker in WEB_EMPTY and does not\n"
     "# count it as a verse. The clean text keeps the line (visible evidence); the counts skip it, and the empty set is\n"
     "# asserted equal to greek_lib.WEB_EMPTY for this book and reported.\n"
     "WEB_EMPTY_MARKERS = []\n", 1),
    ("            counts[cur_ch] += 1\n            out.append(\"[v] %s %s\" % (mv.group(1), strip_markup(mv.group(2), fn)))\n",
     "            body = strip_markup(mv.group(2), fn)\n"
     "            if body.replace(\"[fn]\", \"\").strip():\n"
     "                counts[cur_ch] += 1\n"
     "            else:\n"
     "                WEB_EMPTY_MARKERS.append(\"%s.%d.%s\" % (BOOK, cur_ch, mv.group(1)))\n"
     "            out.append(\"[v] %s %s\" % (mv.group(1), body))\n", 1),
    ("    assert len(lib_web_text) == sum(1 for ln in clean.splitlines() if ln.startswith(\"[v] \")), \"WEB verse count drift\"\n",
     "    lib_empty = sorted(\"%s.%d.%d\" % (b, c, v) for b, c, v in greek_lib.WEB_EMPTY if b == BOOK)\n"
     "    assert WEB_EMPTY_MARKERS == lib_empty, \"WEB empty markers %s != greek_lib %s\" % (WEB_EMPTY_MARKERS, lib_empty)\n"
     "    assert len(lib_web_text) == sum(1 for ln in clean.splitlines() if ln.startswith(\"[v] \")) - len(lib_empty), \\\n"
     "        \"WEB verse count drift\"\n", 1),
    ("                \"per_chapter\": {str(c): web_counts[c] for c in sorted(web_counts)}, \"fn_sites\": fn_sites,\n",
     "                \"per_chapter\": {str(c): web_counts[c] for c in sorted(web_counts)}, \"fn_sites\": fn_sites,\n"
     "                \"empty_verse_markers\": WEB_EMPTY_MARKERS,\n", 1),
]
for old, new, n in R:
    c = s.count(old); assert c == n, (old[:70], c)
    s = s.replace(old, new)
compile(s, str(P), "exec")
pre = P.with_name(P.name + ".pre_" + BEFORE[:12])
assert not pre.exists(); shutil.copyfile(P, pre)
tmp = P.with_name(P.name + ".tmp"); tmp.write_bytes(s.encode("utf-8")); os.replace(tmp, P)
print(hashlib.sha256(s.encode("utf-8")).hexdigest())
