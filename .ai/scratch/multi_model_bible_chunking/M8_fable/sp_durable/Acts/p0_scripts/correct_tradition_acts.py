"""Take out of Acts' strategy and plan the advice to name the tradition behind a reading (the M8 orchestrator's R40 and R41,
and its go-ahead of 2026-12-21: "If your brief or plan tells writers to name the tradition behind a reading, remove that").
Counted replacements on pinned bytes; every list of disputed verses stays; nothing is re-serialised. Writes drafts only.
usage: correct_tradition_acts.py SP OUT_DIR"""
import hashlib, json, re, sys
from pathlib import Path
SP, OUT = Path(sys.argv[1]), Path(sys.argv[2])
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
MD = ("book_strategy_Acts.md", "7f3e4ea1516306e12ff614c3bb661f0ed9ec25dfdc48744fe673745b031c8007")
PL = ("strategy_plan_Acts.json", "fadb7d3f04d8fe0b4294bc5da0c32d7609d3a09143599e369b7a65212b122ddd")
RULE = ("Don't state what a church, tradition or school teaches unless you quote a source saved in the project and name it. "
        "Where a reading is disputed, say what in the words is read two ways, or leave it out. A boundary rests on the text "
        "itself: its words, its structure and other Scripture.")
VERSES = ("2:38-39 and the household baptisms (16:15, 16:33); 2:1-4, 8:14-17, 10:44-46 and 19:1-7; 1:15-26 and 14:23; 6:1-6; "
          "15:1-29; 20:7; 20:17 and 20:28; 13:48; 2:42-47 and 4:32-35; 5:1-11; 3:21; and 17:22-31")
SAY = "what in the words is read two ways may be said, and no church's or school's teaching (§4)"
DISP = [("The 2:38-41 readings are reported neutrally (§4).", "At 2:38-41 " + SAY + "."),
        (", and the verse's reception is reported neutrally.", "; " + SAY + "."),
        ("The natural-theology reception is reported neutrally.", "At 17:22-31 " + SAY + "."),
        ("The Spirit-reception and polity readings are reported neutrally.", "At 19:1-7, 20:17 and 20:28 " + SAY + ".")]


def sub(s, a, b):
    if s.count(a) != 1: raise SystemExit("REFUSED: %r matches %d" % (a[:70], s.count(a)))
    return s.replace(a, b)


def load(n, pin):
    b = (SP / "Acts" / n).read_bytes()
    if sha(b) != pin or b"\r" in b: raise SystemExit("REFUSED: %s is not at its pin" % n)
    return b.decode("utf-8")


m = load(*MD)
i, j = m.index("**Reception neutrality.**"), m.index("## §5 Parent architecture")
old = m[i:j]
if old.count("\n- ") != 12 or "natural theology (no tradition named)." not in old: raise SystemExit("REFUSED: §4 block changed")
m = m[:i] + ("**Church teaching stays out of the rows.** No source on what any church, tradition or school teaches is saved for "
             "Acts. The M8 orchestrator's rule (R40 and R41, 2026-12-15; it replaces this section's earlier paragraph, "
             "which had rows name traditions): \"" + RULE + "\" Passages where a reading is disputed, so the rule needs care: "
             + VERSES + ". None moves a seam.\n\n") + m[j:]
m = sub(m, "- patristic and later reception.\n", "- patristic and later reception, which rows leave out (below).\n")
m = sub(m, "6. **Reception.** A contested reading is reported neutrally and attributed to a tradition only where the hardness entry "
           "names one (REPORTED), and is otherwise marked as unattributed; a row never adjudicates one, and none moves a seam.",
        "6. **Disputed readings.** A row says what in the words is read two ways, or leaves the dispute out; it never says what a "
        "church, tradition or school teaches (§4), never adjudicates a reading, and lets none move a seam.")
m = sub(m, "- **C15, reception neutrality.**\n  - Pattern: no row field states a contested reading of §4 as the text's meaning without attribution.\n",
        "- **C15, disputed readings.**\n  - Pattern: no row field says what a church, tradition or school teaches, and none states a "
        "disputed reading of §4 as the text's settled meaning: it says what in the words is read two ways, or leaves it out.\n")
m = sub(m, "the first reception cluster", "the first cluster of disputed readings")
m = sub(m, "Working answer: Not in this pass (OW-35); rows mark unattributed readings as such.",
        "Working answer: Not in this pass (OW-35). Settled for the rows by R40 and R41: they state no church's or school's teaching.")
p = load(*PL)
p = sub(p, "Not in this pass (OW-35); rows mark unattributed readings as such.",
        "Not in this pass (OW-35). Settled for the rows by R40 and R41: they state no church's or school's teaching.")
for a, b in DISP:
    m, p = sub(m, a, b), sub(p, a, b)
P0, P1 = json.loads(load(*PL)), json.loads(p)
diff = []
def cmp(a, b, w=""):
    if type(a) is not type(b): diff.append(w + "!type")
    elif isinstance(a, dict):
        if list(a) != list(b): diff.append(w + "!keys")
        for k in a: cmp(a[k], b[k], w + "/" + str(k))
    elif isinstance(a, list):
        if len(a) != len(b): diff.append(w + "!len")
        for n, (x, y) in enumerate(zip(a, b)): cmp(x, y, w + "/%d" % n)
    elif a != b: diff.append(w)
cmp(P0, P1)
if len(diff) != 5 or any("!" in d for d in diff): raise SystemExit("REFUSED: plan changed at %s" % diff)
OUT.mkdir(parents=True, exist_ok=True)
for n, s in ((MD[0], m), (PL[0], p)):
    (OUT / n).write_bytes(s.encode("utf-8")); print(n, sha(s.encode("utf-8")))
print("plan fields changed", diff)
print("left:", [l.strip()[:110] for l in m.split("\n") if re.search(r"(?i)traditions? divide|attributed to a tradition|names? (?:a|one|no) tradition|unattributed|Pentecostal|Oneness|Jehovah|Orthodox|reported neutrally", l)])
