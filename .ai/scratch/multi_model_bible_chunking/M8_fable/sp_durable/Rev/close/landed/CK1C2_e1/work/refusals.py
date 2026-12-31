"""Refusal cases and one positive recorder run, on this lane's mirror only. Each mutated mirror file is restored by its bytes."""
import hashlib, json, os, shutil, subprocess, sys
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C2"
MIR = os.path.join(OUT, "mirror", "M8_fable")
MSP = os.path.join(MIR, "sp_durable")
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
R = []
def sha(b): return hashlib.sha256(b).hexdigest()
def P(rel): return os.path.join(MSP, rel)
def run(*args):
    p = subprocess.run([sys.executable, "-B"] + list(args), cwd=MSP, capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)
    return p.returncode, ((p.stderr or "") + (p.stdout or "")).strip()
def case(cid, what, expect, rc_txt, should_refuse=True):
    rc, txt = rc_txt
    hit = expect in txt
    R.append({"id": cid, "case": what, "expected": expect, "rc": rc, "said": txt[-260:],
              "refused_as_expected": (rc != 0 and hit) if should_refuse else None, "accepted": rc == 0})
class Mut:
    def __init__(self, rel): self.rel, self.b = rel, open(P(rel), "rb").read()
    def write(self, b): open(P(self.rel), "wb").write(b)
    def restore(self): open(P(self.rel), "wb").write(self.b)
    def json(self): return json.loads(self.b.decode("utf-8"))
