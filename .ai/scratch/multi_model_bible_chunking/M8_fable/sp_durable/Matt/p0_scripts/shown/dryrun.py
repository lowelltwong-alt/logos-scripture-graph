"""The launch builder run for real, but with every file it writes going to a scratch folder. usage: dryrun.py BUILDER SP DRYDIR PACKET FINAL SITTING"""
import sys
from pathlib import Path
B, SP, D, P, F, N = sys.argv[1:7]; me = Path(SP) / "Matt/review/build_fix_confirm_launch.py"; ns = {"__file__": str(me), "__name__": "dry"}
sys.path.insert(0, str(me.parent)); exec(compile(Path(B).read_text(encoding="utf-8"), str(me), "exec"), ns); ns["HERE"] = Path(D)
sys.argv = ["x", "--role", "confirm", "--packet", P, "--final", F, "--sitting", N]; sys.exit(ns["main"]())
