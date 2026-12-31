#!/usr/bin/env python3
"""Build a Romans lane's brief and message after the book's close (OW-50): the close-kit builder, unchanged, with the authority
paragraph of the after-close grant, taken from the launch check itself. usage: build_after_close_launch.py --spec lane_spec_<LANE>.json [--dry-run]"""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1] / "campaign"))
import build_close_launch as B  # noqa: E402
import _launch_message_check as C  # noqa: E402
parts = B.MESSAGE.split("\n\n"); at = [i for i, x in enumerate(parts) if x.startswith("AUTHORITY (")]
if len(at) != 1:
    raise SystemExit("REFUSED: the message template holds %d authority paragraphs" % len(at))
parts[at[0]] = C.after_close_paragraph("Rom").replace("{", "{{").replace("}", "}}"); B.MESSAGE = "\n\n".join(parts)
if __name__ == "__main__":
    raise SystemExit(B.main())
