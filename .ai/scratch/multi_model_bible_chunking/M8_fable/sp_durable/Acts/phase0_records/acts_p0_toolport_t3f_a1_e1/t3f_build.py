"""Acts T3F build: (1) measure the adjacent RP starts by code; (2) rebuild OUT/spec_t3.py = the pinned spec_t3.a1.py +
an appended T3F SUBS block (anchors verified count 1 against stage0's test); (3) stage once via run_stage.py into
OUT/stage; (4) if residual 0, copy the four staged files into the mirror's Acts/tools and verify digests."""
import hashlib, json, os, shutil, subprocess, sys
sys.dont_write_bytecode = True
OUT = os.path.dirname(os.path.abspath(__file__))
PIN_SPEC = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts\tool_candidates\spec_t3.a1.py"
PIN_SHA = "66bb17a04505d44d316f4ffafe519960f650b10803bea6790cda93f861a66df6"
MIR = os.path.join(OUT, "mirror", "M8", "sp_durable")
TOOLS4 = ["check_marks.py", "normalize_greek_in_json.py", "run_validator_suite.py", "_test_marks_tools_acts.py"]
sha = lambda b: hashlib.sha256(b).hexdigest()


def wjson(name, obj):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1); f.write("\n")


# (1) measure
sys.path.insert(0, os.path.join(MIR, "Acts", "tools"))
import acts_lib  # noqa: E402  (the mirror copy)
pm = json.load(open(os.path.join(MIR, "Acts", "pmarks_Acts.json"), encoding="utf-8"))
RPS, RPM = set(pm["rp_paragraph_starts"]), set(pm["rp_paragraph_midverse"])
pair = lambda k: tuple(int(x) for x in k.split(".")[1:])
key = lambda p: "Acts.%d.%d" % p
order = sorted(acts_lib.RP_VERSES)
nxt = lambda p: min((q for q in order if q > p), default=None)
adj_any = sorted((k for k in RPS if nxt(pair(k)) and key(nxt(pair(k))) in RPS | RPM), key=pair)
adj_start = [k for k in adj_any if key(nxt(pair(k))) in RPS]
adj_mid_only = [k for k in adj_any if key(nxt(pair(k))) not in RPS]
measure = {"script": "t3f_build.py", "script_sha256": sha(open(__file__, "rb").read()),
           "rule": "an RP start N (rp_paragraph_starts) whose next verse on the RP face (acts_lib.RP_VERSES order) carries an "
                   "RP mark (an rp_paragraph_starts or rp_paragraph_midverse key): W1 lets that neighbour meet a claim at N",
           "n_rp_starts": len(RPS), "count": len(adj_any), "verses": [k.split(".", 1)[1].replace(".", ":") for k in adj_any],
           "next_is_start": [k.split(".", 1)[1].replace(".", ":") for k in adj_start],
           "next_is_midverse_only": [k.split(".", 1)[1].replace(".", ":") for k in adj_mid_only],
           "next_of_12_25": key(nxt((12, 25))), "next_of_12_25_has_rp": key(nxt((12, 25))) in RPS | RPM}
wjson("adjacent_rp_starts.json", measure)
print(json.dumps({"adjacent": measure["count"], "verses": measure["verses"], "mid_only": measure["next_is_midverse_only"]}))

# (2) spec
src = open(PIN_SPEC, "rb").read()
assert sha(src) == PIN_SHA, "pinned spec changed"
test0 = open(os.path.join(OUT, "stage0", "_test_marks_tools_acts.py"), encoding="utf-8").read()
OLD1 = ('for k in sorted(RPM):\n    cmv("RP mid-verse pilcrow", JL(217, C), "RP pilcrow at %s (mid-verse)." % pcv(k), '
        '{"paragraph_mark_claim": False}, ref=k)\n')
