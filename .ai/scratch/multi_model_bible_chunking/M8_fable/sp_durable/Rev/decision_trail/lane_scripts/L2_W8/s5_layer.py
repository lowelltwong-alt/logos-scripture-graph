import json, sys, re, unicodedata, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W8\work"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib
sk = rev_lib.skeleton
P = print
EX = SP + r"\Rev\review\extracts\W8_word_study.v1.jsonl"
words = {}; byref = collections.defaultdict(list); lem = {}
with open(EX, encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0: continue
        r = json.loads(line)
        if "id" in r:
            words[r["id"]] = r; byref[(r["witness"], r["ref"])].append(r)
        else: lem[r["key"]] = r
def fv(r, k):
    x = r.get(k)
    if not isinstance(x, dict): return str(x)
    v = x.get("summary", x.get("value"))
    extra = {kk: vv for kk, vv in x.items() if kk not in ("value", "summary", "tier", "src", "key", "line", "position", "edition_word_index", "rule")}
    return "%s {%s|%s}%s" % (json.dumps(v, ensure_ascii=False), x.get("tier"), x.get("src"), (" +" + json.dumps(extra, ensure_ascii=False)[:160]) if extra else "")
def line(r):
    return "%s | %s | S=%s | PC=%s | PD=%s | L=%s | twin=%s | keys=%s" % (r["id"], r["token"], fv(r, "strongs"), fv(r, "parse_code"), fv(r, "parse_decoded"), fv(r, "lemma"), (r.get("twin") or {}).get("value") if isinstance(r.get("twin"), dict) else r.get("twin"), [k for k in r if k not in ("id", "ref", "witness", "index", "token", "aligned", "edition_word", "strongs", "parse_code", "parse_decoded", "lemma", "lexeme_keys", "twin")])
sb = next(r for r in words.values() if r["witness"] == "sbl")
P("SBL SAMPLE", json.dumps(sb, ensure_ascii=False)[:1800])
WANT = [("17.3", "ειδον"), ("17.6", "ειδον εθαυμασα"), ("17.8", "ειδες"), ("17.1", "πορνης"), ("17.2", "επορνευσαν πορνειας"), ("17.4", "πορνειας"), ("17.5", "πορνων"),
        ("17.10", "επεσον επεσαν"), ("17.17", "τελεσθωσιν τελεσθησονται"), ("18.1", "ειδον"), ("18.2", "επεσεν"), ("18.3", "οτι"), ("18.4", "ηκουσα εξελθε εξελθατε"),
        ("18.6", "αποδοτε"), ("18.7", "δοτε"), ("18.8", "ηξουσιν κατακαυθησεται κρινας"), ("18.9", "κλαυσουσιν κοψονται"), ("18.11", "κλαυσουσιν πενθησουσιν κλαιουσιν πενθουσιν"),
        ("18.14", "σου"), ("18.20", "ευφραινου ουρανε εκρινεν"), ("18.21", "ηρεν εβαλεν ευρεθη"), ("18.22", "ακουσθη ευρεθη σοι"), ("18.23", "φανη ακουσθη"),
        ("18.24", "αυτη αιματα αιμα ευρεθη"), ("19.1", "ηκουσα ημων"), ("19.2", "εκρινεν"), ("19.3", "δευτερον ειρηκεν ειρηκαν"), ("19.4", "επεσον επεσαν"),
        ("19.5", "εξηλθεν ημων φωνη"), ("19.6", "ημων"), ("19.8", "γαρ"), ("19.9", "λεγει γραψον"), ("19.10", "επεσα ειμι εἰμὶ συνδουλος")]
P("##### TOKENS")
for ref, forms in WANT:
    fs = set("".join(sk(x).split()) for x in forms.split())
    for wit in ("rp", "sbl"):
        for r in byref[(wit, "Rev." + ref)]:
            if "".join(sk(r["token"]).split()) in fs: P(line(r))
P("##### TWIN DISAGREEMENTS (identical form, decoded differs)")
def dec(r):
    x = r.get("parse_decoded"); v = x.get("value") if isinstance(x, dict) else None
    return v if isinstance(v, dict) else {}
keys_rp = collections.Counter(); keys_sbl = collections.Counter(); dis = []; npairs = 0
def norm(t): return "".join(ch for ch in unicodedata.normalize("NFC", t) if ch.isalpha()).lower()
for r in words.values():
    if r["witness"] != "rp": continue
    keys_rp.update(dec(r).keys())
    tw = r.get("twin"); tid = tw.get("value") if isinstance(tw, dict) else None
    if not tid or tid not in words: continue
    t = words[tid]; npairs += 1; keys_sbl.update(dec(t).keys())
    a, b = dec(r), dec(t)
    d = {k: (a[k], b[k]) for k in ("case", "gender", "number", "person", "mood") if k in a and k in b and str(a[k]).lower() != str(b[k]).lower()}
    if d: dis.append((r["id"], r["token"], tid, t["token"], norm(r["token"]) == norm(t["token"]), d, fv(r, "parse_code"), fv(t, "parse_code")))
P("pairs", npairs, "rp decoded keys", dict(keys_rp), "sbl decoded keys", dict(keys_sbl))
P("disagreements", len(dis), "identical-form", sum(1 for x in dis if x[4]))
for x in dis:
    if x[4]: P("  ", json.dumps(x, ensure_ascii=False)[:420])
c = collections.Counter(json.dumps(x[5], ensure_ascii=False) for x in dis if x[4])
P("summary identical-form:", c.most_common(12))
P("##### LEMMAS")
for key in ("G2919", "G5055", "G1208", "G1206", "G3754", "G4204", "G4203", "G4202"):
    r = lem.get(key)
    if not r: P(key, "NOT IN EXTRACT"); continue
    bo = r["book_occurrences"]
    P(key, "headwords", json.dumps(r["headwords"], ensure_ascii=False)[:200], "| book rp", bo.get("rp", {}).get("count"), bo.get("rp", {}).get("refs"), "tier", bo.get("tier"))
    lx = r.get("lexicon", {})
    for name, ents in lx.items():
        if isinstance(ents, list):
            for e in ents:
                txt = e.get("text", "") if isinstance(e, dict) else str(e)
                txt = re.sub(r"\s+", " ", txt)
                P("    ", name, e.get("key") if isinstance(e, dict) else None, e.get("tier") if isinstance(e, dict) else None, e.get("src") if isinstance(e, dict) else None, "|", txt[:260])
        else:
            P("    ", name, json.dumps(ents, ensure_ascii=False)[:200])
askeys = collections.Counter()
for r in lem.values():
    for e in (r.get("lexicon", {}).get("abbott_smith") or []):
        if isinstance(e, dict): askeys[e.get("key")] += 1
P("abbott_smith keys over extract:", dict(askeys))
P("##### SUITE FLAGS")
rep = json.load(open(OUT + r"\W8_rows.jsonl.validator_report.json", encoding="utf-8"))
P("top keys", list(rep.keys()))
def brief(o, depth=0, path=""):
    if isinstance(o, dict):
        for k2, v in o.items():
            if isinstance(v, (dict, list)) and depth < 3: brief(v, depth + 1, path + "/" + k2)
            else: P("  ", path + "/" + k2, json.dumps(v, ensure_ascii=False)[:300])
    elif isinstance(o, list):
        P("  ", path, "list len", len(o), json.dumps(o[:3], ensure_ascii=False)[:700])
for name in ("universals", "register"):
    for kk in rep:
        v = rep[kk]
        if isinstance(v, dict) and name in v: brief(v[name], 0, kk + "/" + name)
