"""Prove the T2 finding-1 fix: the installed FACT John arm flags a John token after a regex \\b; the pre-image did not."""
import json, re, sys
from pathlib import Path

T = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools")


def john_arm(path):
    line = path.read_text(encoding="utf-8").split("\n")[67]
    lit = line.strip()
    lit = lit[:lit.index("|john_lib")] + '"'      # the raw-string literal of the John arm only
    return re.compile(eval(lit))                   # noqa: S307  a literal from our own file


probe = "PAT = re.compile(r'\\bJohn_rp\\w*')"      # the check_register line the adapter missed
negs = ["1John.1.1", "Johnson", "rom_lib", "xJohn"]
new, old = john_arm(T / "_adapt_tools_rom.py"), john_arm(T / "_adapt_tools_rom.py.pre_537ecb3f89cc")
res = {"probe_text": probe, "pre_image_flags": bool(old.search(probe)), "installed_flags": bool(new.search(probe)),
       "installed_on_negatives": {n: bool(new.search(n)) for n in negs}}
res["pass"] = (not res["pre_image_flags"]) and res["installed_flags"] and not any(res["installed_on_negatives"].values())
print(json.dumps(res))
sys.exit(0 if res["pass"] else 1)
