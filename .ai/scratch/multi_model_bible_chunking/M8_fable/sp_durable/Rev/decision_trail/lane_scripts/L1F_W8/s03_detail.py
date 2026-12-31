# L1F W8 detail: suite triage flags, extract parse codes, token-indexed verses, KAI_EDOTHE windows.
import collections
import io
import json
import re

SP = "C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable\\sp_durable"
WORK = "C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\436798171448\\scratchpad\\rev_r\\lane_L1F_W8\\work"
rep = io.StringIO()


def P(*a):
    rep.write(" ".join(str(x) for x in a) + "\n")


def trunc(s, n):
    return s if len(s) <= n else s[:n] + " ...[+%d]" % (len(s) - n)


with open(WORK + "\\W8_rows.jsonl.validator_report.json", "r", encoding="utf-8") as f:
    sj = json.load(f)
for name in ("universals", "register"):
    m = sj[name]
    s = json.dumps(m, ensure_ascii=False)
    P("## SUITE", name, type(m).__name__, "chars", len(s), "keys", list(m.keys()) if isinstance(m, dict) else "")
    if isinstance(m, dict):
        for k, v in m.items():
            if isinstance(v, list):
                P("  %s: list(%d)" % (k, len(v)))
                cnt = collections.Counter()
                for it in v:
                    if isinstance(it, dict):
                        key = tuple(str(it.get(x)) for x in ("rule", "check", "kind", "type", "code", "class", "family", "word", "term") if x in it)
                        cnt[key] += 1
                for key, c in cnt.most_common(25):
                    P("     %s x%d" % (key, c))
                for it in v[:4]:
                    P("     e.g.", trunc(json.dumps(it, ensure_ascii=False), 420))
            elif isinstance(v, dict):
                P("  %s: dict %s" % (k, trunc(json.dumps(v, ensure_ascii=False), 700)))
            else:
                P("  %s: %s" % (k, trunc(str(v), 1500)))


def read_tsv(p):
    d = {}
    with open(p, "r", encoding="utf-8", newline="") as f:
        for line in f.read().split("\n"):
            if line.strip():
                ref, _, text = line.partition("\t")
                m = re.match(r"Rev\.(\d+)\.(\d+)$", ref)
                d[(int(m.group(1)), int(m.group(2)))] = text
    return d


RP = read_tsv(SP + "\\Rev\\Rev_rp.txt")
P("## TOKEN INDEX (Rev_rp.txt split on spaces)")
for k in [(17, 12), (17, 16), (18, 6), (18, 7), (18, 8), (18, 9), (18, 17), (18, 18), (18, 19), (18, 20), (19, 7), (19, 8), (19, 10)]:
    P("%d:%d | %s" % (k[0], k[1], " ".join("%d:%s" % (i, t) for i, t in enumerate(RP[k].split(" ")))))

P("## EXTRACT PARSE CODES (rp word rows; verbs and personal pronouns)")
want = set("Rev.%d.%d" % k for k in [(18, 4), (18, 5), (18, 6), (18, 7), (18, 8), (18, 9), (18, 10), (19, 6), (19, 7), (19, 8), (19, 9), (19, 10)])
per = collections.OrderedDict()
tiers = collections.Counter()
with open(SP + "\\Rev\\review\\extracts\\W8_word_study.v1.jsonl", "r", encoding="utf-8") as f:
    first = True
    for line in f:
        if first:
            first = False
            continue
        o = json.loads(line)
        if o.get("witness") != "rp" or o.get("ref") not in want:
            continue
        pc = o.get("parse_code") or {}
        code = str(pc.get("value"))
        tiers[(pc.get("tier"), pc.get("src"))] += 1
        if code.startswith("V-") or code.startswith("P-") or re.search(r"-[12][SP]$", code):
            per.setdefault(o["ref"], []).append("%s:%s[%s]" % (o.get("index"), o.get("token"), code))
P("parse_code tier/src over these verses:", dict(tiers))
for ref, items in per.items():
    P("%s | %s" % (ref, " ".join(items)))

P("## KAI_EDOTHE family verses, window at the verb (Rev_rp.txt)")
with open(SP + "\\Rev\\rev_device_inventory.json", "r", encoding="utf-8") as f:
    inv = json.load(f)
for c, v in inv["citation_sweep_constants"]["KAI_EDOTHE_PAIRS"]:
    t = RP[(c, v)]
    toks = t.split(" ")
    P("%d:%d | head: %s" % (c, v, " ".join(toks[:5])))
P("## LEGEIN head of 19:6 and 19:1 in RP:", [t for t in RP[(19, 6)].split(" ") if t.startswith("λέγ") or t.startswith("λεγ")], [t for t in RP[(19, 1)].split(" ") if t.startswith("λέγ") or t.startswith("λεγ")])

with open(WORK + "\\s03_report.txt", "wb") as f:
    f.write(rep.getvalue().encode("utf-8"))
print("s03 report chars", len(rep.getvalue()), "lines", rep.getvalue().count("\n"))
