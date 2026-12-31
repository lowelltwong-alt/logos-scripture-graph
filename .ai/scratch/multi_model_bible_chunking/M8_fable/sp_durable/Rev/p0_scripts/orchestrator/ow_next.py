import hashlib, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pre_guard import require_clear
sp = Path(sys.argv[1]); t = (sp.parent / "ERROR_PATTERN_LEDGER.v1.md").read_text(encoding="utf-8")
n = max(int(x) for x in re.findall(r"\bOW-(\d+)\b", t)) + 1; rel = "Rev/freeze/pending_ledger/OW-%d_entry.md" % n
txt = """## OWNER DIRECTIVE OW-%d (2026-12-14) - "YES TO ALL": THE CLOUD LEAN LANE KEEPS OBADIAH TO MALACHI, THE 90%% STOP DROPPED, AND THE FIVE NEWER BOOKS MOVE TO THE LEAN PROCESS WITH TWO BLIND REVIEWERS

**The owner's words (Lowell, verbatim, answering in the coordinating session's chat on 2026-12-14): "yes to all".** Tier:
REPORTED here (relayed by the coordinating session, local_f077ec81-ff5c-48f2-8473-8241f49e34e1, with an order to record
it; the Revelation session did not see the chat itself). The three recommendations it answered, as that session stated
them:

1. **Obadiah to Malachi stay with the cloud lean lane.**
2. **The 90%% launch stop for the five newer books (Hebrews, Matthew, Acts, Mark, Luke) is dropped.** Revelation and
   Romans go first, and no large lane starts above 98%% of the all-models weekly limit.
3. **Hebrews, Matthew, Acts, Mark and Luke move to LEAN_BOOK_PROCESS.v1.md, with one change: two blind full-read
   reviewers, one Fable and one Sonnet,** because the owner banned single reviews (OW-19). They keep their Phase 0 work.
   Hebrews and Mark go first; Matthew, Luke and Acts wait.

**Scope.** Revelation and Romans keep the full Fable process (OW-42, OW-44, OW-47 and their amendments) and have first
call on the weekly budget.

**Relation to earlier rules.** Item 2 replaces, for the five books only, the coordinating session's earlier 90%% stop.
Item 3 changes how the five books are written and reviewed; it loosens no gate named in the ledger, and OW-19's floor of
two blind reviews is the reason for its one change. Where LEAN_BOOK_PROCESS.v1.md and an earlier rule conflict for those
books, the conflict goes to the coordinating session before the step is taken.

**Usage at the window (MEASURED, get_usage on 2026-12-14 at about 14:16Z).** All models weekly 4%%, Fable weekly 7%%;
both reset 2026-12-21T14:00Z.
""" % n
require_clear(rel)
with open(sp / rel, "x", encoding="utf-8", newline="\n") as h: h.write(txt)
print(rel, hashlib.sha256((sp / rel).read_bytes()).hexdigest()[:12])
