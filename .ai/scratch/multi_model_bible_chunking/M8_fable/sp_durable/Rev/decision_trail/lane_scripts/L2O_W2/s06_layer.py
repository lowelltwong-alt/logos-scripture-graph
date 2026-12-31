import json, re, collections
p = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts\W2_word_study.v1.jsonl"
words, lem = {}, {}
for i, l in enumerate(open(p, encoding="utf-8")):
    d = json.loads(l)
    if i == 0: continue
    if "id" in d: words[d["id"]] = d
    else: lem[d["key"]] = d
def dec(w):
    x = w.get("parse_decoded") or {}
    return x.get("value"), x.get("tier"), x.get("src"), x.get("key")
# disagreements
def norm(v):
    return {k.lower(): str(x).lower() for k, x in (v or {}).items()} if isinstance(v, dict) else {}
dis = []
for wid, w in words.items():
    if w["witness"] != "rp": continue
    t = (w.get("twin") or {}).get("value")
    if not t or t not in words: continue
    a, b = norm(dec(w)[0]), norm(dec(words[t])[0])
    for f in ("case", "gender", "number", "person", "mood", "degree", "part_of_speech", "tense", "voice"):
        if f in a and f in b and a[f] != b[f]:
            dis.append((f, wid, w["token"], words[t]["token"], a[f], b[f], w["parse_code"]["value"], words[t]["parse_code"]["value"]))
c = collections.Counter(d[0] for d in dis); print("label differences", c)
for d in dis:
    if d[0] in ("case", "gender", "number", "person"): print(d)
m = collections.Counter((d[0], d[4], d[5]) for d in dis if d[0] in ("mood","tense","voice")); print(m.most_common(30))
# alternative parses in rp
alt = [(k, w["token"], w["parse_code"].get("value"), {x: w[x] for x in w if "alt" in x.lower()}) for k, w in words.items() if any("alt" in x.lower() for x in w)]
print("alt parse rows", len(alt)); [print(str(a)[:300]) for a in alt[:12]]
contested = [k for k, w in words.items() if w.get("contested_keys")]
print("contested", contested)
v = [k for k, w in words.items() if w["witness"] == "sbl" and "v" in str((dec(w)[0] or {}).get("case", "")).lower()[:1]]
print("SBL case V", v)
want = {"2.1": ["γράψον","λέγει"], "2.5": ["μετανόησον","ταχύ","ἔρχομαί"], "2.7": ["ἀκουσάτω","νικῶντι"], "2.4": ["Ἀλλὰ","ἀλλὰ"], "2.10": ["Μηδὲν","φοβοῦ","μέλλεις","παθεῖν"], "2.16": ["Μετανόησον","μετανόησον","ταχύ"],
 "2.20": ["Ἀλλ","σοῦ","ἀφεῖς"], "2.23": ["ὑμῖν","ἑκάστῳ","ὑμῶν","δώσω"], "2.24": ["Ὑμῖν","ὑμῖν","δὲ","λέγω","τοῖς","λοιποῖς","ὑμᾶς","ἔχουσιν"], "2.25": ["ἔχετε","κρατήσατε","ἄχρι","οὗ","ἂν","ἥξω"], "2.26": ["ἄχρι","τέλους","νικῶν"],
 "2.27": ["σκεύη","συντριβήσεται","συντρίβεται","κεραμικά","κεραμικὰ","εἴληφα","ποιμανεῖ","αὐτοὺς"], "2.28": ["εἴληφα"], "3.3": ["μετανόησον","τήρει","Μνημόνευε"], "3.4": ["ἔχεις","ὀλίγα"], "3.11": ["Ἔρχομαι","ἔρχομαι","ταχύ"], "3.14": ["Ἀμήν"], "3.18": ["συμβουλεύω","σοι"], "3.19": ["ζήλωσον","μετανόησον","ὅσους","ζήλευε"], "3.20": ["Ἰδού","ἰδοὺ","τις","ἀκούσῃ","αὐτόν","αὐτὸν","ἐάν"]}
import unicodedata
def b(s): return "".join(ch for ch in unicodedata.normalize("NFD", s) if not unicodedata.combining(ch)).lower().strip("’ʼ⸀⸂⸃.,·;")
print("\nTOKENS")
keys = set()
for wid, w in words.items():
    r = w["ref"][4:]
    if r in want and b(w["token"]) in {b(x) for x in want[r]}:
        v, t, s, k = dec(w)
        print(wid, w["token"], w["parse_code"]["value"], "|", " ".join(str(x) for x in (v or {}).values()) if isinstance(v, dict) else v, t, s, "|", w["lexeme_keys"], (w.get("strongs") or {}).get("tier"))
        keys |= set(w["lexeme_keys"])
print("keys", sorted(keys))
L0 = lem["G0891"]; print("lemma fields", list(L0))
print({k: (list(v) if isinstance(v, dict) else type(v).__name__) for k, v in L0.items()})
