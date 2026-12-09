"""In-memory mutation run of SP/Rev/tools/rev_lib.py. Nothing is written. A GREEN control is required; a crash
does not count as a kill; the real Rev/tools tree is fingerprinted before and after.
Ported 2026-12-09 from Rom/p0_scripts/mutate_rom_lib.py; the mutants are re-aimed at Revelation's own facts
(SBL_ONLY, the split remainder, the sbl-face range clamp, sbl_prints at 12:18)."""
import contextlib
import hashlib
import io
import json
import sys
import types
from pathlib import Path

REAL = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\tools\rev_lib.py")
SRC = REAL.read_text(encoding="utf-8")


def fp():
    return hashlib.sha256(b"".join(hashlib.sha256(p.read_bytes()).digest()
                                   for p in sorted(REAL.parent.rglob("*")) if p.is_file())).hexdigest()


M = [
    ("SBL_ONLY emptied", 'SBL_ONLY = frozenset(_k(r) for r in _pm0["sbl_only_verses"])', "SBL_ONLY = frozenset()"),
    ("SBL_SPLIT_REMAINDER emptied", 'SBL_SPLIT_REMAINDER = frozenset(_k(r) for r in _pm0["sbl_split_remainder"])',
     "SBL_SPLIT_REMAINDER = frozenset()"),
    ("SBL_ABSENT given the SBL-only verse", "SBL_ABSENT = frozenset()        #", "SBL_ABSENT = frozenset({(12, 18)})  #"),
    ("REF lookbehind removed", 'REF = re.compile(r"(?<![\\w.])', 'REF = re.compile(r"'),
    ("range clamp removed", "        hi = min(v2 if c == c2 else lv.get(c, 0), lv.get(c, 0))",
     "        hi = v2 if c == c2 else lv.get(c, 0)"),
    ("sbl face ignored by expand", '    lv = last_verse or (SBL_LAST_VERSE if m.group(1) == "sbl" else LAST_VERSE)',
     "    lv = last_verse or LAST_VERSE"),
    ("sbl face used for every prefix", '    lv = last_verse or (SBL_LAST_VERSE if m.group(1) == "sbl" else LAST_VERSE)',
     "    lv = last_verse or SBL_LAST_VERSE"),
    ("range guard loosened", "    if ch not in LAST_VERSE or not (1 <= v <= LAST_VERSE[ch]):",
     "    if ch not in LAST_VERSE or not (1 <= v <= LAST_VERSE[ch] + 1):"),
    ("sbl_prints on the WEB face", "    return ch in SBL_LAST_VERSE and 1 <= v <= SBL_LAST_VERSE[ch]",
     "    return web_to_greek(ch, v) is not None"),
    ("norm_english keeps [fn]", '    s = re.sub(r"\\[fn(?: [^\\]]*)?\\]", " ", s)\n', ""),
    ("web_quote_found ignores order", "        pos = i + len(f)\n", "        pos = 0\n"),
    ("collate always byte", "    return collate_greek(quoted, source_text)", '    return "byte"'),
    ("WJ_SPACE_VERSES non-empty", "WJ_SPACE_VERSES = frozenset()", "WJ_SPACE_VERSES = frozenset({(1, 1)})"),
    ("GREEK_LAST_VERSE from sbl", 'GREEK_LAST_VERSE = {int(c): p["rp"]', 'GREEK_LAST_VERSE = {int(c): p["sbl"]'),
    ("|q2 continuation not folded", 'for mark in ("|q1", "|q2", "|nb", "|m", "¶"):', 'for mark in ("|q1", "|nb", "|m", "¶"):'),
]


def run(src):
    mod = types.ModuleType("rev_lib_mut")
    mod.__file__ = str(REAL)
    buf = io.StringIO()
    try:
        exec(compile(src, str(REAL), "exec"), mod.__dict__)
        with contextlib.redirect_stdout(buf):
            mod.sys.stdout = buf
            mod.sys.stdout.reconfigure = lambda **k: None
            rc = mod._selftest()
        out = json.loads(buf.getvalue())
        return ("RED" if rc else "GREEN"), out["failed"]
    except Exception as e:  # a crash is not a kill
        return "CRASH", [repr(e)[:120]]
    finally:
        sys.stdout = sys.__stdout__


sys.stdout.reconfigure(encoding="utf-8")
before = fp()
res = {"control": run(SRC)}
for name, old, new in M:
    assert SRC.count(old) == 1, (name, SRC.count(old))
    res[name] = run(SRC.replace(old, new))
after = fp()
killed = [n for n, _, _ in M if res[n][0] == "RED"]
print(json.dumps({"control": res["control"][0], "killed": len(killed), "of": len(M),
                  "not_killed": {n: res[n] for n, _, _ in M if res[n][0] != "RED"},
                  "kills": {n: res[n][1][:1] for n in killed},
                  "tools_tree_unchanged": before == after}, ensure_ascii=False, indent=1))
