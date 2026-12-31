"""M8-Acts-048 (2026-12-29): the story quoted the readers' rendering "through all"; the check asks for the text's own words, and the English text of 9:32 has "throughout all those parts".
usage (from SP): fix_quote_048.py DISPUTES_IN OUT.json     exact, one place in each of two fields; every other entry must stay as it is"""
import hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); b = Path(sys.argv[1]).read_bytes(); sha = lambda x: hashlib.sha256(x).hexdigest()[:12]; assert sha(b) == "a460a5db50cc", sha(b)  # noqa: E731
assert "[v] 32 As Peter went throughout all those parts, he came down also to the saints who lived at Lydda." in Path("Acts/Acts_web_clean.txt").read_text(encoding="utf-8")
D = json.loads(b); [e] = [x for x in D["entries"] if x["decision_id"] == "M8-Acts-048"]; OLD, NEW = "the phrase “through all” in 9:32", "the phrase “throughout all those parts” in 9:32"
for k in ("still_open", "story"):
    assert e[k].count(OLD) == 1 and NEW not in e[k], k; o = e[k]; e[k] = o.replace(OLD, NEW); i = o.index(OLD); print(k, "\n  old:", o[max(0, i - 50):i + 60], "\n  new:", e[k][max(0, i - 50):i + 74])
out = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); Path(sys.argv[2]).write_bytes(out); was = {x["decision_id"]: x for x in json.loads(b)["entries"]}
print("changed:", [x["decision_id"] for x in D["entries"] if x != was[x["decision_id"]]], "entries", len(D["entries"]), sha(b), "->", sha(out))
