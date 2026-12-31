import json, sys, collections
d = json.load(open(sys.argv[1], encoding="utf-8"))
cs = d["citation_sweep"]
print("CS problems", len(cs["problems"]), "pp", cs["prose_pair_problem_count"], "fw", cs["web_footnote_quote_warn_count"], "zw", cs["zone_ref_warn_count"], "nfd", cs["nfd_degraded_count"], "sig", cs["sbl_sigla_stripped_count"])
for p in cs["problems"][:12]: print(" P", json.dumps(p, ensure_ascii=False)[:300])
for p in cs["prose_pair_problems"][:12]: print(" PP", json.dumps(p, ensure_ascii=False)[:300])
for p in (cs["web_footnote_quote_warns"][:3] + cs["zone_ref_warns"][:3]): print(" W", json.dumps(p, ensure_ascii=False)[:250])
print("web_quotes", d["web_quotes"]["flag_count"], [json.dumps(x, ensure_ascii=False)[:250] for x in d["web_quotes"]["flags"][:4]])
print("univ", d["universals"]["flag_count"]); c = collections.Counter()
for f in d["universals"]["flags"]:
    c[str(f.get("word") or f.get("trigger") or f.get("term") or list(f.items())[:2])[:60]] += 1
print(c.most_common(25))
print("register", d["register"]["flag_count"], d["register"]["by_class"])
print("ngram worst", d["ngram7"]["worst_reuse"])
print("refs_mirror orphan", d["refs_mirror"]["orphan_ref_warn_count"], "mark warn", d["mark_symmetry"]["warn_count"], d["mark_symmetry"]["flag_count"])
