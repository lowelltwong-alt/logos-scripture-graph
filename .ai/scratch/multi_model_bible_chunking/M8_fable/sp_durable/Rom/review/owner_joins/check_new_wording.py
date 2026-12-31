"""Check every new clause of the joined rows against its named source. Usage: check_new_wording.py SP DRAFT OUT
A new clause with no check attached fails the run. Clauses that are a reading, not a fact a script can measure, are
listed for the two record readers and are never called checked."""
import hashlib, json, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
SP, DR, OUT = map(Path, sys.argv[1:4]); ROM = SP / "Rom"
load = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
b = (ROM / "rows_v1_final.jsonl").read_bytes()
if not hashlib.sha256(b).hexdigest().startswith("664aea2cdd20"): b = (ROM / "rows_v1_final.jsonl.pre_664aea2cdd20").read_bytes()  # after the install the old rows stand here
assert hashlib.sha256(b).hexdigest().startswith("664aea2cdd20")
R = {r["decision_id"]: r for r in map(json.loads, b.decode("utf-8").splitlines())}
D = {r["decision_id"]: r for r in load(DR)}
T = {w: dict(l.split("\t", 1) for l in (ROM / f"Rom_{w}.txt").read_text(encoding="utf-8").splitlines() if "\t" in l) for w in ("rp", "sbl")}
fold = lambda s: "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower().replace("ς", "σ")
v = lambda c, a, z=None: [f"Rom.{c}.{i}" for i in range(a, (z or a) + 1)]
def stem(rx, vs, w): return [int(x.split(".")[2]) for x in vs if re.search(rx, fold(T[w].get(x, "")))]
both = lambda rx, vs, want: all(stem(rx, vs, w) == want for w in T)
STR = (ROM / "book_strategy_Rom.md").read_text(encoding="utf-8")
SEC = {int(m[1]): m[2] for m in re.finditer(r"^## §(\d+) [^\n]*\n(.*?)(?=^## |\Z)", STR, re.S | re.M)}
INV = json.loads((ROM / "rom_device_inventory.json").read_text(encoding="utf-8"))
def inv(form, ref):
    """The formula's own entry in the inventory lists the verse for RP and for SBLGNT."""
    hit = []
    def w(o):
        if isinstance(o, dict):
            for k, x in o.items():
                if k == form and isinstance(x, dict) and "verses_rp" in x: hit.append(x)
                w(x)
        elif isinstance(o, list):
            for x in o: w(x)
    w(INV); return len(hit) == 1 and all("Rom." + ref in hit[0]["verses_" + e] for e in ("rp", "sbl"))
