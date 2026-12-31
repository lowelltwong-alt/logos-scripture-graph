import json, os, collections, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W5\work"
rep = json.load(open(os.path.join(WORK, "W5_rows.jsonl.validator_report.json"), encoding="utf-8"))
print("REPORT keys", list(rep.keys()))
s = rep.get("summary", {})
print("summary", json.dumps({k: v for k, v in s.items() if k != "per_check"}, ensure_ascii=False)[:600])
print("per_check", json.dumps(s.get("per_check", rep.get("per_check")), ensure_ascii=False)[:700])
mem = {k: v for k, v in rep.items() if k not in ("rows_file", "summary")}
if isinstance(mem, dict):
    for k, v in mem.items():
        sv = json.dumps(v, ensure_ascii=False)
        print("MEMBER", k, len(sv), sv[:160])
u = mem.get("universals") if isinstance(mem, dict) else None
if u:
    out = u.get("output") if isinstance(u, dict) else None
    blob = json.dumps(u, ensure_ascii=False)
    words = collections.Counter(re.findall(r'"(?:word|universal|term|token)": "([^"]+)"', blob))
    print("universal words", words.most_common(20))
    rowsc = collections.Counter(re.findall(r'"(W5-\d{3})"', blob))
    print("universal rows", rowsc.most_common(13))
    print("universals sample", blob[:900])
raw = open(os.path.join(WORK, "out_cite.json"), "rb").read()
enc = "utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
c = json.loads(raw.decode(enc))
print("CITE keys", list(c.keys()))
print("CITE", json.dumps({k: (v if not isinstance(v, (list, dict)) else (len(v) if not k.endswith("warns") else v)) for k, v in c.items()}, ensure_ascii=False)[:900])
# extra byte checks for SBL quotes with sigla and other items
spec = importlib.util.spec_from_file_location("rev_lib", os.path.join(SP, r"Rev\tools\rev_lib.py"))
rl = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rl; spec.loader.exec_module(rl)
Wt = rl.load_witnesses()
for face, c_, v_, q in (("sbl", 10, 1, "Καὶ εἶδον ⸀ἄλλον ἄγγελον ἰσχυρὸν"), ("sbl", 10, 2, "⸀βιβλαρίδιον ἠνεῳγμένον"), ("sbl", 10, 8, "πάλιν ⸀λαλοῦσαν"), ("sbl", 11, 12, "καὶ ⸀ἤκουσαν"), ("sbl", 11, 12, "⸀Ἀνάβατε ὧδε"), ("sbl", 11, 14, "⸂ἰδοὺ ἡ οὐαὶ ἡ τρίτη⸃ ἔρχεται ταχύ"), ("sbl", 9, 20, "⸀οὐδὲ μετενόησαν"), ("rp", 9, 20, "οὐ μετενόησαν"), ("rp", 11, 7, "ποιήσει"), ("rp", 11, 11, "εἰσῆλθεν"), ("rp", 10, 6, "εἰς τοὺς αἰῶνας τῶν αἰώνων"), ("sbl", 10, 6, "εἰς τοὺς αἰῶνας τῶν αἰώνων")):
    t = Wt[face][(c_, v_)]
    print("BYTE %s %d:%d %r -> %s count=%d" % (face, c_, v_, q, q in t, t.count(q)))
print("κατεκάη in rp 8:7:", Wt["rp"][(8, 7)].count("κατεκάη"))
for v_ in (7, 8, 9, 10, 11):
    print("RP 11:%d" % v_, Wt["rp"][(11, v_)][:150])
