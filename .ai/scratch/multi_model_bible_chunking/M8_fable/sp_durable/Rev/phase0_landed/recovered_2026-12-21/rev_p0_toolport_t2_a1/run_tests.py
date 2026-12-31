"""Lane T2 verification run: selftests + synthetic rows against the staged tools in the mirror. Writes only in OUT.
Never runs _audit_book_token_transform.py (it globs a directory, E-19). No listing, no glob."""
import hashlib, json, os, subprocess, sys

O = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_p0/lane_T2"
MIR = O + "/mirror/M8/sp_durable"
TOOLS_DIR = MIR + "/Rev/tools"
SYN = O + "/work/synth"
RUN = sys.argv[1] if len(sys.argv) > 1 else "run1"
os.makedirs(SYN, exist_ok=True)
sys.path.insert(0, TOOLS_DIR)
import rev_lib  # noqa: E402
ENV = dict(os.environ, PYTHONUTF8="1")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

# ---- continuation delta (early write; partial is not acceptance)
delta = {"schema": "m8_review_delta.v1", "reviewer_id": "rev_p0_toolport_t2_a1", "execution_id": "rev_p0_toolport_t2_a1#e1",
         "input_identities": {"_adapt_tools_rev.py": sha(TOOLS_DIR + "/_adapt_tools_rev.py"),
                              "_adapt_tools_rev_spec.py": sha(TOOLS_DIR + "/_adapt_tools_rev_spec.py"),
                              "adapter_report.json": sha(O + "/adapter_report.json")},
         "previous": None,
         "completed_units": [{"id": "inputs_verified", "evidence": "33/33 pinned digests equal; 24 mirror copies verified (work/inputs_verified.json)"},
                             {"id": "stage", "evidence": "stage 4: residual_count 0, 14 tools compiled (adapter_report.json)"}],
         "next_cursor": "verification " + RUN, "pending_checks": ["selftests", "synthetic rows", "report.json", "final_message.md"],
         "status": "partial", "accepted": False}
json.dump(delta, open(O + "/delta_%s.json" % RUN, "w", encoding="utf-8", newline="\n"), indent=1)

# ---- synthetic device inventory for ngram7 (Romans' key set; values emptied) - the real one does not exist yet
rom_inv = json.load(open("C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/rom_device_inventory.json", encoding="utf-8"))
syn_inv = {k: ({kk: {} for kk in v} if k == "formulae" else type(v)()) for k, v in rom_inv.items()}
syn_inv["_synthetic"] = "lane T2 test inventory: Romans' top-level keys and formula key names, values emptied; NOT Revelation's inventory"
json.dump(syn_inv, open(MIR + "/Rev/rev_device_inventory.json", "w", encoding="utf-8", newline="\n"), indent=1)
inv_note = {"top_level_keys": sorted(rom_inv), "formulae_keys": len(rom_inv.get("formulae", {})),
            "formulae_keys_with_underscore": len([k for k in rom_inv.get("formulae", {}) if "_" in k])}

def run(tool, args):
    p = subprocess.run([sys.executable, "-B", TOOLS_DIR + "/" + tool] + args, capture_output=True, text=True,
                       encoding="utf-8", env=ENV, cwd=O + "/work")
    out = p.stdout.strip()
    try:
        j = json.loads(out)
    except Exception:
        j = None
    return p.returncode, out, j, p.stderr.strip()[-400:]

res = {"run": RUN, "selftests": {}, "synthetic": {}, "inventory_note": inv_note}
# ---- selftests
for tool, flag in [("check_web_quotes.py", "--selftest"), ("check_web_quotes.py", "--a6-selftest"),
                   ("check_refs_mirror.py", "--a4-selftest"), ("check_universals.py", "--selftest"),
                   ("check_register.py", "--selftest"), ("check_role_tokens.py", "--selftest"),
                   ("check_placeholders.py", "--selftest"), ("check_brief_vs_suite.py", "--selftest")]:
    rc, out, j, err = run(tool, [flag])
    tail = [l for l in out.splitlines() if "FAIL" in l or "passed" in l or "verdict" in l or '"failed"' in l or "selftest" in l][-6:]
    res["selftests"].setdefault(tool, {})[flag] = {"exit": rc, "result": "PASS" if rc == 0 else "FAIL", "tail": tail, "stderr": err[-300:]}