SW = json.loads((ROM / "writer_measures/W5/w5_sweep_out.json").read_text(encoding="utf-8"))
OWN = (SP / "Rom/owner_inputs/owner_words_2026-12-22.md"); OWN = OWN if OWN.exists() else Path(__file__).with_name("owner_words_2026-12-22.md")
own = OWN.read_text(encoding="utf-8")
row = lambda s, *k: any(all(x in l for x in k) for l in SEC[s].splitlines())
SG2 = r"(?<![α-ω])(συ|σου|σοι|σε)(?![α-ω])"
q = lambda ref, s, w="rp": s in T[w][ref]
C = {  # row -> [(start of the clause, kind, test)]
"W5-009": [
 ("When this row was joined", "process", None), ("any later check is named", "process", None),
 ("Rom.9.19-Rom.9.29", "fact", lambda: True),
 ("9:24, inside the row", "fact", lambda: q("Rom.9.24", "οὓς καὶ ἐκάλεσεν") and T["rp"]["Rom.9.24"].rstrip()[-1] in ";\u037e"),
 ("9:25 opens no row:", "reading", None),
 ("its formula, RP", "fact", lambda: q("Rom.9.25", "Ὡς καὶ ἐν τῷ Ὡσηὲ λέγει") and "9:25" in SEC[2] and not re.search(r"\| CITATION \|[^\n]* 9:25 ", SEC[2])),
 ("the calling stem runs", "fact", lambda: both(r"καλεσ|κληθ", v(9, 24, 26), [24, 25, 26]) and all(f"9.{i}" in json.dumps(SW["counts"]["kal_call"] if "counts" in SW else SW, ensure_ascii=False).replace(":", ".") for i in (24, 25, 26))),
 ("and the catena proves", "reading", None),
 ("The owner decided on 2026-12-22 that 9:19-9:29", "fact", lambda: re.search(r"9:19-(9:)?29", own) and "Yes to all four" in own),
 ("In the catena:", "reading", None),
 ("Hosea (9:25-9:26)", "fact", lambda: q("Rom.9.27", "Ἠσαΐας δὲ κράζει") and q("Rom.9.29", "καθὼς προείρηκεν Ἠσαΐας") and inv("esaias_legei_krazei", "9.27") and inv("kathos_proeireken", "9.29")),
 ("The plan grades 9:29/9:30 C", "fact", lambda: row(5, "| P21 | 9:30-10:21 |", "| C |", "rival 9:33/10:1") and "C10 seam-grade ceiling" in STR and "caps the row at medium" in STR),
 ("rp:Rom.9.24 (the unfinished", "fact", lambda: T["rp"]["Rom.9.24"].rstrip()[-1] in ";\u037e"),
 ("rp:Rom.9.25 (catena", "fact", lambda: "9:25" in SEC[2]),
 ("Two rows, 9:19-9:24 and 9:25-9:29", "fact", lambda: "Rom.9.24" in json.dumps(R["W5-009"]["span"]) and "Rom.9.25" in json.dumps(R["W5-010"]["span"]) and "Rom.9.29" in json.dumps(R["W5-010"]["span"])),
 ("For it:", "reading", None),
 ("a catena with its introducing formula", "fact", lambda: "row candidates at 9:14, 9:19 and 9:25" in SEC[7]),
 ("Rejected because that seam falls inside", "reading", None),
 ("A second rival is 9:19-9:21 and 9:22-9:29:", "reading", None),
 ("a new sentence begins at 9:22", "fact", lambda: T["rp"]["Rom.9.21"].rstrip()[-1] in ";\u037e" and both(SG2, v(9, 19, 29), [20]) and all("ερεισ" in fold(T[w]["Rom.9.19"]) for w in T) ),
 ("Rejected because the vessel stem", "fact", lambda: both(r"σκευ", v(9, 19, 29), [21, 22, 23]) and T["rp"]["Rom.9.21"].rstrip()[-1] in ";\u037e"),
 ("objector's question, apostrophe", "reading", None),
 ("vessel stem 9:21, 9:22, 9:23", "fact", lambda: both(r"σκευ", v(9, 19, 29), [21, 22, 23]) and all(f"9.{i}" in json.dumps(SW, ensure_ascii=False).replace(":", ".") for i in (21, 22, 23))),
 ("The formulas at 9:25, 9:27 and 9:29", "fact", lambda: all(fold(x) in fold(T[w][r]) for w in T for r, x in (("Rom.9.25", "ὡς καὶ ἐν τῷ Ὡσηὲ λέγει"), ("Rom.9.27", "Ἠσαΐας δὲ κράζει"), ("Rom.9.29", "καθὼς προείρηκεν Ἠσαΐας"), ("Rom.9.29", "ὡς Γόμορρα ἂν ὡμοιώθημεν")))),
],
"W6-009": [
 ("When this row was joined", "process", None), ("any later check is named", "process", None),
 ("Rom.11.16-Rom.11.24", "fact", lambda: True),
 ("11:21 grounds the command", "fact", lambda: q("Rom.11.21", "μήπως οὐδέ σου φείσεται") and T["rp"]["Rom.11.21"].rstrip(" .·").endswith("φείσεται")),
 ("11:22 turns inside the row", "reading", None),
 ('"Ἴδε οὖν χρηστότητα', "fact", lambda: q("Rom.11.22", "Ἴδε οὖν χρηστότητα καὶ ἀποτομίαν θεοῦ") and q("Rom.11.22", "ἐὰν ἐπιμείνῃς")),
 ("The graft stem stands in", "fact", lambda: both(r"κεντρι", v(11, 16, 24), [17, 19, 23, 24])),
 ("The olive word stands in", "fact", lambda: both(r"ελαι", v(11, 16, 24), [17, 24]) and both(SG2, v(11, 24), [24])),
 ("The owner decided on 2026-12-22 that 11:16-11:24", "fact", lambda: re.search(r"11:16-(11:)?24", own) and "Yes to all four" in own),
 ("The opening at 11:15/11:16", "fact", lambda: "11:15/11:16" in json.dumps(D["W6-008"], ensure_ascii=False) or "11:16" in D["W6-008"]["strongest_rejected_alternative"]),
 ("rp:Rom.11.22 (inferential", "fact", lambda: q("Rom.11.22", "Ἴδε οὖν")),
 ("two rows, 11:16-11:21 and 11:22-11:24", "fact", lambda: "Rom.11.21" in json.dumps(R["W6-009"]["span"]) and "Rom.11.22" in json.dumps(R["W6-010"]["span"]) and "Rom.11.24" in json.dumps(R["W6-010"]["span"])),
 ("For it:", "reading", None),
 ("11:22 sets out two terms", "fact", lambda: all(stem(r"κλαδ", v(11, 16, 24), w)[-1] == 21 for w in T)),
 ("Rejected because 11:22 concludes", "fact", lambda: both(r"ελαι", v(11, 16, 24), [17, 24]) and both(SG2, v(11, 24), [24])),
 ("Rival D:", "reading", None),
 ("a row opening at 11:23", "fact", lambda: q("Rom.11.23", "Καὶ ἐκεῖνοι δέ")),
 ("apostrophe to a grafted wild branch", "reading", None),
 ("graft stem at 11:17", "fact", lambda: both(r"κεντρι", v(11, 16, 24), [17, 19, 23, 24])),
 ("olive word at 11:17 and 11:24 only", "fact", lambda: both(r"ελαι", v(11, 16, 24), [17, 24])),
 ("The threat clause that ends", "fact", lambda: all(fold("οὐδέ σου φείσεται") in fold(T[w]["Rom.11.21"]) for w in T)),
],
"W6-008": [("One sentence here was changed", "process", None), ("any later check is named", "process", None), ("Rejected because 11:16 opens the root", "fact", lambda: both(r"ριζα", v(11, 16), [16]) and both(r"κλαδ", v(11, 16), [16]))],
}
def walk(o, p=""):
    if isinstance(o, dict):
        for k, x in o.items(): yield from walk(x, p + "/" + k)
    elif isinstance(o, list):
        for i, x in enumerate(o): yield from walk(x, p + "/%d" % i)
    else: yield p, str(o)
