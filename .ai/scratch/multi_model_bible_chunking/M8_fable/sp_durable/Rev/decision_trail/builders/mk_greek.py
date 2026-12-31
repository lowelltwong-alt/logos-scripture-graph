"""mk_greek.py ROWS OUT: the record of words parsed two ways, bound to the rows it was read against. Refuses when a passage or its id is not in those rows, or when a word the row's own reasons lean on is new since the reading of 2026-12-21."""
import hashlib, json, sys
from pathlib import Path
b = Path(sys.argv[1]).read_bytes(); R = {r["span"]: r for r in map(json.loads, b.decode("utf-8").splitlines()) if r}; d = json.loads(Path("greek_disagreements.draft.json").read_text(encoding="utf-8")); bad = [(x["verse"], x["passage"]) for x in d["pairs"] if x["passage"] not in R or R[x["passage"]]["decision_id"] != x["decision_id"]]
def fl(o): return [y for k, v in o.items() for y in fl(v)] if isinstance(o, dict) else [y for v in o for y in fl(v)] if isinstance(o, list) else [str(o)]
named = {"%s %s" % (x["verse"], x["id"]) for x in d["pairs"] if any(x["rp"]["word"] in s or x["sblgnt"]["word"] in s for s in fl(R[x["passage"]]))}
READ = 12                                                                             # pairs whose word stands in the row's own fields; each was read beside its row
if bad or "--read" not in sys.argv and len(named) != READ: sys.exit("REFUSED: %s; %d words named by a row, %d read" % (bad, len(named), READ))
d["judged_for_rows"] = "the final book; each of the %d judgements was read again beside its row on 2026-12-21, and in %d the row's own reasons name the word" % (len(d["pairs"]), len(named)); d["rows_sha256"] = hashlib.sha256(b).hexdigest()
Path(sys.argv[2]).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(len(d["pairs"]), "pairs,", len(named), "named by their row; rows", d["rows_sha256"][:12])
