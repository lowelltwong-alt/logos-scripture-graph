import collections, importlib.util, json, os, re, subprocess, sys
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C1"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
MSP = os.path.join(OUT, "mirror", "M8_fable", "sp_durable")
F = {}
def mp(rel): return os.path.join(MSP, rel.replace("/", os.sep))
def txt(p): return open(p, encoding="utf-8").read()
def jl(p): return [json.loads(x) for x in txt(p).split("\n") if x.strip()]
def show(k, v):
    F[k] = v
    print("##", k, "::", json.dumps(v, ensure_ascii=False)[:1500])

lp = json.loads(txt(mp("Rev/close/lane_params.v1.json")))
bt = txt(mp("Rev/review/rev_boss_audit.v1.json")); boss = json.loads(bt)
named = sorted(set(re.findall(r"ruling_[A-Za-z0-9_]+\.json", bt)))
mine = sorted(os.path.basename(x) for x in lp["rulings"])
show("boss", {"conditions": len(boss.get("conditions") or []), "ids": [c.get("id") for c in boss["conditions"]], "written_by": str(boss.get("written_by"))[:200],
              "verdict": boss.get("verdict"), "ruling_files_named_in_record": len(named), "lane_params_rulings": len(mine),
              "in_record_not_params": [x for x in named if x not in mine], "in_params_not_record": [x for x in mine if x not in named],
              "other_json_named": sorted(set(re.findall(r"[A-Za-z0-9_]+\.json", bt)) - set(named))[:40]})
rows = jl(mp("Rev/rows_v1_final.jsonl"))
show("rows", {"n": len(rows), "confidence": dict(collections.Counter(r["confidence"] for r in rows)), "language": dict(collections.Counter(str(r.get("language")) for r in rows))})
inv = json.loads(txt(mp("Rev/verse_inventory.json")))
show("verses", {"total_verses": inv.get("total_verses"), "numbering_face": inv.get("numbering_face"), "ch12": inv["chapters"].get("12"), "ch13": inv["chapters"].get("13")})
ri = jl(mp("Rev/fable_end_review/routed_items.v1.jsonl"))
hit = [r for r in ri if "REV-FE-ORCH-01" in json.dumps(r)]
show("routed", {"n": len(ri), "REV-FE-ORCH-01_rows": len(hit), "text": json.dumps(hit[0], ensure_ascii=False)[:500] if hit else None})
rc = [r for r in jl(os.path.join(SP, "Rev", "review", "rev_review_attempt_receipts.jsonl"))]
lm = collections.defaultdict(set)
for r in rc:
    if r.get("record_kind") == "launch":
        lane = re.sub(r"_?W\d+B?$|_W\d+_.*$", "", str(r.get("lane")))
        lm[lane].add(str(r.get("model")))
show("review_lane_models", {k: sorted(v) for k, v in sorted(lm.items())})
wr = jl(mp("Rev/rev_writer_attempt_receipts.jsonl"))
show("writer_models", dict(collections.Counter(str(r.get("model")) for r in wr if r.get("record_kind") == "launch")))
for n in ("confirm_WBF", "confirm_WBF_followup"):
    d = json.loads(txt(mp("Rev/review/coverage/%s.json" % n)))
    show(n, {"keys": sorted(d)[:30], "verdict": d.get("verdict"), "model": d.get("model"), "overall": str(d.get("overall"))[:300],
             "not_confirmed": str(d.get("not_confirmed") or d.get("refuted") or "")[:300]})
for n in ("fixup_W3_changes", "fixup_W5_changes"):
    d = json.loads(txt(mp("Rev/review/landed/%s.json" % n)))
    show(n, {"keys": sorted(d)[:30], "id_map_n": len(d.get("id_map") or []), "id_map_keys": sorted((d.get("id_map") or [{}])[0]), "model": d.get("model")})
ch = json.loads(txt(mp("Rev/close/reviewed_book_changes.v1.json")))
show("late_changes", {"keys": sorted(ch), "changes": len(ch["changes"]), "rows": len({c["row_id"] for c in ch["changes"]}),
                      "rulings": str(ch.get("rulings") or ch.get("sources") or "")[:600]})
for L in ("L1", "L1F"):
    d = json.loads(txt(mp("Rev/review/landed/lens_%s_W1.json" % L)))
    show("lens_" + L, {"keys": sorted(d)[:40], "model": d.get("model"), "lane": d.get("lane"), "part": d.get("part"), "rows_file": d.get("rows_file"),
                       "finding_kinds": dict(collections.Counter(str(f.get("kind")) for f in d.get("findings") or []))})
