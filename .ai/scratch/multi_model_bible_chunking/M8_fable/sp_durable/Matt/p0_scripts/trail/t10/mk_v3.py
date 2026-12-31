"""makes gen_worker_runs.v3.py from the version in force: a reader that was asked once more (later_answer_K<n>.json) has two parts in its record; the first report's model and the later answer's are each measured and named."""
import sys, hashlib
from pathlib import Path
src, dst = map(Path, sys.argv[1:3]); t = src.read_text(encoding="utf-8")
def rep(a, b):
    global t
    if t.count(a) != 1: sys.exit("anchor %d times: %s" % (t.count(a), a[:70]))
    t = t.replace(a, b)
rep('"""v2 (mk_gen_worker_runs_v2.py): adds the role of the confirm lane FC.', '"""v3 (mk_v3.py): a reader asked once more has its first report\'s model and its later answer\'s model measured apart (R243 point 4). v2 (mk_gen_worker_runs_v2.py): adds the role of the confirm lane FC.')
rep('def models(aid):\n    c = collections.Counter()', 'LATER = {o["run"]: (p, o) for p in sorted((T / "readers").glob("K*/later_answer_K*.json")) for o in [json.loads(p.read_text(encoding="utf-8"))]}\n\n\ndef models(aid, before=None, after=None):\n    c = collections.Counter()')
rep('    for l in p.open(encoding="utf-8"):\n', '    for l in p.open(encoding="utf-8"):\n        if \'"assistant"\' not in l: continue\n')
rep('try: g = json.loads(l).get("message") or {}', 'try: x = json.loads(l); g = x.get("message") or {}')
rep('g["model"] != "<synthetic>": c[g["model"]] += 1', 'g["model"] != "<synthetic>" and (not before or x["timestamp"][:19] < before[:19]) and (not after or x["timestamp"][:19] >= after[:19]): c[g["model"]] += 1')
rep('md = models(r["agent_id"])\n', 'la = LATER.get(e); md = models(r["agent_id"], before=la and la[1]["asked_at"])\n')
rep('        q = re.search(r"_reader_([SF]\\d)_", e)\n', '        if la: o["later_answer"] = {"path": "sp_durable/" + la[0].relative_to(SP).as_posix(), "sha256": sha(la[0].read_bytes()), "asked_at": la[1]["asked_at"], "answered_at": la[1]["answered_at"], "model_measured": models(r["agent_id"], after=la[1]["asked_at"])}\n        q = re.search(r"_reader_([SF]\\d)_", e)\n')
rep('print(len(out), "runs;"', 'if set(LATER) - {o["run"] for o in out if o.get("later_answer")}: sys.exit("REFUSED: a later answer whose run is not on the list")\nprint(len(out), "runs;"')
dst.write_text(t, encoding="utf-8", newline="\n"); print(hashlib.sha256(dst.read_bytes()).hexdigest()[:12])
