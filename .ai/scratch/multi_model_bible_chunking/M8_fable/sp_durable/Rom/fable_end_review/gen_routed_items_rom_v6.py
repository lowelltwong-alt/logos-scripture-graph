#!/usr/bin/env python3
"""routed_items.v6.jsonl: version 5 unchanged, plus four items of 2026-12-22: Lowell's answers to ROM-FE-LATE-17 and -18, what the reader of the
bare text drew differently from us, and the grade and type of 9:19-29 that no judge named. Words are taken by script from the files named; nothing is
retyped. usage (from SP): gen_routed_items_rom_v6.py --write | --check | --dry
WRITE SITE: Rom/fable_end_review/routed_items.v6.jsonl"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
D = Path(__file__).resolve().parent; SP = D.parents[1]; OLD, OUT = D / "routed_items.v5.jsonl", D / "routed_items.v6.jsonl"; sha = lambda b: hashlib.sha256(b).hexdigest()
OWN, READ = "Rom/decision_trail/owner_decisions.v1.json", "Rom/review/bare_text_reader/compared_with_84_passages.v1.json"
rd = lambda r: (SP / r).read_bytes(); ref = lambda r: {"path": r, "sha256": sha(rd(r))}
def build():
    raw = OLD.read_bytes(); assert sha(raw).startswith("c6bbd5f6b35c") and raw.endswith(b"\n"); old = [json.loads(x) for x in raw.decode("utf-8").splitlines()]; out = []
    rows = {r["decision_id"]: r for r in map(json.loads, rd("Rom/rows_v1_final.jsonl").decode("utf-8").splitlines())}
    dec = {d["place"]: d for d in json.loads(rd(OWN))["decisions"]}
    for n, q, place, gone, now in ((42, "ROM-FE-LATE-17", "Romans 9:24/9:25", "W5-010", "W5-009"), (43, "ROM-FE-LATE-18", "Romans 11:21/11:22", "W6-010", "W6-009")):
        d = dec[place]; assert gone not in rows and rows[now]["span"] == d["passage_now"] and any(x["id"] == q for x in old)
        out.append({"id": "ROM-FE-LATE-%d" % n, "book": "Rom", "group": "Lowell's answers of 2026-12-22", "answers": q, "from": "Lowell, the owner", "ruling": {"by": d["by"], "date": d["date"], "decision": d["decision"], "reason": d["reason"]}, "source": ref(OWN),
                    "what": "%s asked this question and stays below as it was put. Lowell has answered it." % q, "retired_name": gone, "name_now": now, "older_items_that_use_the_retired_name": [x["id"] for x in old if gone in json.dumps(x)], "status": "answered_by_lowell", "tier": "EXTRACTED (the decision and the reason); MEASURED (the list)"})
    c = json.loads(rd(READ)); assert c["our_passages"] == 84; pick = lambda m: [{k: b[k] for k in ("break", "mark", "how_sure", "its_reason", "its_words", "its_rival")} for b in c["breaks"] if b["mark"] == m]
    nd, un = pick("not drawn"), pick("unsure"); assert len(nd) == c["all_our_breaks"]["not drawn"] and len(un) == c["all_our_breaks"]["unsure"] and len(c["extra_breaks"]) == c["extra"]
    out.append({"id": "ROM-FE-LATE-44", "book": "Rom", "group": "the reader of the bare text", "from": "a reader (%s) who divided the Greek text of Romans without seeing our passages" % c["reader_model"], "ruling": None, "source": ref(READ),
                "what": "Where this reader divided the book differently from us. It drew %d of our %d breaks, was unsure of %d and did not draw %d; it drew %d that we do not have. No break changes on its word: each is a question for the end review." % (c["all_our_breaks"]["agreed"], c["all_our_breaks"]["of"], len(un), len(nd), c["extra"]),
                "ours_it_did_not_draw": nd, "ours_it_was_unsure_of": un, "its_own_that_we_do_not_have": c["extra_breaks"], "also": "The file names %d more places where it was unsure and we have no break." % c["unsure_places_where_we_have_no_break"], "status": "open", "tier": "EXTRACTED (the reader's marks and reasons)"})
    r = rows["W5-009"]
    out.append({"id": "ROM-FE-LATE-45", "book": "Rom", "group": "what the joins left unreviewed", "from": "the orchestrating session, 2026-12-22", "ruling": None, "source": ref("Rom/review/owner_joins/owner_joins.v1.json"), "passage": "W5-009", "what": "The grade (%s) and the type (%s) of 9:19-29 were chosen by the orchestrating session when the two passages became one. No judge named them. Are they right?" % (r["confidence"], r["unit_type"]), "status": "open", "tier": "EXTRACTED (the grade and the type)"})
    ids = [x["id"] for x in old + out]; assert len(ids) == len(set(ids))
    return raw + ("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n").encode("utf-8"), len(ids), len(out)
b, n, new = build()
if sys.argv[1:] == ["--check"]: print("MATCH" if OUT.read_bytes() == b else "DIFFERS"); sys.exit(OUT.read_bytes() != b)
elif sys.argv[1:] == ["--dry"]: print({"items": n, "new": new, "sha256": sha(b)[:12]})
elif sys.argv[1:] == ["--write"]:
    with open(OUT, "xb") as f: f.write(b)
    print(n, new, sha(b)[:12])
else: raise SystemExit("usage: --write | --check | --dry")
