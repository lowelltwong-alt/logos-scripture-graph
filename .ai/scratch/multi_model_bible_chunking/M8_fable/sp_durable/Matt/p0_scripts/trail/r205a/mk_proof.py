"""R205 A proof summary: reads the final judge and attribution files and writes one JSON summary for the coordinating session: inputs with digests, the rules, counts (all and
frozen), the adversarial false-pass rates (as measured and printed by the judge runs, given here as arguments, never typed from memory: they are read from the run outputs),
the attribution classes, the values A could not prove, and the B list. usage (from SP): mk_proof.py JUDGE.json ATTRIB.json RUN_V9.out RUN_V13.out OUT.json (create-only)"""
import collections, hashlib, json, re, sys
from pathlib import Path
J, A = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:3]); r9, r13 = (Path(p).read_text(encoding="utf-8") for p in sys.argv[3:5])
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert J["record_now"] == A["record_now"] == sha("Matt/disputes.json")
def adv(txt, tag):
    m = re.search(tag + r"[^\n]*?windows (\d+) (\{[^}]*\})", txt); n = int(m.group(1)); d = eval(m.group(2), {"__builtins__": {}}); bad = n - d.get("other", d.get(False, 0))
    return {"windows": n, "passed": bad, "rate": round(bad / n, 4), "as_printed": m.group(0)}
U = [v["path"] for v in J["values"] if v["verdict"] == "UNPROVEN"]
B7 = ["M8-Matt-034", "M8-Matt-070", "M8-Matt-164", "M8-Matt-099", "M8-Matt-108", "M8-Matt-113", "M8-Matt-073"]
cls = collections.Counter(); clf = collections.Counter()
for c in A["copies"]: cls[c["class"]] += 1; clf[c["class"]] += bool(c["frozen"])
rep = {"schema": "m8_r205a_proof_summary.v1", "made_by": "mk_proof.py", "record": {"path": "Matt/disputes.json", "sha256": J["record_now"]}, "read_copy": J.get("read_copy"),
       "judge": {"path": sys.argv[1], "sha256": sha(sys.argv[1])}, "attribution": {"path": sys.argv[2], "sha256": sha(sys.argv[2])}, "literals": J.get("literals"), "pool_files": len(J["pool_files"]),
       "values_changed_since_read": len(J["values"]), "frozen_values": sum(v["frozen"] for v in J["values"]), "counts": J["counts"], "frozen_counts": J["frozen_counts"],
       "adversarial": {"gap_parse_judge_v9": adv(r9, "adversarial"), "edge_field_rule_finish_v13": adv(r13, r"adversarial \(rule 2\)")},
       "attribution_classes": dict(cls), "attribution_classes_frozen": dict(clf), "attribution_other": [{k: c[k] for k in ("path", "frozen", "chars", "text_start", "places")} for c in A["copies"] if c["class"] in ("OTHER", "NOCTX", "PATH_MISSING")],
       "confirm_pointers": {"checked": len(A["confirm_pointers"]), "verse_outside_named_files": [q for q in A["confirm_pointers"] if not q["verse_in_file"]]},
       "unproven_values": U, "B_decisions": B7, "unproven_outside_B": [p for p in U if p.split("/")[0] not in B7]}
Path(sys.argv[5]).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print({k: rep[k] for k in ("values_changed_since_read", "frozen_values", "counts", "frozen_counts", "attribution_classes", "unproven_values", "unproven_outside_B")}); print(rep["adversarial"])
