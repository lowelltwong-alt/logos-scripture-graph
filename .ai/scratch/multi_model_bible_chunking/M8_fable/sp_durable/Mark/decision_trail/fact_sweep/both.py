import collections, json, sys, unicodedata
L = {"W2-001 entering": ["εἰσέρχομαι"], "W2-002 following": ["ἀκολουθέω"], "W2-003 fasting": ["νηστεύω"], "W2-005 counsel": ["συμβούλιον"], "W2-005 Herodians": ["Ἡρῳδιανοί", "Ἡρωδιανοί"], "W2-006 multitude": ["πλῆθος"], "W3-002 mystery": ["μυστήριον"], "W3-006 likening": ["ὁμοιόω"], "W3-006 parable": ["παραβολή"], "W3-007 explaining": ["ἐπιλύω"], "W3-011 gathering": ["συνάγω"], "W3-012 pressing": ["συνθλίβω"], "W8-006 authority": ["ἐξουσία"], "W9-002 going astray": ["πλανάω"], "W10-014 cock": ["ἀλέκτωρ"], "W2-008/010 crowd": ["ὄχλος"], "W8-003/005 fig tree": ["συκῆ"]}
n = lambda s: "".join(c for c in unicodedata.normalize("NFD", str(s)) if not unicodedata.combining(c)).lower()  # noqa: E731
C = collections.defaultdict(list)
for x in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(x); C[(r["witness"], n((r.get("lemma") or {}).get("value")))].append(r["ref"][5:].replace(".", ":"))
for k, v in L.items():
    a, b = (sum((C[(w, n(q))] for q in dict.fromkeys(map(n, v))), []) for w in ("rp", "sbl")); s = lambda z: "%d [%s]" % (len(z), " ".join(z) if len(z) < 14 else " ".join(z[:6]) + " ...")  # noqa: E731
    print(k, "| SAME in both", s(a)) if a == b else print(k, "| RP", s(a), "| SBL", s(b))