def scr(n): return os.path.join(OUT, "refusal_scr", n)
# R1: D1 lane model changed to Fable while its sentence stays the Opus line
m = Mut("Rev/close/lane_params.v1.json"); d = m.json()
d["lane_models"]["D1"].update({"model": "claude-fable-5-2", "agent_model": "fable"})
m.write((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode())
case("R1", "D1 brief with lane_models D1 set to claude-fable-5-2 but its model line the Opus line", "the model sentence names",
     run("Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_D1.json", "--dry-run", "--scr", scr("R1")))
m.restore()
# R2/R3/R4: another book named in a brief (E-65), by title
for cid, word in (("R2", "Hebrews"), ("R3", "Acts"), ("R4", "Job")):
    s = Mut("Rev/review/lane_spec_D2.json"); d = s.json()
    d["title"] = d["title"] + " and the " + word + " close"
    s.write((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode())
    case(cid, "D2 brief whose title names another book: %s (E-65)" % word, "names", run("Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_D2.json", "--dry-run", "--scr", scr(cid)))
    s.restore()
# R5: recorder launch of D2 with the Fable agent word
rb = sha(open(P("Rev/review/rev_review_attempt_receipts.jsonl"), "rb").read())
case("R5", "recorder launch of D2 stated as claude-opus-5-5 with Agent model 'fable'", "runs on claude-opus-5-5",
     run("Rev/review/append_close_row_rev.py", "launch", "--lane", "D2", "--agent-id", "x", "--model-ordered", "claude-opus-5-5", "--agent-model", "fable",
         "--launched-at", "2026-12-22T00:00:00Z", "--recorded-at", "2026-12-22T00:00:00Z", "--sent-file", "nofile", "--expect-before", rb, "--dry-run"))
# R6: recorder completion with no launch row
case("R6", "recorder completion of D3 with no launch row", "has 0 launch and 0 completion rows",
     run("Rev/review/append_close_row_rev.py", "complete", "--lane", "D3", "--out", OUT, "--tokens", "1", "--tool-uses", "1", "--duration-ms", "1",
         "--outcome-file", "x", "--recorded-at", "2026-12-22T00:00:00Z", "--dry-run"))
# R7: merged parameters whose lane-A role names the Opus model (lane_models right)
mp = P("Rev/close/merged_params.v1.json")
had = os.path.isfile(mp)
old = open(mp, "rb").read() if had else None
good = {"lane_models": {"A": {"model": "claude-fable-5-2", "agent_model": "fable"}, "B": {"model": "claude-opus-5-5", "agent_model": "opus"}},
        "lane_roles": {"A": "blind merged-verdict close grader, lane A, on claude-fable-5-2 as lane A", "B": "blind merged-verdict close grader, lane B, on claude-opus-5-5 as lane B"}}
bad = json.loads(json.dumps(good)); bad["lane_roles"]["A"] = "blind merged-verdict close grader, lane A, on claude-opus-5-5 as lane A"
open(mp, "w", encoding="utf-8").write(json.dumps(bad))
case("R7", "merged parameters: lane_models right, lane A role names claude-opus-5-5", "carry a model other than", run("Rev/close/gen_merged_params_rev.py", "--verify"))
open(mp, "w", encoding="utf-8").write(json.dumps(good))
case("R7+", "positive control: merged parameters with each lane's own model", "VERIFIED", run("Rev/close/gen_merged_params_rev.py", "--verify"), should_refuse=False)
if had:
    open(mp, "wb").write(old)
else:
    open(mp, "w", encoding="utf-8").write('{"note": "CK1C2 mirror: emptied after R7; never installed"}\n')
# R8: close evidence --write while items are pending
case("R8", "close evidence --write while items are PENDING", "PENDING", run("Rev/close/gen_close_evidence_rev.py", "--write"))
# R9: spec revision with a stale pin (the spec already moved)
case("R9", "set_spec_text with the old --expect-before after the spec moved", "not at the pinned digest",
     run("campaign/close_kit/set_spec_text.py", "--spec", "Rev/close/close_spec.v1.json", "--expect-before",
         "bbc4dff87b8a4901bd29376a831496bb19efbd9dd26836618ba7f032f576020f", "--pairs", os.path.join(OUT, "work", "close_spec_pairs.json"), "--dry-run"))
# R10: a lens report whose rows-file digest is wrong
lm = Mut("Rev/review/landed/lens_L1F_W4.json"); d = lm.json(); d["rows_file"]["sha256"] = "0" * 64
lm.write((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode())
case("R10", "support sample with lens_L1F_W4.json naming a wrong rows-file digest", "is not at the digest", run("Rev/close/gen_support_sample_rev.py", "--check"))
lm.restore()
# P1: positive recorder run (non-dry, mirror receipts copy): launch D1 on the built message, then complete it
for n in ("BRIEF_D1.md", "launch_message_D1.txt"):
    shutil.copyfile(os.path.join(OUT, "dry", "dry_review", n), P("Rev/review/" + n))
rcpt = P("Rev/review/rev_review_attempt_receipts.jsonl")
before = sha(open(rcpt, "rb").read())
case("P1a", "recorder launch of D1 on the built message (mirror, non-dry)", "launch",
     run("Rev/review/append_close_row_rev.py", "launch", "--lane", "D1", "--agent-id", "agent_fixture", "--model-ordered", "claude-opus-5-5",
         "--agent-model", "opus", "--launched-at", "2026-12-22T00:00:00Z", "--recorded-at", "2026-12-22T00:00:01Z",
         "--sent-file", P("Rev/review/launch_message_D1.txt"), "--expect-before", before), should_refuse=False)
tab = json.load(open(P("Rev/close/close_lanes.v1.json"), encoding="utf-8"))["lanes"]["D1"]
fo = os.path.join(OUT, "fixture_out_D1"); os.makedirs(fo, exist_ok=True)
open(os.path.join(fo, "x.txt"), "wb").write(b"fixture\n")
res = {k: None for k in tab["keys"]}
res.update({"attempt_id": tab["attempt"], "execution_id": tab["attempt"] + "#e1", tab["verdict_key"]: tab["verdicts"][0],
            "deliverables": [{"name": "x.txt", "sha256": sha(b"fixture\n"), "bytes": 8}]})
open(os.path.join(fo, tab["deliverable"]), "w", encoding="utf-8").write(json.dumps(res))
open(os.path.join(fo, "outcome.txt"), "w", encoding="utf-8").write("COMPLETED\n")
mid = sha(open(rcpt, "rb").read())
case("P1b", "recorder completion of D1 (mirror, non-dry)", "completion",
     run("Rev/review/append_close_row_rev.py", "complete", "--lane", "D1", "--out", fo, "--tokens", "100", "--tool-uses", "5", "--duration-ms", "1000",
         "--outcome-file", os.path.join(fo, "outcome.txt"), "--recorded-at", "2026-12-22T00:00:02Z", "--expect-before", mid), should_refuse=False)
last = [json.loads(x) for x in open(rcpt, encoding="utf-8").read().split("\n") if x.strip()][-1]
need = ["tokens_notification_unit", "tool_uses", "outcome", "model_actual", "outputs"]
R.append({"id": "P1c", "case": "keys land_merged_lanes.py lines 68 and 89-93 read from a completion row", "row_kind": last.get("record_kind"),
          "present": {k: (k in last) for k in need}, "row_keys": sorted(last)})
json.dump(R, open(os.path.join(OUT, "work", "refusals.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
dr = json.load(open(os.path.join(OUT, "dry_close", "dry_report.json"), encoding="utf-8"))
for g in dr["gates"]:
    if not g["met"] and ("CWO parity record reproduces" in g["gate"] or "grader carrier still" in g["gate"]):
        print("DETAIL", g["gate"][:60], "=>", g["detail"][:200])
for r in R:
    print(json.dumps({k: r[k] for k in r if k not in ("row_keys",)}, ensure_ascii=False)[:380])
