"""Collect every defect's exact correction (or judgement) from the K review records into one compact JSON file.
argv[1] = output path; argv[2:] = review JSON files. Prints per-defect id, kind and whether its find is unique in
TOOLKIT.md (argv[1]'s sibling check uses SP/Acts/tools/TOOLKIT.md). Read-only on its inputs."""
import json
import sys
from pathlib import Path

TK = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts\tools\TOOLKIT.md")
tk = TK.read_text(encoding="utf-8")
out = []
for src in sys.argv[2:]:
    rev = json.loads(Path(src).read_text(encoding="utf-8"))
    for d in rev.get("defects") or []:
        ec = d.get("exact_correction") or {}
        f = ec.get("find")
        out.append({"src": Path(src).name, "id": d.get("id"), "section": d.get("section"),
                    "finding": d.get("finding"), "find": f, "replace": ec.get("replace"),
                    "judgement": d.get("judgement"), "find_count": tk.count(f) if f else None})
Path(sys.argv[1]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
for o in out:
    print(o["id"], o["section"], "exact" if o["find"] else "judgement", "find_count=%s" % o["find_count"])
