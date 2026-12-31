"""The merged path, end to end, in the corrected mirror, with stand-in files for what the D lanes will deliver. Neither check lane ran it.
usage: run_merged.py mirror/final   (after run_proof.py on the same mirror). Writes work/proof_merged.json."""
import hashlib, json, os, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
name = sys.argv[1]; tag = name.replace("/", "_")
ROOT = os.path.join(OUT, name.replace("/", os.sep), "M8_fable"); MSP = os.path.join(ROOT, "sp_durable")
SCR = os.path.join(OUT, tag + "_scr"); DRY2 = os.path.join(OUT, tag + "_dry_close_after_merged")
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
sha = lambda b: hashlib.sha256(b).hexdigest()
mp = lambda rel: os.path.join(MSP, rel.replace("/", os.sep))
rb = lambda rel: open(mp(rel), "rb").read()
R = {"mirror": name, "steps": {}, "stand_ins": []}


def run(key, *args, keep=700):
    p = subprocess.run([sys.executable, "-B", *args], cwd=MSP, capture_output=True, text=True, encoding="utf-8", env=env)
    R["steps"][key] = {"rc": p.returncode, "out": p.stdout[-keep:], "err": p.stderr[-500:]}
    return p


def put(rel, b, root=None):
    p = os.path.join(root, rel.replace("/", os.sep)) if root else mp(rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(b if isinstance(b, bytes) else b.encode("utf-8"))
    return p


rows = [json.loads(x) for x in rb("Rev/rows_v1_final.jsonl").decode("utf-8").split("\n") if x.strip()]
ids = [r["decision_id"] for r in rows]
S = "a stand-in in a proof mirror\n"
stand = {"Rev/deliverables/method_change_proposals.Rev.adjudicated.jsonl": "{}\n", "Rev/close/method_proposals_shared_append.v1.json": "{}\n",
         "Rev/disputes.json": "{}\n", "Rev/decision_trail/index/decision_index_Rev.v1.jsonl": "{}\n",
         "Rev/scholar_record/REV_SCHOLAR_RECORD.v1.md": "# stand-in\n\n## Units\n" + "".join("### Revelation unit %d — stand-in\ntext\n" % i for i in range(1, 15)) + "## End\n",
         "Rev/scholar_record/gen_scholar_record.py": "# " + S, "Rev/scholar_record/check_scholar_record.py": "# " + S,
         "Rev/scholar_record/scholar_record_check.v1.json": "{}\n", "Rev/deliverables/README.md": S,
         "Rev/deliverables/atlas_candidate_feed_rows.jsonl": "".join(json.dumps({"chunk_decision_id": i}) + "\n" for i in ids[:14]),
         "Rev/deliverables/gen_atlas_rows.py": "# " + S, "Rev/deliverables/gen_sidecars.py": "# " + S, "Rev/sidecar_src_rev.jsonl": "{}\n",
         "Rev/close/landed/D5_e1/method_change_adjudications.Rev.v1.json": "{}\n",
         "Rev/close/merged_texts.v1.json": json.dumps({"item21": "Stand-in text for item 21.", "item23_tail": "Stand-in tail for item 23."}) + "\n"}
for rel, t in stand.items():
    put(rel, t); R["stand_ins"].append(rel)
put("BIBLE_CHUNKING_METHOD.v11.md", S, ROOT); R["stand_ins"].append("../BIBLE_CHUNKING_METHOD.v11.md")
put("Rev/close/rev_landed_outputs_manifest.frozen_for_merged_lanes.v1.json", rb("Rev/close/rev_landed_outputs_manifest.v1.json"))
G = "Rev/close/gen_merged_params_rev.py"
p = run("merged_draft", G, "--method-version", "11", "--draft", keep=3000)
R["draft"] = json.loads(p.stdout)
if not os.path.isfile(mp("Rev/close/merged_params.v1.json")):
    run("merged_write", G, "--method-version", "11", "--write", keep=300)
p = run("merged_check", G, "--method-version", "11", "--check", keep=300)
R["merged_params_second_build_identical"] = p.returncode == 0 and p.stdout.strip().endswith("MATCH")
R["merged_verify"] = run("merged_verify", G, "--verify").stdout.strip()
mpar = json.loads(rb("Rev/close/merged_params.v1.json").decode("utf-8"))
R["merged_params"] = {"sha256": sha(rb("Rev/close/merged_params.v1.json")), "pins": len(mpar["pins"]), "named_rows": mpar["named_rows"],
                      "ruling_duties": mpar["ruling_duties"], "questions": [q[:24] for q in mpar["book_questions"]],
                      "item25_has_duty_rows": all(x in mpar["task_fill_extra"]["ITEM25_ROWS"].split(", ") for x in ("W5-001", "W5-002")),
                      "item25_rows": len(mpar["task_fill_extra"]["ITEM25_ROWS"].split(", ")), "lane_models": mpar["lane_models"]}
if not os.path.isfile(mp("Rev/review/lane_spec_MERGED_A.json")):
    t = sha(rb("Rev/close/close_lanes.v1.json"))
    run("make_merged_lanes_dry", "campaign/close_kit/make_merged_lanes.py", "--params", "Rev/close/merged_params.v1.json", "--expect-before", t, "--dry-run", keep=200)
    run("make_merged_lanes", "campaign/close_kit/make_merged_lanes.py", "--params", "Rev/close/merged_params.v1.json", "--expect-before", t, keep=1500)
tab = json.loads(rb("Rev/close/close_lanes.v1.json").decode("utf-8"))["lanes"]
R["table_roles"] = {k: tab[k]["role"] for k in tab if k.startswith("MERGED")}
task = rb("Rev/review/task_MERGED.md").decode("utf-8")
R["task_merged"] = {"sha256": sha(task.encode("utf-8")), "has_J0_set_aside": "Three sentences of the task above do not apply" in task,
                    "tokens": sorted(set(re.findall(r"\{\{[A-Z_0-9]+\}\}", task)))}
R["briefs"] = {}; lm = {"A": ("claude-fable-5-2", "fable"), "B": ("claude-opus-5-5", "opus")}
corpus = sha(rb("Rev/rows_v1_final.jsonl"))
for L in ("A", "B"):
    lane = "MERGED_" + L; got = []
    for i in (1, 2):
        p = run("brief_%s_%d" % (lane, i), "Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_%s.json" % lane, "--dry-run", "--scr", SCR, keep=3000)
        try:
            j = json.loads(p.stdout)
            bb = open(os.path.join(SCR, "dry_review", "BRIEF_%s.md" % lane), "rb").read(); mb = open(j["message"], "rb").read()
            got.append((sha(bb), sha(mb)))
            t = bb.decode("utf-8")
            man = re.search(r"Your mandatory set is every row graded low and every row a named question names:\s*([^.]*)\.", t)
            R["briefs"][lane] = {**{k: j[k] for k in ("model", "agent_model", "pins", "brief_pin_check", "launch_message_check", "launch_message_gaps", "brief_sha256")},
                                 "lane_model_lines": [s for s in t.split("\n") if s.startswith("LANE-MODEL:")],
                                 "mandatory_has_duty_rows": bool(man) and all(x in man.group(1) for x in ("W5-001", "W5-002")),
                                 "mandatory_n": len(man.group(1).split(", ")) if man else None,
                                 "has": {k: (k in t) for k in ("NQ-9 the decision trail", "NQ-10 the two rows no blind lens read", "Three sentences of the task above do not apply",
                                                               "other models' directories", "You read no receipts file", "grader_fallback (OW-25)")},
                                 "message_model_sentence": re.findall(r"[Tt]his lane runs on (claude-[a-z0-9-]*[a-z0-9])", mb.decode("utf-8"))}
        except Exception as e:
            R["briefs"][lane] = {"error": repr(e)[:200], "out": p.stdout[-400:], "err": p.stderr[-400:]}
    R["briefs"][lane]["twice_identical"] = len(got) == 2 and got[0] == got[1]
# the recorder and the lander, on mirror receipts only
R["recorder"] = {}
for L in ("A", "B"):
    lane = "MERGED_" + L; model, word = lm[L]
    if "error" in R["briefs"][lane]:
        continue
    bb = open(os.path.join(SCR, "dry_review", "BRIEF_%s.md" % lane), "rb").read()
    mb = open(os.path.join(SCR, "dry_review", "launch_message_%s.txt" % lane), "rb").read()
    put("Rev/review/BRIEF_%s.md" % lane, bb); sent = put("Rev/review/launch_message_%s.txt" % lane, mb)
    att = tab[lane]["attempt"]; odir = os.path.join(SCR, tab[lane]["out_dir"])
    role = "blind merged-close lane, one of a Fable and Opus pair (OW-44 point 1)"
    six = {"postcheck.json": {"verdict": "fit_to_assemble", "blocking": [], "residual": []},
           "final_check.json": {"book": "Rev", "model": model, "grader_role": role, "verdict": "fit_to_close", "corpus_sha256": corpus, "residual": []},
           "items_20_23.json": {}, "named_questions.json": {}, "lane_meta.json": {"lane": L, "attempt_id": att, "model": model, "grader_role": role, "e19_selfreport": "stand-in"}}
    dl = []
    for fn, obj in list(six.items()) + [("final_message.md", None)]:
        b = (json.dumps(obj) + "\n").encode("utf-8") if obj is not None else b"stand-in\n"
        put(fn, b, odir); dl.append({"name": fn, "sha256": sha(b), "bytes": len(b)})
    res = (json.dumps({"attempt_id": att, "execution_id": att + "#e1", "verdict": "delivered", "deliverables": dl, "verification": [], "unresolved_uncertainty": []}) + "\n").encode("utf-8")
    put(lane + "_result.json", res, odir); of = put("outcome.txt", b"COMPLETED\n", odir)
    a = run("rec_launch_" + L, "Rev/review/append_close_row_rev.py", "launch", "--lane", lane, "--agent-id", "mirror-agent-" + L, "--model-ordered", model, "--agent-model", word,
            "--launched-at", "2026-12-22T00:00:00Z", "--recorded-at", "2026-12-22T00:00:01Z", "--sent-file", sent)
    b = run("rec_complete_" + L, "Rev/review/append_close_row_rev.py", "complete", "--lane", lane, "--out", odir, "--tokens", "1000", "--tool-uses", "10", "--duration-ms", "1000",
            "--outcome-file", of, "--recorded-at", "2026-12-22T00:00:02Z")
    put("Rev/review/%s_result.json" % lane, res)
    R["recorder"][L] = {"launch_rc": a.returncode, "complete_rc": b.returncode}
rc = [json.loads(x) for x in rb("Rev/review/rev_review_attempt_receipts.jsonl").decode("utf-8").split("\n") if x.strip()]
mine = [r for r in rc if "merged_close_lane" in str(r.get("attempt_id"))]
R["recorder"]["completion_keys_present"] = {r["attempt_id"]: {k: (k in r) for k in ("tool_uses", "tokens_notification_unit", "outcome", "model_actual", "outputs")}
                                            for r in mine if r["record_kind"] == "completion"}
R["recorder"]["launch_roles"] = {r["attempt_id"]: r.get("role", "")[:150] for r in mine if r["record_kind"] == "launch"}
# negative control: the same rows without the two keys (what CK1's recorder wrote), read through a copy of the parameters
strip = [({k: v for k, v in r.items() if k not in ("tool_uses", "tokens_notification_unit")} if r in mine else r) for r in rc]
put("Rev/review/receipts_without_the_two_keys.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in strip))
put("Rev/close/merged_params.negative_control.json", json.dumps({**mpar, "source_receipts_rel": "Rev/review/receipts_without_the_two_keys.jsonl"}, ensure_ascii=False))
n = run("land_negative_control", "campaign/close_kit/land_merged_lanes.py", "--params", "Rev/close/merged_params.negative_control.json", "--dry-run")
R["land_negative_control"] = {"rc": n.returncode, "last": n.stderr.strip().split("\n")[-1][:120]}
d = run("land_dry", "campaign/close_kit/land_merged_lanes.py", "--params", "Rev/close/merged_params.v1.json", "--dry-run")
R["land_dry"] = {"rc": d.returncode, "out": d.stdout.strip()[-120:], "err": d.stderr.strip().split("\n")[-1][:160]}
if d.returncode == 0 and not os.path.isfile(mp("Rev/merged_close/landing_manifest.v1.json")):
    w = run("land", "campaign/close_kit/land_merged_lanes.py", "--params", "Rev/close/merged_params.v1.json")
    R["land"] = {"rc": w.returncode, "out": w.stdout.strip()[-120:]}
c = run("close_dry_after_merged", "campaign/_close_book.py", "--book", "Rev", "--m8-root", ROOT, "--dry-report", DRY2, keep=600)
try:
    g = json.load(open(os.path.join(DRY2, "gates.json"), encoding="utf-8"))
    R["lane_gates_after_landing"] = [[x["gate"][:110], x["met"], str(x.get("detail"))[:160]] for x in g
                                     if x["gate"].startswith(("lane A: completion", "lane B: completion", "lane A: final check names", "lane B: final check names",
                                                              "landing manifest", "two distinct", "lane A: six", "lane B: six"))]
except Exception as e:
    R["lane_gates_after_landing"] = repr(e)[:200]
json.dump(R, open(os.path.join(OUT, "work", "proof_merged.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for k in ("draft", "merged_params_second_build_identical", "merged_verify", "merged_params", "table_roles", "task_merged", "briefs", "recorder", "land_negative_control", "land_dry", "land", "lane_gates_after_landing"):
    print(k, "=", json.dumps(R.get(k), ensure_ascii=False)[:1500])
print("rc!=0", {k: (v["rc"], (v["err"] or v["out"])[-260:]) for k, v in R["steps"].items() if v["rc"] != 0})
