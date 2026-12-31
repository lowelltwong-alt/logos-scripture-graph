"""R205 A, last step (v7 = v6 + one lookup): re-judge only the UNPROVEN values of a v6 judge file. A data token 'key/ID' that is not a file path is accepted when a file the
same value names (a .json path in it) holds a list under 'key' with a member whose place, id or name is ID. Everything else is copied unchanged.
usage (from SP): finish_v7.py JUDGE_V6.json OUT.json (create-only)"""
import collections, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as CM  # noqa: E402
J = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); now = CM.leaves(json.loads(Path("Matt/disputes.json").read_text(encoding="utf-8")))[0]
assert J["record_now"] == hashlib.sha256(Path("Matt/disputes.json").read_bytes()).hexdigest(), "the record changed since the v6 judge"
def place_ok(t, val):
    m = re.fullmatch(r"(\w+)/([\w.-]+)", t)
    if not m: return False
    for f in re.findall(r"(?:[\w-]+/)+[\w.-]+\.json\b", val):
        if Path(f).is_file():
            d = json.loads(Path(f).read_text(encoding="utf-8")).get(m.group(1))
            if isinstance(d, list) and any(isinstance(x, dict) and m.group(2) in (x.get("place"), x.get("id"), x.get("name")) for x in d): return True
    return False
for v in J["values"]:
    if v["verdict"] != "UNPROVEN" or "gaps" not in v: continue
    bad = [(g, k, t) for g, k, t in v["gaps"] if k != "template" and k != "data"]
    if all(k == "data_unseen" and all(place_ok(x, now[v["path"]]) or x in json.dumps(v) and False for x in t if "/" in x) and all("/" in x for x in t) for g, k, t in bad):
        v["verdict"] = "PROVEN_TEMPLATE_DATA"; v["finish_v7"] = "data token(s) checked as a JSON place in the file the value names"
J["schema"] = "m8_r205a_judge.v5"; J["finished_by"] = "finish_v7.py"; J["from_judge"] = {"path": sys.argv[1], "sha256": hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()}
J["counts"] = dict(collections.Counter(v["verdict"] for v in J["values"])); J["frozen_counts"] = dict(collections.Counter(v["verdict"] for v in J["values"] if v["frozen"]))
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(json.dumps(J, ensure_ascii=False) + "\n"); print(J["counts"], "| frozen", J["frozen_counts"])
