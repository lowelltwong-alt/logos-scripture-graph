"""Assemble OUT/toolkit_review_k2.json from named fragment files (exact names given as arguments; no listing).
Usage: build.py NEXT_CURSOR STATUS TOOL_CALLS frag.json [frag.json ...]
Checks every exact_correction: find occurs exactly once in TOOLKIT.md (read-only) and differs from replace."""
import hashlib, json, os, sys
from k2paths import P, OUT, out_utf8
out_utf8()
nxt, status, calls, frags = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4:]
tk = open(P["TK"][0], encoding="utf-8").read()
doc = {
 "schema": "acts_toolkit_review_k2.v1",
 "attempt_id": "acts_toolkit_review_k2_a1", "execution_id": "acts_toolkit_review_k2_a1#e1",
 "model_id": "claude-opus-5-5", "grader_fallback": "OW-25 (grader_models.v1.json: declared_fallback_model claude-opus-5-5, fallback_in_force true)",
 "authority": "OW-48 (ledger lines 4165-4224 read; grant for Acts, Mark and Luke on OW-36's terms)",
 "status": status, "accepted": False,
 "inputs_sha256_verified": "all 37 pinned inputs matched the brief's table (OUT/digests.py: checked 37 mismatches 0); brief 5ead2af2...0bcf and contract 4577a873...9d66 matched",
 "verdict": None,
}
merged_lists = ("defects", "what_i_could_not_verify", "provenance", "rules_naming_tools")
for k in merged_lists:
    doc[k] = []
for f in frags:
    d = json.load(open(os.path.join(OUT, f), encoding="utf-8"))
    for k, v in d.items():
        if k in merged_lists:
            doc[k].extend(v)
        else:
            doc[k] = v
bad = []
for dfc in doc["defects"]:
    ec = dfc.get("exact_correction")
    if ec:
        n = tk.count(ec["find"])
        ec["find_count_in_toolkit"] = n
        if n != 1 or ec["find"] == ec["replace"]:
            bad.append(dfc["id"])
by_sec = {}
for dfc in doc["defects"]:
    by_sec[dfc["section"]] = by_sec.get(dfc["section"], 0) + 1
doc["defect_count_by_section"] = {str(k): v for k, v in sorted(by_sec.items())}
if status == "final":
    doc["verdict"] = "not_fit" if doc["defects"] else "fit_to_accept"
else:
    doc["verdict"] = "pending: partial output, not a passing final file"
doc["e19_selfreport"] = ("I ran no listing, no glob, no recursive search and no existence check, on SP, on OUT or anywhere "
                         "else; every file was opened by the exact path the brief names. No pinned file was run; my scripts "
                         "live in OUT and read pinned files read-only.")
doc["tool_calls_used"] = calls
doc["limit"] = "about 60 tool calls (brief)"
doc["next_cursor"] = nxt
out = os.path.join(OUT, "toolkit_review_k2.json")
b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
with open(out, "wb") as fh:
    fh.write(b)
print("written", out, "bytes", len(b), "sha256", hashlib.sha256(b).hexdigest())
print("defects_by_section", doc["defect_count_by_section"], "bad_corrections", bad, "verdict", doc["verdict"])
