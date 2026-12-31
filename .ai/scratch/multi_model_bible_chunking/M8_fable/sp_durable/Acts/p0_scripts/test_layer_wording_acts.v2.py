"""Put example sentences about the original-language layer through Acts' part validator and validator suite, one sentence
per run, against the same rows without it. Reads the mirror's tools; writes only under WORKROOT.
usage: test_layer_wording_acts.v2.py MIRROR_SP FIXTURE_ROWS WORKROOT"""
import concurrent.futures as cf, json, subprocess, sys
from pathlib import Path

SP, FIX, WORK = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
D, B = "device_notes", "boundary_rationale"
CASES = {  # name: (field, sentence)
    "baseline": (D, ""),
    "r2_two_parsings": (D, "At 1:8 the two editions parse one word differently, and neither parsing is preferred [REPORTED]."),
    "r2_fused_and": (D, "The word that opens 7:4's second half joins the word for and to the word for from there [REPORTED]."),
    "r2_break_inside_verse": (B, "The real break falls inside 1:26, between the lots and the count of the eleven [INFERRED]."),
    "r2_read_two_ways": (D, "The words of 1:5 can be read of that day alone or of later hearers too, and the row rests on neither [INFERRED]."),
    "r2_doubt": ("counterevidence", "The doubt is whether 1:12 opens a scene or closes one, and a change of speaker there would settle it [INFERRED]."),
    "r2_abbott_smith_join": (D, "That this Abbott-Smith entry belongs to the word at 1:3 rests on spelling alone [INFERRED]."),
    "r2_contested_count": (D, "RP has G2411 25 times in Acts, and the layer leaves SBLGNT's words for it contested [MEASURED]."),
    "r2_teaching_warns": (D, "Many churches hold another view of 1:5 [ASSUMED]."),
    "acts_parse": (D, "The verb «ἐποιησάμην» (1:1) is tagged aorist middle indicative [REPORTED]."),
    "acts_parse_in_rationale": (B, "The verb «ἐποιησάμην» (1:1) is tagged aorist middle indicative [REPORTED]."),
    "acts_gloss": (D, "The lexicon glosses G3056 at 1:1 as a word or account [REPORTED]."),
    "acts_count": (D, "G1096 occurs 126 times in Acts' Byzantine text [MEASURED]."),
    "acts_usage_reading": (D, "Usage of G3056 elsewhere in Acts favours the sense of a written account here [INFERRED]."),
    "acts_other_nt_measured": (D, "G3056 also stands in Luke 1:4 [MEASURED]."),
    "acts_other_nt_reported": (D, "G3056 also stands in Luke 1:4 [REPORTED]."),
    "acts_other_nt_no_verse": (D, "G3056 also stands in Luke's prologue [MEASURED]."),
    "acts_two_tags": (D, "RP tags the form as middle and SBLGNT as passive, and neither is preferred [REPORTED]."),
    "acts_24_7_gap": (D, "No lexical data exists for 24:7 [UNAVAILABLE]."),
    "acts_24_7_own_parse": (D, "The verb at 24:7 reads as an aorist indicative [INFERRED]."),
    "acts_hebrew_number": (D, "The lexicon entry for G3056 names the Hebrew word H1697 [REPORTED]."),
    "mark_reported_source": (D, "The verb «ἐποιησάμην» (1:1) is tagged aorist middle indicative (REPORTED: lexical_layer.py)."),
    "mark_measured_source": (D, "G1096 occurs 126 times in Acts' Byzantine text (MEASURED: lexical_layer.py)."),
    "mark_bare_paren": (D, "The verb «ἐποιησάμην» (1:1) is tagged aorist middle indicative (REPORTED)."),
    "bracket_with_source": (D, "The verb «ἐποιησάμην» (1:1) is tagged aorist middle indicative [REPORTED: lexical_layer.py]."),
    "file_named_in_prose": (D, "By lexical_layer.py the verb «ἐποιησάμην» (1:1) is aorist middle indicative [REPORTED]."),
    "other_nt_outside_span": (D, "G3056 also stands in Romans 9:6 [REPORTED]."),
    "other_nt_not_an_acts_verse": (D, "G3056 also stands in 1 Corinthians 15:54 and in Luke 24:44 [REPORTED]."),
    "other_nt_abbrev_dot": (D, "G3056 also stands in 1Cor.15.54 [REPORTED]."),
    "other_nt_no_verse": (D, "G3056 carries the sense of a message in Romans and in Colossians [REPORTED]."),
    "other_nt_count": (D, "G3056 occurs more often in John's Gospel than in Mark's [MEASURED]."),
    "other_nt_in_rationale": (B, "G3056 also stands in Romans 9:6 [REPORTED]."),
    "other_nt_not_acts_rationale": (B, "G3056 also stands in 1 Corinthians 15:54 [REPORTED]."),
    "other_nt_15_34": (D, "G0994 also stands in Mark 15:34 [REPORTED]."),
    "other_nt_8_37_colon": (D, "G5245 also stands in Romans 8:37 [REPORTED]."),
    "other_nt_15_34_in_words": (D, "G0994 also stands in Mark's account of the cry from the cross [REPORTED]."),
}
# The forms Acts' validator must refuse; every other sentence must pass with no problem and no new suite flag.
REFUSED = {"mark_reported_source", "mark_measured_source", "mark_bare_paren", "bracket_with_source", "file_named_in_prose",
           "other_nt_15_34", "other_nt_8_37_colon"}