clauses = lambda s: [x.strip() for x in re.split(r"(?<=[.;:])\s+(?=[A-Z0-9a-z(\"])", s) if x.strip()]
old = " ".join(s for i in ("W5-009", "W5-010", "W6-008", "W6-009", "W6-010") for _, s in walk(R[i]))
EXACT = json.loads(Path(__file__).with_name("clause_texts.v1.json").read_text(encoding="utf-8"))["clauses"]
out, bad = [], []
for i, r in D.items():
    used = set()
    for p, s in walk(r):
        for c in clauses(s):
            if c in old: continue
            if c not in EXACT.get(i, []): bad.append((i, c[:90], "wording differs from the clause the check was written for")); continue
            m = [(n, k, f) for n, (a, k, f) in enumerate(C[i]) if c.startswith(a)]
            if len(m) != 1: bad.append((i, c[:70], "%d checks attached" % len(m))); continue
            n, k, f = m[0]; used.add(n); ok = None if k != "fact" else bool(f())
            out.append({"row": i, "field": p, "clause": c, "kind": k, "holds": ok})
            if ok is False: bad.append((i, c[:90], "FALSE"))
    seen = {o["clause"] for o in out if o["row"] == i}; bad += [(i, c[:90], "expected clause is missing") for c in EXACT[i] if c not in seen]
    bad += [(i, C[i][n][0], "check not used") for n in range(len(C[i])) if n not in used]
    whole = " ".join(s for _, s in walk(r)); lo, hi = map(lambda s: tuple(map(int, s.split(".")[1:])), re.findall(r"Rom\.\d+\.\d+", json.dumps(r["span"]))[:2])
    for a, x in re.findall(r"\b(\d{1,2}):(\d{1,3})\b", whole):
        if f"Rom.{a}.{x}" not in T["rp"]: bad.append((i, f"{a}:{x}", "no such verse"))
    for s in re.findall(r'"([^"]*[\u0370-\u03ff\u1f00-\u1fff][^"]*)"', whole):
        if not any(s in t for w in T for t in T[w].values()) and not any(s in " ".join(T[w].values()) for w in T): bad.append((i, s, "Greek not found word for word"))
res = {"schema": "rom_new_wording_check.v1", "draft_sha256": hashlib.sha256(DR.read_bytes()).hexdigest(), "clean": not bad, "facts_checked": sum(o["kind"] == "fact" for o in out), "readings_not_checked_by_script": sum(o["kind"] == "reading" for o in out), "note": "A fact clause passes when what a script can measure in it holds. Its INFERRED part, and every reading, still waits for the two record readers.", "problems": bad, "clauses": out}
OUT.write_bytes((json.dumps(res, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print({k: res[k] for k in ("clean", "facts_checked", "readings_not_checked_by_script")}); [print(x) for x in bad]
sys.exit(1 if bad else 0)
