"""Which rows changed between two row files, and how much a confirm pass over them and their neighbours would cover (Acts, 2026-12-22).
'Changed' = any field differs; 'changed beyond tags' = differs after every rp:/sbl:/web: tag is stripped. Neighbours are the rows before and after in book
order. Prints counts, the changed rows by chapter, and writes the lists to OUT.json (create-only). usage: count_changed.py OLD.jsonl NEW.jsonl OUT.json"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); TAG = re.compile(r" \((?:rp|sbl|web):Acts\.\d+\.\d+\)")
rd = lambda p: [json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]  # noqa: E731
old, new = rd(sys.argv[1]), rd(sys.argv[2]); assert [r["decision_id"] for r in old] == [r["decision_id"] for r in new], "row order differs"
strip = lambda r: json.loads(TAG.sub("", json.dumps(r, ensure_ascii=False)))  # noqa: E731
ids = [r["decision_id"] for r in new]; ch = {r["decision_id"]: int(r["span"].split("-")[0].split(".")[1]) for r in new}
any_c = [i for i, (a, b) in enumerate(zip(old, new)) if a != b]; real = [i for i in any_c if strip(old[i]) != strip(new[i])]
def with_nb(idx): return sorted({j for i in idx for j in (i - 1, i, i + 1) if 0 <= j < len(new)})
out = {"rows": len(new), "changed_any": len(any_c), "changed_beyond_tags": len(real), "tag_only": len(any_c) - len(real),
       "changed_beyond_tags_with_neighbours": len(with_nb(real)), "changed_any_with_neighbours": len(with_nb(any_c)),
       "by_chapter_beyond_tags": dict(sorted(collections.Counter(ch[ids[i]] for i in real).items())),
       "changed_beyond_tags_ids": [ids[i] for i in real], "tag_only_ids": [ids[i] for i in any_c if i not in real]}
with open(sys.argv[3], "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({k: v for k, v in out.items() if not k.endswith("_ids")}))
