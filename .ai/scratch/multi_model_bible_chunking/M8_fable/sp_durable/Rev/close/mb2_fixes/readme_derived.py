"""Record-derived README counts on an atlas dimensions file + feed rows. usage: DIMS FEED"""
import json, sys, collections
R = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]; F = [json.loads(l) for l in open(sys.argv[2], encoding="utf-8")]
oq = [r for r in R if r.get("record") == "open_question"]; rt = [r for r in oq if r.get("kind") == "routed_end_review_item"]
m = lambda r: r.get("measured") or {}
out = {"q_named_only_through_finding": sum(1 for r in oq if m(r).get("units_named_only_through_a_finding_id")),
       "routed_naming_no_unit": sum(1 for r in rt if not m(r).get("units_named") and not m(r).get("units_named_only_through_a_finding_id")),
       "routed_naming_no_unit_by_count": sum(1 for r in rt if not m(r).get("units_named_count")),
       "routed_one_unit": sum(1 for r in rt if (r.get("blast_radius") or {}).get("class") == "one_unit"),
       "one_unit_total": sum(1 for r in oq if (r.get("blast_radius") or {}).get("class") == "one_unit"),
       "linkage_basis": dict(collections.Counter("%s/%s" % ((r.get("statement") or {}).get("verdict"), (r.get("statement") or {}).get("basis")) for r in R if r.get("record") == "linkage" and r.get("treated_differently"))),
       "feed_suggested_reviewer": dict(collections.Counter(f.get("suggested_reviewer") for f in F)),
       "feed_concern_type": dict(collections.Counter(str(f.get("concern_type")) for f in F))}
print(json.dumps(out, ensure_ascii=False))