# ---- synthetic rows
web = rev_lib.load_web_clean(); rpw = rev_lib.load_witnesses()["rp"]
stand = web[(13, 1)][:web[(13, 1)].index(". ") + 1].replace("[fn]", "")
t21 = web[(2, 1)]; par2 = t21[t21.index("\u201cHe who") + 1:].split(",")[0]
BASE = {"decision_id": "SYN-PASS", "book": "Rev", "span": "Rev.13.1-Rev.13.4", "confidence": "medium",
        "frontier_flag_considered": False,
        "boundary_evidence_refs": ["web:Rev.13.1 [WARRANT-onset:near] the standing clause heads this verse",
                                   "web:Rev.12.17 [WARRANT-onset:far] the war on her offspring closes the prior unit",
                                   "web:Rev.13.4 [WARRANT-close:near] the worship scene closes here",
                                   "web:Rev.13.5 [WARRANT-close:far] a new speech begins after the close"],
        "boundary_rationale": "WEB reads \u201c%s\u201d (web:Rev.13.1), and the beast rises from the water after the war at web:Rev.12.17." % stand,
        "device_notes": "The worship of the dragon and the beast closes at web:Rev.13.4.",
        "strongest_rejected_alternative": "A start one verse earlier, at web:Rev.12.17, was weighed and declined."}
def row(rid, **kw):
    r = dict(BASE); r["decision_id"] = rid; r.update(kw); return r
def cell(tool, rid, rows, expect, args=None, key="status"):
    p = "%s/%s__%s.jsonl" % (SYN, tool.replace(".py", ""), rid)
    open(p, "w", encoding="utf-8", newline="\n").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    rc, out, j, err = run(tool, [p] + (args or []))
    got = (j or {}).get(key) if isinstance(j, dict) else None
    extra = {}
    if isinstance(j, dict):
        for k in ("flag_count", "hit_count", "quotes_checked", "counts", "failures", "problems", "offending_7grams", "device_keys_stripped"):
            if k in j:
                v = j[k]
                extra[k] = v if not isinstance(v, list) else [str(x)[:110] for x in v[:3]]
    res["synthetic"].setdefault(tool, []).append({"row": rid, "file": os.path.basename(p), "expect": expect, "got": got,
                                                  "met": got == expect, "exit": rc, "detail": extra, "stderr": err[-200:]})

T = "check_web_quotes.py"
cell(T, "P1-base-13.1", [BASE], "GREEN")
cell(T, "P2-2.1-paragraph", [row("SYN-P2", boundary_rationale="WEB reads \u201c%s\u201d (web:Rev.2.1) as the letter turns" % par2)], "GREEN")
for rid, ref in [("F1-web12.18", "web:Rev.12.18"), ("F2-sbl12.18", "sbl:Rev.12.18"), ("F3-bare12.18", "Rev.12.18"),
                 ("F4-rp12.18", "rp:Rev.12.18"), ("F5-web22.22", "web:Rev.22.22"), ("F6-Revelation.1.1", "Revelation.1.1")]:
    cell(T, rid, [row("SYN-" + rid, boundary_rationale="WEB reads \u201c%s\u201d (%s) here" % (stand, ref))], "FLAGS")
cell(T, "F7-paraphrase", [row("SYN-F7", boundary_rationale="WEB reads \u201cThen the seer stood by the water\u201d (web:Rev.13.1) here")], "FLAGS")

