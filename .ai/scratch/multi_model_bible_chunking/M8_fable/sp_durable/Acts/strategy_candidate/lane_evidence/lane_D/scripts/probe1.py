"""Probe 1: outline the libraries and the Romans builder; shape of the Romans inventory.
Prints names and line numbers only, never whole files."""
import json
import re
import sys

OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_D"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
FILES = [
    OUT + r"\mirror\M8\sp_durable\Acts\tools\acts_lib.py",
    OUT + r"\mirror\M8\greek_substrate\tools\greek_lib.py",
    SP + r"\Rom\_build_device_inventory_rom.py",
]
rx = re.compile(r"^(def |class |[A-Z_][A-Z0-9_]*\s*[:=]|if __name__)")
for f in FILES:
    lines = open(f, encoding="utf-8").read().split("\n")
    print("==", f.split("\\")[-1], "lines", len(lines))
    for i, ln in enumerate(lines, 1):
        if rx.match(ln):
            print(i, ln[:110])


def shape(x, d=0):
    if isinstance(x, dict):
        return "{" + ", ".join(f"{k}:{shape(v, d+1) if d < 1 else type(v).__name__}" for k, v in list(x.items())[:12]) + ("..." if len(x) > 12 else "") + "}"
    if isinstance(x, list):
        return f"list[{len(x)}]" + (f" of {shape(x[0], d+1) if d < 1 else type(x[0]).__name__}" if x else "")
    if isinstance(x, str):
        return f"str({len(x)})"
    return type(x).__name__


inv = json.load(open(SP + r"\Rom\rom_device_inventory.json", encoding="utf-8"))
print("== rom_device_inventory top keys")
for k, v in inv.items():
    print(" ", k, "->", shape(v))
for k, v in inv.items():
    if isinstance(v, dict) and len(v) > 0 and all(isinstance(x, dict) for x in v.values()):
        print("== subkeys of", k)
        for kk, vv in v.items():
            print("   ", kk, "->", shape(vv, 1))
