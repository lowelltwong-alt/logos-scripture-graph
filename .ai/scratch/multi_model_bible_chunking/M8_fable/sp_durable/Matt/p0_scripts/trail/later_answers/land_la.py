"""Landing papers of one run that reads the later answers (R279 point 1): the reader's hand-back message from its own transcript, the files it opened, and the outcome text for the receipts row.
usage: land_la.py SITTING EXECUTION DELIVERABLE MEASURE TRANSCRIPT TOKENS CALLS MODEL OUTDIR   (create-only; writes final_message_LA_sN.json, opened_LA_sN.json, outcome_LA_sN.txt)"""
import hashlib, json, re, sys
from collections import Counter
from pathlib import Path
n, ex, dlv, mea, tr, tok, calls, model, out = sys.argv[1:]; out = Path(out); J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); D, M = J(dlv), J(mea)
use = [c for l in open(tr, encoding="utf-8") if l.strip() for o in [json.loads(l)] if o.get("type") == "assistant" for c in o["message"]["content"] if c.get("type") == "tool_use"]
back = [json.loads(c["input"]["message"]) for c in use if c["name"] == "SubagentHandback"]; assert len(back) == 1
F = back[0]; sha = hashlib.sha256(Path(dlv).read_bytes()).hexdigest(); assert F["deliverable_sha256"] == sha, "the digest it reported is not the deliverable's"
ids = [x["id"] for x in D["items"]]; assert ids == ["L%03d" % k for k in range(1, 15)], ids
c = Counter(x["answered"] for x in D["items"]); bad = [x["id"] for x in D["items"] if x["facts"] != "true"]
assert {k: F["counts"][k] for k in ("yes", "only_in_part", "no", "facts_false")} == {"yes": c["yes"], "only_in_part": c["only_in_part"], "no": c["no"], "facts_false": len(bad)}, "its final message counts otherwise"
text = [json.dumps(u["input"], ensure_ascii=False) for u in use if u["name"] != "SubagentHandback"]
names = sorted({m for t in text for m in re.findall(r"[\w.\-]+\.(?:md|jsonl?|txt|py|v1\.md)\b", t.split("<<")[0])})
listing = [t[:120] for t in text if re.search(r"(?<![\w-])(ls|find|dir|glob|rglob|Get-ChildItem)(?![\w-])", t.split("<<")[0])]
part = [x["id"] for x in D["items"] if x["answered"] != "yes"]
o = ("COMPLETED - the reader of the later answers, sitting %s (R279 point 1; 14 items of decision_trail/readers/LA/packet%s, %d parts): facts true in %d of 14%s; answered yes %d, only in part %d, no %d%s. Measured on landing against the parts: share %.1f%%, %s "
     "(p0_scripts/trail/fixconf/measure_fixconf.py). Listings or globs in its commands: %d. Files named in its commands: %s. Model measured in its run file: %s. Tokens %s in %s calls (p0_scripts/trail/usage.py).") % (n, "" if n == "1" else "_s" + n, M["parts"], 14 - len(bad), " (false: %s)" % " ".join(bad) if bad else "", c["yes"], c["only_in_part"], c["no"], " (%s)" % " ".join(part) if part else "",
     100 * M["share"], "accepted" if M["accepted"] else "REFUSED", len(listing), ", ".join(names), model, format(int(tok), ","), calls)
w = lambda name, t: open(out / name, "x", encoding="utf-8", newline="\n").write(t)
w("final_message_LA_s%s.json" % n, json.dumps(F, ensure_ascii=False, indent=1) + "\n"); w("opened_LA_s%s.json" % n, json.dumps({"files_named_in_its_commands": names, "listings_or_globs": listing, "commands": len(text)}, ensure_ascii=False, indent=1) + "\n"); w("outcome_LA_s%s.txt" % n, o + "\n"); print(o)