T = "check_refs_mirror.py"
cell(T, "P1-base", [BASE], "GREEN")
cell(T, "F1-unmirrored-in-span", [row("SYN-F1", device_notes="The throne handed over at web:Rev.13.2 is weighed.")], "FLAGS")
import importlib.util
spec = importlib.util.spec_from_file_location("crm_staged", TOOLS_DIR + "/check_refs_mirror.py")
crm = importlib.util.module_from_spec(spec); spec.loader.exec_module(crm)
zone = []
for tok, refs, want in [("sbl:Rev.12.18", [], (1, 0, 1)), ("sbl:Rev.12.18", ["sbl:Rev.12.18"], (1, 0, 0)),
                        ("sbl:Rev.12.18", ["Rev.12.18"], (1, 0, 1)), ("sbl:Rev.12.18", ["rp:Rev.12.18"], (1, 0, 1)),
                        ("Rev.12.18", [], (0, 0, 0)), ("web:Rev.12.18", [], (0, 0, 0)), ("rp:Rev.12.18", [], (0, 0, 0)),
                        ("Rev.22.22", [], (0, 0, 0)), ("sbl:Rev.12.19", [], (0, 0, 0)), ("Revelation.1.1", [], (0, 0, 0)),
                        ("xRev.1.1", [], (0, 0, 0)), ("Rev.13.1", [], (1, 1, 0)), ("rp:Rev.13.1", ["sbl:Rev.13.1"], (1, 0, 0)),
                        ("sbl:Rev.13.1", ["Rev.13.1"], (1, 0, 0))]:
    r = {"decision_id": "SYN-Z", "span": "Rev.12.13-Rev.12.17", "boundary_evidence_refs": refs,
         "boundary_rationale": "the clause read at %s here" % tok}
    a = crm.analyze_row(r, "synthetic")
    got = (a["citations_read"], len(a["items"]), len(a["far_side"]))
    zone.append({"prose_token": tok, "refs": refs, "expect_citations_items_far": list(want), "got": list(got), "met": got == want,
                 "labels": [i["citation"] for i in a["items"] + a["far_side"]]})
    cell(T, "Z-%s-%s" % (tok.replace(":", "_"), "_".join(x.replace(":", "_") for x in refs) or "norefs"), [r],
         "FLAGS" if want[1] else "GREEN")
res["refs_mirror_zone_direct"] = zone

T = "check_role_tokens.py"
cell(T, "P1-base", [BASE], "GREEN", ["--phase", "post"])
for rid, entry, want in [("Z1-sbl12.18", "sbl:Rev.12.18 [WARRANT-absence] SBLGNT prints it", "GREEN"),
                         ("Z2-rp12.18", "rp:Rev.12.18 [WARRANT-absence] planted", "FLAGS"),
                         ("Z3-web12.18", "web:Rev.12.18 [WARRANT-absence] planted", "FLAGS"),
                         ("Z4-bare12.18", "Rev.12.18 [WARRANT-absence] no face prefix, so not a tokened entry", "GREEN"),
                         ("Z5-web22.22", "web:Rev.22.22 [WARRANT-absence] planted", "FLAGS"),
                         ("Z6-sbl12.19", "sbl:Rev.12.19 [WARRANT-absence] planted", "FLAGS"),
                         ("Z7-Revelation.1.1", "Revelation.1.1 [WARRANT-absence] not a ref", "GREEN"),
                         ("Z8-sbl13.1", "sbl:Rev.13.1 [WARRANT-absence] SBLGNT prints 13:1", "GREEN"),
                         ("F1-mislabel", "rp:Rev.13.1 [WARRANT-onset:far] mislabelled onset", "FLAGS"),
                         ("F2-unqualified-post", "web:Rev.13.1 [WARRANT-onset] unqualified", "FLAGS")]:
    cell(T, rid, [row("SYN-" + rid, boundary_evidence_refs=BASE["boundary_evidence_refs"] + [entry])], want, ["--phase", "post"])

cell("check_universals.py", "P1-base", [BASE], "GREEN")
cell("check_universals.py", "F1-bare-only", [row("SYN-F1", device_notes="the seam rests on the pilcrow only")], "FLAGS")
cell("check_register.py", "P1-base", [BASE], "GREEN")
cell("check_register.py", "F1-Rev_sbl-stem", [row("SYN-F1", device_notes="the reading as Rev_sbl prints it stands")], "FLAGS")
cell("check_register.py", "C1-Rom_sbl-stem-not-this-book", [row("SYN-C1", device_notes="the reading as Rom_sbl prints it stands")], "GREEN")
cell("_punct_boundary_sweep.py", "P1-base", [BASE], "GREEN")
cell("_punct_boundary_sweep.py", "F1-paragraph-driver", [row("SYN-F1", boundary_rationale=BASE["boundary_rationale"] + " The WEB paragraph break at 13:1 marks the onset.")], "FLAGS")
cell("check_placeholders.py", "P1-base", [BASE], "GREEN")
cell("check_placeholders.py", "F1-brace", [row("SYN-F1", device_notes="the {name} of the unit")], "RED")
cell("cap_sweep.py", "P1-base", [BASE], "GREEN")
cell("cap_sweep.py", "F1-whole-ch12-medium", [row("SYN-F1", span="Rev.12.1-Rev.12.17")], "RED")
cell("cap_sweep.py", "P2-whole-ch12-capped", [row("SYN-P2", span="Rev.12.1-Rev.12.17", confidence="low", frontier_flag_considered=True,
                                                   boundary_rationale="the whole chapter, all 17 verses, is one unit")], "GREEN")
