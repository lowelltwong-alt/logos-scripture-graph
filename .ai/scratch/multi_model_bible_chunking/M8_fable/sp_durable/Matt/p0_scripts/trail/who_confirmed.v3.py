#!/usr/bin/env python3
"""For every row field changed after the readers of the record read it (since_read_rows): show that the confirm runs named for it neither wrote
the old or the new words nor read the old ones (asked for by the coordinating session, R259 point 2).
Version 3 reads the rows of batch 10 too; as version 2 did, it also looks at the runs named under the_confirm_that_counts (now sittings 5, 6 and 7).
Run from sp_durable:  who_confirmed.v3.py READER_TEST.json WORKER_LIST.jsonl TRANSCRIPT_DIR OUT.json     (OUT must not exist)
Measured from the runs' own records. For an older text the runs of five words that the text in force lacks, and for the text in force those that the one before it lacks, are looked up in everything the run was given.
More than 95% found counts as shown; more than a tenth of an older text's counts as older words shown (a single common phrase, 1 of 14 at 065, is not). Every share stands in the output,
and for the confirm runs when each text was first shown and when the run wrote its answers."""
import glob, hashlib, json, os, re, sys
TEST, RUNS, TDIR, OUT = sys.argv[1:5]
NUM = re.compile(r"(?m)^ *\d+[\t→]")
J = lambda p: json.loads(open(p, encoding="utf-8").read()); L = lambda p: [json.loads(x) for x in open(p, encoding="utf-8") if x.strip()]
if os.path.exists(OUT): sys.exit("STOPPED: %s exists" % OUT)
fold = lambda s: re.sub(r"\s+", " ", s.replace('\\"', '"').replace("\\n", " ").replace("\\t", " ")).strip()
words = lambda s: re.findall(r"\w+", s.lower())
grams = lambda s: {" ".join(w[i:i + 5]) for w in [words(s)] for i in range(len(w) - 4)}
dig = lambda v: hashlib.sha256((v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":"))).encode()).hexdigest()
S = J(TEST)["since_read_rows"]; W = {w["run"]: w for w in L(RUNS)}
V = [("first draft", "Matt/review/r1/reviewed_rows.jsonl")] + [("fix batch %d" % n, "Matt/review/r1/rows_fixed.b%d.jsonl" % n) for n in range(1, 11)]
ROWS = {n: {r["decision_id"]: r for r in L(p)} for n, p in V}
CONF = [S["confirm_execution_id"], S["second_confirm_execution_id"]]; CONF += sorted({r for v in S["the_confirm_that_counts"].values() if isinstance(v, list) for r in v} - set(CONF))
def shown(agent):
    f = glob.glob(os.path.join(TDIR, "agent-%s*.jsonl" % agent)); assert len(f) == 1, (agent, f); got = []
    def walk(x, into):
        if isinstance(x, str): into.append(NUM.sub("", x))
        elif isinstance(x, dict): [walk(v, into) for v in x.values()]
        elif isinstance(x, list): [walk(v, into) for v in x]
    at = []; wrote_at = None
    for m in L(f[0]):
        if m.get("type") == "user": n = len(got); walk(m.get("message", {}).get("content"), got); at.append((m["timestamp"], grams(" ".join(got[n:]))))
        elif m.get("type") == "assistant": 
            for b in m.get("message", {}).get("content") or []:
                if not wrote_at and isinstance(b, dict) and b.get("type") == "tool_use" and "verdict" in json.dumps(b["input"]): wrote_at = m["timestamp"]
    return grams(" ".join(got)), wrote_at, at
def when(own, at):
    seen = set()
    for t, g in at:
        seen |= own & g
        if len(seen) / len(own) > 0.1: return t
    return "in no single message, only across two"
