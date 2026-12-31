# Lane L1F W1: run the pinned tools on the private copy (or on the copy named in argv[1]), plus lens checks.
import json, os, re, subprocess, sys, unicodedata, hashlib

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W1\work"
TOOLS = SP + r"\Rev\tools"
ROWS = sys.argv[1] if len(sys.argv) > 1 else WORK + r"\W1_rows.jsonl"
TAG = sys.argv[2] if len(sys.argv) > 2 else "orig"
LENS = TAG == "orig"
out = []


def P(*a):
    out.append(" ".join(str(x) for x in a))


def clip(s, n=300):
    s = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...<" + str(len(s)) + ">"


env = dict(os.environ)
env.update({"PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"})
RUNS = [
    ("run_validator_suite", [TOOLS + r"\run_validator_suite.py", ROWS]),
    ("check_tiling", [TOOLS + r"\check_tiling.py", ROWS, "--range", "Rev.1.1-Rev.1.20"]),
    ("citation_sweep", [TOOLS + r"\citation_sweep.py", ROWS]),
    ("check_marks", [TOOLS + r"\check_marks.py", ROWS]),
    ("validate_writer_part", [SP + r"\Rev\writer_lanes\_validate_writer_part_rev.py", ROWS, "--part", "W1"]),
]
runlog = []
P("rows file", ROWS, "sha256", hashlib.sha256(open(ROWS, "rb").read()).hexdigest())
for name, args in RUNS:
    r = subprocess.run([sys.executable, "-B"] + args, cwd=TOOLS, env=env, capture_output=True, timeout=600)
    so = r.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
    se = r.stderr.decode("utf-8", "replace").replace("\r\n", "\n")
    with open(WORK + "\\tool_" + TAG + "_" + name + ".txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(so + "\n---STDERR---\n" + se)
    runlog.append({"tool": name, "args": " ".join(a.replace(SP, "SP").replace(WORK, "OUT\\work") for a in args[1:]), "rc": r.returncode, "stdout_chars": len(so), "stderr_chars": len(se)})
    P("#### TOOL", name, "rc", r.returncode, "stdout", len(so), "stderr", len(se))
    if name == "citation_sweep":
        try:
            j = json.loads(so)
            for k, v in j.items():
                if isinstance(v, (list, dict)):
                    P("  ", k, type(v).__name__, len(v), clip(v, 260) if v else "")
                else:
                    P("  ", k, clip(v, 200))
        except Exception as e:
            P("  (not JSON)", e, clip(so, 1500))
    else:
        P(clip(so, 2600) if len(so) <= 2600 else so[:900] + "\n ...<cut>...\n" + so[-1700:])
    if se.strip():
        P("  STDERR:", clip(se, 500))
with open(WORK + "\\runlog_" + TAG + ".json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(runlog, f, ensure_ascii=False, indent=1)
try:
    rep = json.load(open(ROWS + ".validator_report.json", encoding="utf-8"))
    P("#### validator_report keys", list(rep.keys()))
    P("summary:", clip(rep.get("summary"), 1500))
    for k, v in rep.items():
        if isinstance(v, dict) and "status" in v:
            P("  member", k, v.get("status"), clip({a: b for a, b in v.items() if a not in ("status", "stdout", "output", "raw")}, 300))
    mem = rep.get("members")
    if isinstance(mem, dict):
        for k, v in mem.items():
            P("  member", k, clip(v, 420))
    elif isinstance(mem, list):
        for v in mem:
            P("  member", clip(v, 420))
    P("triage_flags:", clip(rep.get("triage_flags"), 1500))
except Exception as e:
    P("validator report not read:", e)

if LENS:
    rows = [json.loads(l) for l in open(ROWS, encoding="utf-8").read().split("\n") if l.strip()]
    pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
    P("#### pmarks sbl_variant_sites values (ch1, 2:1)")
    for v in ["Rev.1.%d" % i for i in range(1, 21)] + ["Rev.2.1"]:
        if v in pm["sbl_variant_sites"]:
            P("  ", v, clip(pm["sbl_variant_sites"][v], 160))
    P("sbl_variant_note:", clip(pm["sbl_variant_note"], 400))
    P("rp_sbl_note:", clip(pm["rp_sbl_note"], 300))

    P("#### sentences/entries with a grammatical-label word and no INFERRED tier")
    TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
    GL = re.compile(r"first[- ]person|third[- ]person|second[- ]person|grammatical person|the first person|the third person|object of|participle|verbless|finite verb|narrative verb|temporal clause|case in|new voice|changes speaker|change of person")
    FIELDS = {"boundary_rationale": "BR", "strongest_rejected_alternative": "SRA", "device_notes": "DN"}
    for r in rows:
        for k, code in FIELDS.items():
            for s in re.split(r"(?<=[.)])\s+(?=[A-Z\u0391-\u03a9\u201c])", r[k]):
                tiers = TIER.findall(s)
                if GL.search(s) and "INFERRED" not in tiers:
                    P(r["decision_id"], code, tiers, "::", s)
        for i, e in enumerate(r["boundary_evidence_refs"]):
            tiers = TIER.findall(e)
            if GL.search(e) and "INFERRED" not in tiers:
                P(r["decision_id"], "REF%d" % i, tiers, "::", e)

    P("#### leg-/eip- tokens in RP 1:1-1:20 (fold), per verse")
    RPV = {}
    for line in open(SP + r"\Rev\Rev_rp.txt", encoding="utf-8").read().split("\n"):
        if line.strip():
            a, b = line.split("\t", 1)
            RPV[a] = b

    def fold(t):
        d = unicodedata.normalize("NFD", t)
        d = "".join(c for c in d if not unicodedata.combining(c)).casefold()
        return "".join(c for c in d if c.isalpha())
    hits = {}
    for i in range(1, 21):
        v = "Rev.1.%d" % i
        toks = RPV[v].split()
        hs = ["%d:%s" % (n, fold(t)) for n, t in enumerate(toks) if fold(t).startswith(("\u03bb\u03b5\u03b3", "\u03b5\u03b9\u03c0"))]
        if hs:
            hits[v] = hs
    P(" ", json.dumps(hits, ensure_ascii=False))
    P("  eis count in RP 1:11:", sum(1 for t in RPV["Rev.1.11"].split() if fold(t) == "\u03b5\u03b9\u03c3"))

    P("#### extract: RP verb tokens 1:7-1:20 (index token parse_code mood/person, tier, src)")
    verbs = {}
    lem = {}
    with open(SP + r"\Rev\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8") as f:
        for n, line in enumerate(f):
            if n == 0 or '"witness":"rp"' not in line[:200]:
                continue
            o = json.loads(line)
            if o.get("witness") != "rp":
                continue
            pdv = (o.get("parse_decoded") or {}).get("value") or {}
            pos = str(pdv.get("part_of_speech", ""))
            ref = o["ref"]
            c, v = ref.split(".")[1:]
            if c == "1" and pos.lower().startswith("verb") and int(v) >= 7:
                verbs.setdefault(ref, []).append("%d %s %s [%s] tier=%s src=%s" % (o["index"], o["token"], o["parse_code"]["value"], (o["parse_decoded"].get("summary") or ""), o["parse_code"].get("tier"), o["parse_code"].get("src")))
            if (ref, o["index"]) in (("Rev.1.7", 1), ("Rev.1.8", 16)) or (ref in ("Rev.1.7", "Rev.1.8") and fold(o["token"]).startswith("\u03b5\u03c1\u03c7")):
                lem[ref + ":" + str(o["index"])] = [o["token"], (o.get("lemma") or {}).get("value"), (o.get("lemma") or {}).get("tier"), (o.get("lemma") or {}).get("src"), o.get("lexeme_keys")]
    for ref in sorted(verbs, key=lambda x: int(x.split(".")[2])):
        P(" ", ref[4:], " | ".join(verbs[ref]))
    P("  lemma probes:", json.dumps(lem, ensure_ascii=False))

    P("#### unquoted WEB 5-grams in row prose (curly-quoted text removed)")
    WEBV = {}
    ch = 0
    cur = None
    for line in open(SP + r"\Rev\Rev_web_clean.txt", encoding="utf-8").read().split("\n"):
        m = re.match(r"=+ REVELATION (\d+) =+", line)
        if m:
            ch = int(m.group(1))
            continue
        m = re.match(r"\[v\] (\d+)\s?(.*)", line)
        if m:
            cur = (ch, int(m.group(1)))
            WEBV[cur] = m.group(2)
            continue
        if cur and line.strip() and not line.startswith("="):
            WEBV[cur] += " " + line.lstrip("\u00b6 |").strip()

    def words(s):
        return re.findall(r"[a-z\u2019]+", s.replace("[fn]", " ").lower())
    grams = {}
    for (c, v), t in WEBV.items():
        if c <= 2:
            w = words(t)
            for i in range(len(w) - 4):
                grams.setdefault(" ".join(w[i:i + 5]), (c, v))
    n = 0
    for r in rows:
        for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
            t = re.sub("\u201c[^\u201d]*\u201d", " ", r[k])
            w = words(t)
            for i in range(len(w) - 4):
                g = " ".join(w[i:i + 5])
                if g in grams:
                    n += 1
                    P("  ", r["decision_id"], k, repr(g), "WEB", grams[g])
    P("  unquoted WEB 5-gram hits:", n)

    P("#### exact-once counts for candidate correction anchors")
    CAND = [
        ("W1-002", "device_notes", "The RP words quoted at 1:4 and 1:5 as seam evidence stand contiguously and without a sign in SBLGNT's verses"),
        ("W1-003", "strongest_rejected_alternative", "the speech formula inside 1:8 mark an end or a new voice, and RP sets a pilcrow"),
        ("W1-004", "boundary_rationale", "That is a new first-person self-naming that begins narrative, and RP sets a pilcrow at 1:9"),
        ("W1-004", "strongest_rejected_alternative", "carries its own speech formula, and RP sets a pilcrow at 1:8"),
        ("W1-005", "boundary_rationale", "(rp:Rev.1.12), and book_strategy_Rev.md §8 rule 6 names a narrative verb"),
        ("W1-005", "boundary_rationale", "stays the object of the verb at 1:12, and there is no RP pilcrow"),
        ("W1-005", "strongest_rejected_alternative", "1:12 opens with a first-person narrative verb, an end signal under"),
        ("W1-006", "boundary_rationale", "in participles and verbless clauses, and the next first-person finite verb stands at 1:17"),
        ("W1-007", "boundary_rationale", "after the RP pilcrow mid-verse at 2:1 following pmarks_Rev.json (EXTRACTED)."),
    ]
    byid = {r["decision_id"]: r for r in rows}
    for rid, field, old in CAND:
        P("  ", rid, field, "count", byid[rid][field].count(old), "::", clip(old, 80))
    P("  W1-003 REF3:", byid["W1-003"]["boundary_evidence_refs"][3].count(" in the first person with the speech formula "), byid["W1-003"]["boundary_evidence_refs"][3].endswith(" in rev_device_inventory.json (EXTRACTED)"))
    P("  W1-004 REF0:", byid["W1-004"]["boundary_evidence_refs"][0].count(" inside the verse, ALPHA_OMEGA by "))

with open(WORK + "\\tools_report_" + TAG + ".txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("tools_report_" + TAG + ".txt", sum(len(x.encode("utf-8")) + 1 for x in out), "bytes;", json.dumps(runlog))
