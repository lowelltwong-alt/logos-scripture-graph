# Lane L1F W2 follow-up: tool report summaries, inventory formula detail, pmarks notes, extract lookups, attribution.
import json
import re
import sys

sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
SPREV = SP + r"\Rev"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W2\work"
out = open(WORK + "\\s3_out.txt", "w", encoding="utf-8", newline="\n")


def P(*a):
    out.write(" ".join(str(x) for x in a) + "\n")


def short(v, n=300):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...<%d>" % len(s)


rows = [json.loads(x) for x in open(WORK + "\\W2_rows.jsonl", encoding="utf-8").read().split("\n") if x.strip()]

P("== 1. SUITE REPORT")
rep = json.load(open(WORK + "\\W2_rows.jsonl.validator_report.json", encoding="utf-8"))
P("top keys:", list(rep.keys()))
for k, v in rep.items():
    if isinstance(v, dict):
        P(" ", k, "->", {kk: (short(vv, 80) if not isinstance(vv, (dict, list)) else "%s(%d)" % (type(vv).__name__, len(vv))) for kk, vv in v.items()})
    else:
        P(" ", k, "->", short(v, 200))


def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, path + "/" + str(k))
    elif isinstance(o, list):
        yield path, o


reg = None
for k in ("checks", "members", "results", "per_member"):
    if k in rep and isinstance(rep[k], dict) and "register" in rep[k]:
        reg = rep[k]["register"]
P("register member found:", reg is not None)
if reg is not None:
    P("  register keys:", list(reg.keys()) if isinstance(reg, dict) else type(reg).__name__)
    for path, lst in walk(reg):
        if lst and isinstance(lst[0], dict):
            kinds = {}
            for it in lst:
                key = it.get("rule") or it.get("kind") or it.get("check") or it.get("type") or "?"
                kinds.setdefault(str(key), []).append(it)
            P("  list", path, "n", len(lst))
            for key, its in kinds.items():
                P("     ", key, len(its), "sample:", short(its[0], 420))
        elif lst:
            P("  list", path, "n", len(lst), "sample:", short(lst[0], 300))
# flags per member wherever they live
for path, lst in walk(rep):
    if "register" in path:
        continue
    if lst and re.search(r"flag|warn|problem|defect|red|hit", path, re.I):
        P("  nonempty", path, len(lst), short(lst[0], 260))

P("== 2. PART VALIDATOR")
part = json.load(open(WORK + "\\tool_part.txt", encoding="utf-8"))
P("keys:", list(part.keys()))
for k, v in part.items():
    if k != "warnings":
        P(" ", k, "->", short(v, 300))
P("  warnings:", len(part.get("warnings", [])))
for w in part.get("warnings", []):
    if "T3B-2" not in w:
        P("    ", w)
P("  T3B-2 decimal warnings:", sum(1 for w in part.get("warnings", []) if "T3B-2" in w))
P("== 3. CITATION SWEEP")
P(open(WORK + "\\tool_citation.txt", encoding="utf-8").read())

P("== 4. INVENTORY FORMULAE")
inv = json.load(open(SPREV + "\\rev_device_inventory.json", encoding="utf-8"))
fo = inv["formulae"]
P("formulae type", type(fo).__name__, "n", len(fo))
ents = fo.items() if isinstance(fo, dict) else [(e.get("key") or e.get("id") or str(i), e) for i, e in enumerate(fo)]
first = True
for key, e in ents:
    if first:
        P("  entry keys:", list(e.keys()))
        first = False
    blob = json.dumps(e, ensure_ascii=False)
    fam = e.get("family")
    if fam in ("letter", "letter_control") or re.search(r"coming|tachu|erchomai", key, re.I):
        rpv = e.get("rp", {}) if isinstance(e.get("rp"), dict) else {}
        sbv = e.get("sbl", {}) if isinstance(e.get("sbl"), dict) else {}
        P("  ", key, "| family", fam, "| pattern", short(e.get("pattern"), 90), "| rp", short(rpv.get("verses", e.get("rp_verses")), 150), "| sbl", short(sbv.get("verses", e.get("sbl_verses")), 150),
          "| disagree", short(e.get("witness_disagreements", e.get("disagreements")), 200))
P("how_these_are_used n:", len(inv.get("how_these_are_used", [])))
P("attribution:", inv["attribution"])
for r in rows:
    tail = r["device_notes"].split("\n")[-2:]
    P("  ", r["decision_id"], "attribution lines equal inventory's:", tail == [inv["attribution"]["greek"], inv["attribution"]["english"]])

P("== 5. PMARKS NOTES")
pm = json.load(open(SPREV + "\\pmarks_Rev.json", encoding="utf-8"))
P("midverse note:", pm["rp_paragraph_midverse_note"])
P("rp_paragraph_note:", pm["rp_paragraph_note"])
d = pm["rp_sbl_differences"]
P("differences type", type(d).__name__, short(d if not isinstance(d, (dict, list)) else (list(d.items())[:1] if isinstance(d, dict) else d[:3]), 300))
P("rp_sbl_note:", short(pm.get("rp_sbl_note"), 500))
P("sbl_variant_note:", short(pm.get("sbl_variant_note"), 400))
P("sites 2:1:", pm["sbl_variant_sites"].get("Rev.2.1"), "| 2:5:", pm["sbl_variant_sites"].get("Rev.2.5"))

P("== 6. EXTRACT LOOKUPS")
want = {("rp", "Rev.2.20"): None, ("rp", "Rev.2.23"): None, ("rp", "Rev.2.24"): None, ("rp", "Rev.2.25"): None, ("rp", "Rev.2.10"): None, ("rp", "Rev.2.9"): None}
with open(SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        if i == 1:
            h = json.loads(line)
            P("how:", h["how"])
            P("sources:", short(h["sources"], 800))
            continue
        if '"witness":"rp"' not in line[:120]:
            continue
        dd = json.loads(line)
        if (dd["witness"], dd["ref"]) in want:
            pd = dd.get("parse_decoded", {})
            val = pd.get("value") or {}
            if val.get("person") or val.get("part_of_speech", "").lower().startswith(("personal", "verb")) or "Verb" in str(pd.get("summary")):
                P("  line %d" % i, dd["id"], dd["token"], "| code", dd["parse_code"].get("value"), "tier", dd["parse_code"].get("tier"), "src", dd["parse_code"].get("src"),
                  "| decoded:", pd.get("summary") or json.dumps(val, ensure_ascii=False), "tier", pd.get("tier"), "src", pd.get("src"))
out.close()
print("s3 done")
