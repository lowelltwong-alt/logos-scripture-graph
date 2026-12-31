"""The b-files as the story check reads them: each story without 'by' and 'date' (the fields mk_story_files adds). usage: strip_by.py STORIES_DIR OUT.json (create-only)"""
import json, sys
from pathlib import Path
M = {}
for p in sorted(Path(sys.argv[1]).glob("b[0-9][0-9].json")): M.update({k: {f: v for f, v in e.items() if f not in ("by", "date")} for k, e in json.load(open(p, encoding="utf-8")).items()})
Path(sys.argv[2]).open("x", encoding="utf-8").write(json.dumps(M, ensure_ascii=False, indent=1)); print(len(M))