cell("cap_sweep.py", "O1-ch12-to-12.18-medium", [row("SYN-O1", span="Rev.12.1-Rev.12.18")], "GREEN")
T = "check_tiling.py"
def tiles(rid, spans, rng, want):
    cell(T, rid, [{"decision_id": "D%d" % i, "span": s} for i, s in enumerate(spans, 1)], want, ["--range", rng])
tiles("P1-tiled", ["Rev.12.13-Rev.12.17", "Rev.13.1-Rev.13.4"], "Rev.12.13-Rev.13.4", "GREEN")
tiles("F1-gap", ["Rev.12.13-Rev.12.16", "Rev.13.1-Rev.13.4"], "Rev.12.13-Rev.13.4", "RED")
tiles("F2-end-12.18", ["Rev.12.13-Rev.12.18", "Rev.13.1-Rev.13.4"], "Rev.12.13-Rev.13.4", "RED")
tiles("F3-single-12.18", ["Rev.12.13-Rev.12.17", "Rev.12.18", "Rev.13.1-Rev.13.4"], "Rev.12.13-Rev.13.4", "RED")
tiles("F4-end-22.22", ["Rev.22.18-Rev.22.22"], "Rev.22.18-Rev.22.21", "RED")
tiles("P2-last-verse", ["Rev.22.18-Rev.22.20", "Rev.22.21"], "Rev.22.18-Rev.22.21", "GREEN")
T = "ngram7.py"
cell(T, "P1-base", [BASE], "GREEN")
shared = "this unit opens where the seer turns toward a fresh scene of judgment and holds it"
cell(T, "F1-10-rows-shared-7gram", [row("SYN-N%d" % i, device_notes=shared) for i in range(10)], "RED")
# check_atomic_isolation: a classifier, not pass/fail; with ATOMIC_TYPES empty nothing may machine-clean
p = SYN + "/atomic_rows.jsonl"
open(p, "w", encoding="utf-8", newline="\n").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in
    [BASE, row("SYN-A2", span="Rev.12.13-Rev.12.17"), row("SYN-A3", span="Rev.22.18-Rev.22.21", confidence="low")]))
rc, out, j, err = run("check_atomic_isolation.py", [p])
scope = SYN + "/atomic_rows.jsonl.review_scope.json"
sj = json.load(open(scope, encoding="utf-8")) if os.path.exists(scope) else None   # exact path written by the tool
res["atomic_isolation"] = {"exit": rc, "stdout_tail": out[-600:], "stderr": err[-300:],
                           "review_scope_written_beside_input": sj is not None,
                           "machine_clean": None if sj is None else json.dumps(sj).count('"machine_clean"')}
# sweep: a search tool
w2 = rpw[(13, 1)].split()[1]
for args in (["--web", "Then I stood"], ["--web", "the sand of the sea"], ["--greek", w2]):
    rc, out, j, err = run("sweep.py", args)
    res.setdefault("sweep", []).append({"args": args, "exit": rc, "out": out[:500], "stderr": err[-200:]})

allmet = all(c["met"] for v in res["synthetic"].values() for c in v) and all(z["met"] for z in zone)
res["summary"] = {"selftests_pass": all(v2["result"] == "PASS" for v in res["selftests"].values() for v2 in v.values()),
                  "synthetic_cells": sum(len(v) for v in res["synthetic"].values()),
                  "synthetic_unmet": [(t, c["row"], c["expect"], c["got"]) for t, v in res["synthetic"].items() for c in v if not c["met"]],
                  "zone_direct_unmet": [z for z in zone if not z["met"]], "all_expected_met": allmet}
json.dump(res, open(O + "/work/test_results_%s.json" % RUN, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(json.dumps(res["summary"], ensure_ascii=False)[:2500])
print(json.dumps({t: {f: (v["result"], v["tail"][-2:]) for f, v in d.items()} for t, d in res["selftests"].items()}, ensure_ascii=False)[:2500])
