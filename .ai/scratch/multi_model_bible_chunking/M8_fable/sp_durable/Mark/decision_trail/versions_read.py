"""Which version of the decision record each reader read, proved by digests, and that the entries nobody read again are the same in both versions.
usage, from sp_durable: versions_read.py OUT.json   (a report that has not landed yet is reported as such)"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); D = "Mark/decision_trail/"; bad = []  # noqa: E731
V1, V2 = D + "disputes.read_by_K1_K2.json", D + "disputes.read_by_K3_K4.json"; R = {}
for k, v, pk in (("K1", V1, "record_packet"), ("K2", V1, "record_packet"), ("K3", V2, "record_packet_K3"), ("K4", V2, "record_packet_K3")):
    todo = "Mark/review/r1/%s/todo_%s.json" % (pk, k); brief = "Mark/review/BRIEF_RECORD_%s.md" % k; rep = "Mark/review/r1/record_%s_out/record_check_%s.json" % (k, k); d = J(todo); txt = Path(brief).read_text(encoding="utf-8")
    x = {"version": v, "sha256": sha(v), "packet_was_made_from": d["disputes_sha256"], "brief": brief, "brief_pins_the_packet_list": sha(todo) in txt, "brief_pins_every_packet_file": all(h in txt and sha("Mark/review/r1/%s/%s" % (pk, f)) == h for f, h in d["files"].items()), "report": rep if Path(rep).is_file() else "not landed yet"}
    if Path(rep).is_file(): x["report_names"] = J(rep)["disputes_sha256"]
    ok = x["sha256"] == x["packet_was_made_from"] == x.get("report_names", x["sha256"]) and x["brief_pins_the_packet_list"] and x["brief_pins_every_packet_file"]; x["agrees"] = ok; R[k] = x
    if not ok: bad.append(k)


def raw(p):
    """each entry's own characters in the file, not a parsed copy"""
    s = Path(p).read_text(encoding="utf-8"); i = s.index("[", s.index('"entries"')) + 1; out = {}; dec = json.JSONDecoder()
    while True:
        while s[i] in " \n\r\t,": i += 1
        if s[i] == "]": return out
        e, j = dec.raw_decode(s, i); out[e["decision_id"]] = s[i:j].encode("utf-8"); i = j


A, B = raw(V1), raw(V2); again = [k for n in ("K3", "K4") for k in J("Mark/review/r1/record_packet_K3/todo_%s.json" % n)["ids"]]; same = [k for k in A if k not in again]; assert list(A) == list(B) and len(set(again)) == len(again)
dif = [k for k in same if A[k] != B[k]]; un = [k for k in again if A[k] == B[k]]
if dif or un: bad.append("entries")
o = {"schema": "m8_mark_versions_read.v1", "readers": R, "entries": len(A), "read_again_by_K3_or_K4": len(again), "not_read_again": len(same), "not_read_again_and_byte_for_byte_the_same": len(same) - len(dif), "differ_but_were_not_read_again": dif, "read_again_but_not_changed": un, "ids_not_read_again": same}
Path(sys.argv[1]).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps({k: {q: (v[q][:12] if q != "agrees" else v[q]) for q in ("sha256", "packet_was_made_from", "report_names", "agrees") if q in v} for k, v in R.items()})); print({k: v for k, v in o.items() if k not in ("readers", "schema", "ids_not_read_again")}); sys.exit(1 if bad else 0)
