"""Every place in Revelation's reviews and rulings (parts 1 to 10) where a run says that something was not read, not seen, truncated, skimmed or not checked. Every text of every field is searched."""
import collections, json, re
from pathlib import Path
L = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\landed"); out = []; n = collections.Counter()
NEG = r"(?:not|never|n't|without|un)"; PAT = re.compile(r"(%s\s?(?:\w+\s){0,4}(?:read|opened|seen|viewed|displayed|printed|shown|loaded|reviewed|re-read|inspected|consulted)\b|truncat\w+|skimm\w+|sampled|sampling|partial(?:ly)?|in part\b|only (?:the )?(?:first|counts|excerpts|summar\w+|findings)|cut off|too (?:large|long|big)|context (?:window|limit|budget|was)|compact(?:ed|ion)|out of (?:context|budget)|by script only|did not (?:open|read|see|re-?check|re-?measure|test|run)|were not (?:re-?checked|re-?measured|opened|read|tested|run)|was not (?:re-?checked|re-?measured|opened|read|tested|run))" % NEG, re.I)
def leaves(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, p + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, p + "[%d]" % i)
    elif isinstance(o, str): yield p, o
files = sorted(p for p in L.glob("*.json") if re.match(r"(lens|ruling|fixup|changes)", p.name)); F = {}
for f in files:
    d = json.loads(f.read_text(encoding="utf-8")); top = collections.Counter()
    for p, s in leaves(d):
        for m in PAT.finditer(s):
            k = re.split(r"[/\[]", p)[1]; top[k] += 1; out.append({"file": f.name, "field": p, "match": m[0], "text": s if len(s) < 700 else s[max(0, m.start() - 300):m.end() + 350]}); break
    F[f.name] = (d.get("unresolved_uncertainty"), top); n.update(top)
print(len(files), "files;", len(out), "texts match; by field:", n.most_common(14))
Path("admissions_raw.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
U = [o for o in out if o["field"].startswith(("/unresolved_uncertainty", "/limit", "/e19", "/not_checked", "/summary", "/tool_runs"))]; print(len(U), "in the fields on limits")
for o in U: print("*", o["file"][:-5].replace("lens_", "").replace("ruling_", ""), o["field"].split("/")[1][:26], "|", re.sub(r"\s+", " ", o["text"])[:330])