READ = {r["run"]: r for r in J(TEST)["readers"] + J(TEST)["earlier_readers"]}; NEED = {c["decision_id"] for c in S["changes"]}
SEEN = {c: shown(W[c]["agent_id"]) for c in CONF + [k for k, r in READ.items() if NEED & set(r["passages_graded"])]}
ids = {}
for w in W.values(): ids.setdefault(w["agent_id"], []).append(w["run"])
out, bad, weigh = [], [], []
for c in S["changes"]:
    d, f = c["decision_id"], c["field"]; hist = []
    for n, _ in V:
        r = ROWS[n].get(d)
        if r is None: continue
        if not hist or hist[-1][1] != r[f]: hist.append((n, r[f]))
    old, new = ROWS["fix batch 6"][d][f], ROWS["fix batch 10"][d][f]
    if old == new: bad.append("%s %s did not change" % (d, f))
    if (dig(old), dig(new)) != (c["before_sha256"], c["after_sha256"]): bad.append("%s %s: the test file names other texts" % (d, f))
    r = ROWS["fix batch 10"][d]; e = {"decision_id": d, "field": f, "row_written_by": r["writer_attempt_id"], "texts": []}
    G = [grams(v if isinstance(v, str) else " ".join(v)) for _, v in hist]
    for i, (n, v) in enumerate(hist):
        own = G[i] - (G[-2] if i == len(G) - 1 else G[-1]); assert own, (d, f, n)
        t = fold(v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))
        by = r["writer_attempt_id"] if n == "first draft" else {"fix batch 1": "matt_fix_a1#e1", "fix batch 2": "matt_fix_a2#e1"}.get(n, "the orchestrating session, by script")
        e["texts"].append({"first_stands_in": n, "put_there_by": by, "sha256": hashlib.sha256(t.encode()).hexdigest(), "in_force": v == new, "five_word_runs_looked_up": len(own), "share_of_them_shown_to": {k: round(len(own & SEEN[k][0]) / len(own), 3) for k in CONF + [k for k in READ if k in SEEN and d in READ[k]["passages_graded"]]}})
        e["texts"][-1]["first_shown_to_a_confirm_run_at"] = {k: when(own, SEEN[k][2]) for k in CONF if len(own & SEEN[k][0]) / len(own) > 0.1}
    out.append(e)
    reads = [k for k in CONF if e["texts"][-1]["share_of_them_shown_to"][k] > 0.95]; e["confirm_runs_shown_the_words_in_force"] = reads
    e["confirm_runs_shown_older_words"] = sorted({k for t in e["texts"][:-1] for k in CONF if t["share_of_them_shown_to"][k] > 0.1})
    if not reads: bad.append("%s %s: no confirm run was shown the words in force" % (d, f))
    e["a_confirm_run_saw_the_words_in_force_and_no_older_ones"] = bool(set(reads) - set(e["confirm_runs_shown_older_words"]))
    if not e["a_confirm_run_saw_the_words_in_force_and_no_older_ones"]: weigh.append("%s %s: the run that confirmed the words in force was also shown the older ones before it wrote its answers" % (d, f))
    if {t["put_there_by"] for t in e["texts"]} & set(CONF): bad.append("%s %s: a confirm run wrote one of the texts" % (d, f))
for k in CONF:
    a = W[k]["agent_id"]
    if len(ids[a]) != 1: bad.append("%s shares its agent with %s" % (k, ids[a]))
    if not W[k]["role"].startswith("confirm reader"): bad.append(k + " is not a confirm run")
    if k in READ: bad.append(k + " is one of the readers of the record")
res = {"schema": "m8_who_confirmed.v3", "book": "Matt", "made_by": "Matt/p0_scripts/trail/who_confirmed.v3.py", "confirm_runs": {k: {"role": W[k]["role"], "model": W[k]["model_measured"], "launched_at": W[k]["launched_at"], "answers_written_at": SEEN[k][1], "agent_used_by_no_other_run": len(ids[W[k]["agent_id"]]) == 1} for k in CONF}, "runs_compared": len(W), "since_read_rows_sha256": dig(S), "changes": out, "to_weigh": weigh, "failures": bad}
open(OUT, "w", encoding="utf-8", newline="\n").write(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
for e in out: print(e["decision_id"], e["field"], [(t["first_stands_in"], t["put_there_by"][:16], [k[-2:] for k, v in t["share_of_them_shown_to"].items() if v > .1]) for t in e["texts"]])
[print(" weigh", x) for x in weigh]; print("failures", len(bad)); [print(" -", b[:260]) for b in bad]; sys.exit(bool(bad))