ADD1 = '''# Acts T3F (created): an exact-verse vector for each RP start whose next RP-face verse also carries an RP mark (a start
# or a mid-verse pilcrow). W1 lets that neighbour meet a positive claim at N, so "every RP start" cannot see N dropped
# from what check_marks.py reads. A numbered absence claim with no span and no 'after' word reads N alone (readings(N);
# an absence claim never takes W1), so each vector below fires only while N is in the RP set check_marks.py reads.


def _f3_pair(k):
    return tuple(int(x) for x in k.split(".")[1:])


def _f3_next(p):
    return min((q for q in sorted(RP_VERSES) if q > p), default=None)


ADJ_RP = sorted((f3_k for f3_k in RPS if _f3_next(_f3_pair(f3_k)) and "Acts.%d.%d" % _f3_next(_f3_pair(f3_k)) in RP),
                key=_f3_pair)
check("Acts T3F: the RP starts whose next RP-face verse carries an RP mark, measured by code: %d (%s)"
      % (len(ADJ_RP), ", ".join(pcv(f3_k) for f3_k in ADJ_RP)), len(ADJ_RP) == @N@, ADJ_RP)
for f3_k in ADJ_RP:
    cmv("exact-verse RP start (W1 out of play)", "created", "No pilcrow stands at %s." % pcv(f3_k),
        {"false_mark_absence_claim": True}, ref=f3_k)
'''.replace("@N@", str(len(adj_any)))
OLD2 = "_spec.loader.exec_module(_cmm)\n"
ADD2 = '''# Acts T3F (created): the loaded mark sets, entry by entry. build_marks is fed each pmarks_Acts.json list ALONE, so no
# set can mask a drop from another (24:10 is an RP start and an RP mid-verse pilcrow; a WEB start and a WEB mid-verse
# mark can share a key): each must come back as exactly its own entries under exactly its own type. Then the module's
# own load path (its load_pmarks, then build_marks) is compared per type both ways, and MIDVERSE per face.
for f3_name, f3_field, f3_t in (("RP verse-start pilcrows", "rp_paragraph_starts", "RP"),
                                ("RP mid-verse pilcrows", "rp_paragraph_midverse", "RP"),
                                ("WEB paragraph starts", "web_paragraph_starts", "WEB"),
                                ("WEB mid-verse starts", "web_paragraph_midverse", "WEB"),
                                ("SBLGNT sign sites", "sbl_variant_sites", "SBL")):
    f3_want = set(pm[f3_field])
    f3_lm = _cmm.build_marks({f3_field: pm[f3_field]})
    f3_got = {k_ for k_, ts_ in f3_lm.items() if f3_t in ts_}
    f3_odd = {k_: ts_ for k_, ts_ in f3_lm.items() if ts_ != [f3_t]}
    check("Acts T3F loaded set, %s: build_marks reads each of the %d %s entries as %s and nothing else, entry by entry"
          % (f3_name, len(f3_want), f3_field, f3_t), f3_got == f3_want and not f3_odd,
          {"missing": sorted(f3_want - f3_got)[:12], "extra": sorted(f3_got - f3_want)[:12], "odd": sorted(f3_odd.items())[:6]})
F3_LM = _cmm.build_marks(_cmm.load_pmarks())
for f3_t, f3_want in (("RP", RPS | RPM), ("WEB", WEB), ("SBL", SBL)):
    f3_got = {k_ for k_, ts_ in F3_LM.items() if f3_t in ts_}
    check("Acts T3F loaded set on the module's own load path (load_pmarks, build_marks), %s: equal to pmarks_Acts.json "
          "both ways, entry by entry (%d)" % (f3_t, len(f3_want)), f3_got == f3_want,
          {"missing": sorted(f3_want - f3_got)[:12], "extra": sorted(f3_got - f3_want)[:12]})
check("Acts T3F loaded set: the module's load carries the types RP, WEB and SBL and no other",
      {x_ for ts_ in F3_LM.values() for x_ in ts_} == {"RP", "WEB", "SBL"}, sorted({x_ for ts_ in F3_LM.values() for x_ in ts_}))
for f3_t, f3_field in (("RP", "rp_paragraph_midverse"), ("WEB", "web_paragraph_midverse")):
    check("Acts T3F loaded set: MIDVERSE[%s] equals %s, entry by entry (%d)" % (f3_t, f3_field, len(set(pm[f3_field]))),
          set(_cmm.MIDVERSE[f3_t]) == set(pm[f3_field]), sorted(set(_cmm.MIDVERSE[f3_t]) ^ set(pm[f3_field]))[:12])
'''
for o in (OLD1, OLD2):
    assert test0.count(o) == 1, ("anchor count", test0.count(o), o[:60])
block = ("\n\n# ---- Acts T3F fix-up round 1 (attempt acts_p0_toolport_t3f_a1, execution acts_p0_toolport_t3f_a1#e1,\n"
         "# claude-opus-5-5, grader_fallback OW-25). Created vectors only: no tool behaviour changes. Each entry is exact\n"
         "# (count 1) against the output of the entries above; appended to the test's list.\n"
         "SUBS['_test_marks_tools_acts.py'] = list(SUBS['_test_marks_tools_acts.py']) + [\n"
         "    (%r,\n     %r,\n     1),\n    (%r,\n     %r,\n     1),\n]\n" % (OLD1, OLD1 + ADD1, OLD2, OLD2 + ADD2))
body = src.decode("utf-8").rstrip("\n") + "\n" + block
with open(os.path.join(OUT, "spec_t3.py"), "w", encoding="utf-8", newline="\n") as f:
    f.write(body)
spec_sha = sha(body.encode("utf-8"))
print(json.dumps({"spec_sha256": spec_sha, "crlf": body.count("\r\n")}))
if "--no-stage" in sys.argv:
    sys.exit(0)

# (3) stage
p = subprocess.run([sys.executable, "-B", os.path.join(OUT, "run_stage.py"), "stage", "adapter_report.json"],
                   capture_output=True)
print(p.stdout.decode("utf-8")[-2500:], p.stderr.decode("utf-8")[-800:])
rep = json.load(open(os.path.join(OUT, "adapter_report.json"), encoding="utf-8"))
if p.returncode or rep["residual_count"]:
    sys.exit(1)

# (4) mirror
dst = os.path.join(MIR, "Acts", "tools")
mirrored = {}
for n in TOOLS4:
    shutil.copyfile(os.path.join(OUT, "stage", n), os.path.join(dst, n))
    mirrored[n] = sha(open(os.path.join(dst, n), "rb").read()) == sha(open(os.path.join(OUT, "stage", n), "rb").read())
wjson("mirror_install.json", {"spec_sha256": spec_sha, "copied_to": "mirror/M8/sp_durable/Acts/tools", "digest_match": mirrored})
print(json.dumps({"mirrored": mirrored}))
