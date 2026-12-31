"""R206 item 4: show, from a reader's own record, that its grade files (G*.json) changed after their first save only in seam_words, and only in letter case.
Rebuilds each G file from the record's Write and Edit tool calls in order (a call whose result is an error is skipped), checks the rebuild equals the file on
disk, then compares the first saved version with the final one leaf by leaf. Any other tool call whose input names a G file and could write it is counted and
reported (a shell write would escape the rebuild). Prints figures and paths only, never the record's text.
usage: check_seam_case.py AGENT_RECORD.jsonl OUT_DIR"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
rec, out = Path(sys.argv[1]), Path(sys.argv[2]); uses, errs, seen = [], set(), set()
for ln in rec.read_text(encoding="utf-8").splitlines():
    if not ln.strip(): continue
    m = json.loads(ln).get("message") or {}
    for c in (m.get("content") if isinstance(m.get("content"), list) else []):
        if c.get("type") == "tool_use" and c["id"] not in seen: seen.add(c["id"]); uses.append(c)
        if c.get("type") == "tool_result" and c.get("is_error"): errs.add(c.get("tool_use_id"))
G = re.compile(r"[\\/](G\d\d\.json)$"); state, first, other = {}, {}, []
for u in uses:
    i, name = u.get("input") or {}, u.get("name")
    fp = str(i.get("file_path") or ""); g = G.search(fp)
    if name in ("Write", "Edit") and g:
        if u["id"] in errs: continue
        f = g.group(1)
        if name == "Write": state[f] = i["content"]
        else:
            assert f in state, ("edit before any write", f); n = state[f].count(i["old_string"])
            assert n == 1 or (i.get("replace_all") and n >= 1), ("edit does not apply once", f, n)
            state[f] = state[f].replace(i["old_string"], i["new_string"]) if i.get("replace_all") else state[f].replace(i["old_string"], i["new_string"], 1)
        first.setdefault(f, state[f])
    elif name not in ("Read",) and re.search(r"G\d\d\.json", json.dumps(i, ensure_ascii=False)) and re.search(r"Set-Content|Out-File|WriteAll|>\s*\S*G\d\d|open\([^)]*['\"]w|write_text|write_bytes|json\.dump\(|Copy-Item|Move-Item|\bcp\b|\bmv\b|sed -i", json.dumps(i, ensure_ascii=False)):
        other.append((u["id"][-6:], name))
def leaves(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, p + "/" + k)
    elif isinstance(x, list):
        for k, v in enumerate(x): yield from leaves(v, p + "/%d" % k)
    else: yield p, x
def case_only(a, b): return isinstance(a, str) and isinstance(b, str) and a != b and len(a) == len(b) and all(x == y or x.lower() == y.lower() or x.upper() == y.upper() for x, y in zip(a, b))
tot, ok = 0, True
for f in sorted(state):
    disk = json.loads((out / f).read_text(encoding="utf-8")); fin = json.loads(state[f]); s0 = json.loads(first[f])
    same_disk = fin == disk; a, b = dict(leaves(s0)), dict(leaves(fin)); keys = set(a) | set(b)
    diff = sorted(k for k in keys if a.get(k, None) != b.get(k, None)); bad = [k for k in diff if not (re.fullmatch(r"/grades/\d+/seam_words/\d+", k) and case_only(a.get(k), b.get(k)))]
    tot += len(diff); ok &= same_disk and not bad
    print("%s rebuild==disk %s | changed leaves %d | not case-only seam_words %d %s | paths %s" % (f, same_disk, len(diff), len(bad), bad[:3], " ".join(diff)))
print("files %d | changed leaves %d | other possible writes %d %s | errors skipped %d | VERDICT %s" % (len(state), tot, len(other), other[:4], len(errs & {u['id'] for u in uses if u.get('name') in ('Write', 'Edit')}), "CASE-ONLY" if ok and not other else "NOT SHOWN"))