def py(*a):
    return subprocess.run([sys.executable, "-B", "-X", "utf8", *map(str, a)], capture_output=True, text=True, encoding="utf-8", cwd=str(SP))


def run(name):
    field, text = CASES[name]
    rows = [json.loads(x) for x in FIX.read_text(encoding="utf-8").splitlines() if x.strip()]
    if text: rows[0][field] = rows[0][field].rstrip(".") + ". " + text
    rows[0]["strong_or_hebrew_tags_used"], rows[0]["provenance"] = ["G1096", "G3056"], ["lexical_layer.py"]
    d = WORK / name; d.mkdir(parents=True)
    f = d / "rows.jsonl"
    f.write_bytes(("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n").encode("utf-8"))
    p = py(SP / "Acts/writer_lanes/_validate_writer_part_acts.py", f, "--part", "W01", "--book-dir", SP / "Acts")
    (d / "part.out").write_bytes((p.stdout + p.stderr).encode("utf-8"))
    try: v = json.loads(p.stdout[p.stdout.index("{"):p.stdout.rindex("}") + 1])
    except ValueError: v = {"problems": ["UNPARSED " + (p.stdout + p.stderr)[-300:]], "warnings": []}
    s = py("Acts/tools/run_validator_suite.py", f)
    (d / "suite.out").write_bytes((s.stdout + s.stderr).encode("utf-8"))
    rep = json.loads((d / "rows.jsonl.validator_report.json").read_text(encoding="utf-8"))
    flags = {k: w.get("flags") for k, w in rep.items() if isinstance(w, dict) and isinstance(w.get("flags"), list)}
    per = json.loads(s.stdout[s.stdout.index("{"):s.stdout.rindex("}") + 1])["per_check"] if "{" in s.stdout else {}
    return name, p.returncode, v.get("problems", []), v.get("warnings", []), per, flags


with cf.ThreadPoolExecutor(3) as ex: got = {r[0]: r for r in ex.map(run, CASES)}
base = got["baseline"]
for n, (_, rc, prob, warn, per, flags) in got.items():
    changed = {k: "%s -> %s" % (base[4].get(k), v) for k, v in per.items() if v != base[4].get(k)}
    new = {k: [json.dumps(x, ensure_ascii=False)[:230] for x in v if x not in (base[5].get(k) or [])] for k, v in flags.items()}
    print("## %s: part rc %d; problems %s; new warnings %s; suite changes %s; new flags %s" % (
        n, rc, [str(x)[:260] for x in prob], [str(x)[:200] for x in warn if x not in base[3]], changed, {k: v for k, v in new.items() if v}))
bad = [n for n, (_, rc, prob, _w, _p, flags) in got.items()
       if (rc != 0) != (n in REFUSED) or (n not in REFUSED and any(x not in (base[5].get(k) or []) for k, v in flags.items() for x in v))]
print("SENTENCES %d, refused as expected %d, passed %d, UNEXPECTED %d %s" % (len(got) - 1, len(REFUSED), len(got) - 1 - len(REFUSED), len(bad), bad))
sys.exit(1 if bad else 0)
