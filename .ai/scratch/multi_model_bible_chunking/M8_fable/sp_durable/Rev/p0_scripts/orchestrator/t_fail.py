import sys
from pathlib import Path
Path(sys.argv[1]).write_text("written", encoding="utf-8", newline="\n"); print("WROTE")