ss = json.loads(txt(mp("Rev/close/support_sample.v1.json")))
show("support_sample", {k: ss[k] for k in ("frame_size", "frame_size_l1_alone", "sample_size", "rows_outside_span_changed_after_the_lenses", "rows_outside_lens_defect")})
rmt = json.loads(txt(os.path.join(SP, "Rom", "close", "merged_texts.v1.json")))
rmp = json.loads(txt(os.path.join(SP, "Rom", "close", "merged_params.v1.json")))
show("rom", {"item21_names_gen_method_v10": "gen_method_v10" in rmt.get("item21", ""), "item21_head": rmt.get("item21", "")[:260], "merged_params_keys": sorted(rmp),
             "has_lane_roles": "lane_roles" in rmp, "unit_regex": rmp.get("unit_regex"), "due": rmp.get("task_fill_extra", {}).get("DUE_ITEMS"),
             "per_lane": [rmp.get("extra_per_lane"), rmp.get("units_per_lane"), rmp.get("ids_per_lane")], "budget": rmp.get("budget"),
             "read_every_row": rmp.get("read_every_row"), "n_questions": len(rmp.get("book_questions") or []), "last_q": (rmp.get("book_questions") or [""])[-1][:260],
             "source_receipts_rel": rmp.get("source_receipts_rel")})
car = json.loads(txt(mp("campaign/grader_models.v3.json")))
show("carrier_v3", {"keys": sorted(car)[:40], "book_close_lane_models": car.get("book_close_lane_models"), "shapes_books": sorted(car.get("book_close_shapes") or {}),
                    "fallback_in_force": car.get("fallback_in_force"), "declared_fallback_model": car.get("declared_fallback_model")})
spec = importlib.util.spec_from_file_location("bcl", mp("Rev/review/build_close_launch_rev.py"))
bcl = importlib.util.module_from_spec(spec); spec.loader.exec_module(bcl)
ml = {}
for L, e in lp["lane_models"].items():
    try:
        ml[L] = bcl.model_line(e)
    except SystemExit as ex:
        ml[L] = "REFUSED: " + str(ex)
show("model_lines", ml)
consts = {}
for c in ("OPUS_LINE", "FABLE_BOSS_LINE", "FABLE_CHECK_LINE", "OPUS_CHECK_LINE"):
    consts[c] = bcl.constant("Rev/phase0_lanes/build_launch.py", c)
show("build_launch_constants", consts)
msg = bcl.constant("Rev/phase0_lanes/build_launch.py", "MESSAGE")
show("MESSAGE_fields", sorted(set(re.findall(r"\{([a-z_]+)\}", msg))))
res = json.load(open(os.path.join(OUT, "work", "mirror_results.json"), encoding="utf-8"))
show("stubs_written", res["lanes"]["stubs_written"])
show("msg_model_lines", {L: v.get("msg_model_lines") for L, v in res["briefs"].items()})
show("briefs_twice", {L: [v["twice_identical"], v["runs"][0].get("brief_pin_check"), v["runs"][0].get("launch_message_check"), v["runs"][0].get("model"), v["runs"][0].get("pins")] for L, v in res["briefs"].items()})
RX = re.compile(r"OW-25|grader_fallback|one voice|[Oo]pus|[Ff]able|claude-")
for n in ("task_D1.md", "task_D2.md", "task_D3.md", "task_D5.md", "task_MERGED.md"):
    hits = [(i, l.strip()[:230]) for i, l in enumerate(txt(mp("campaign/close_kit/" + n)).split("\n"), 1) if RX.search(l)]
    show("kit_" + n, hits)
for L in ("D1", "D3", "D5"):
    body = txt(os.path.join(OUT, "work", "scr", "dry_review", "BRIEF_%s.md" % L)).split("\n")
    show("brief_%s_model_words" % L, [(i, l.strip()[:230]) for i, l in enumerate(body, 1) if re.search(r"OW-25|grader_fallback|one voice|[Oo]pus|Fable|claude-", l) and not l.startswith(("| `", "- `"))])
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
for name, args in (("carrier_check", [mp("campaign/gen_grader_models_v3.py"), "--check"]), ("cwo_check", [mp("campaign/_cwo_parity.py"), "--book", "Rev", "--check"])):
    p = subprocess.run([sys.executable, "-B"] + args, cwd=mp("Rev"), capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    show(name, {"rc": p.returncode, "out": (p.stdout or "")[-200:], "err": (p.stderr or "").strip().split("\n")[-1][:400]})
kit = json.loads(txt(mp("campaign/close_kit/close_kit_lanes.v1.json")))
show("kit_D5_pins", [p[0] for p in kit["lanes"]["D5"]["pins"]])
show("kit_common_pins", [p[0] for p in kit["common_pins"]])
sr = json.loads(txt(mp("Rev/rows_v1_final.jsonl.validator_report.json")))
wq = sr.get("web_quotes") or {}
show("web_quotes", {"status": wq.get("status"), "flag_count": wq.get("flag_count"), "keys": sorted(wq)[:20]})
json.dump(F, open(os.path.join(OUT, "work", "facts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
