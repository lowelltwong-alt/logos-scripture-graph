"""The shares of Matthew's record check: the hard decisions in book order in four shares, a tenth of the other units drawn by a fixed rule (lowest sha256 of the decision id), the words in two halves, the search for missing hard decisions in the last share.
usage: mk_rc_shares.py DISPUTES.json FINAL_ROWS WORDS.json OUT.json (create-only)"""
import hashlib, json, math, sys
D = json.load(open(sys.argv[1], encoding="utf-8")); R = [json.loads(l) for l in open(sys.argv[2], encoding="utf-8")]; W = json.load(open(sys.argv[3], encoding="utf-8"))["pairs"]
hard = [e["decision_id"] for e in D["entries"]]; order = {r["decision_id"]: i for i, r in enumerate(R)}; hard.sort(key=order.get); rest = [r["decision_id"] for r in R if r["decision_id"] not in set(hard)]
k = math.ceil(len(rest) / 10); sample = sorted(sorted(rest, key=lambda d: hashlib.sha256(d.encode()).hexdigest())[:k], key=order.get)
n = 4; size = math.ceil(len(hard) / n); parts = [hard[i * size:(i + 1) * size] for i in range(n)]; half = math.ceil(len(W) / 2)
S = {"schema": "m8_matt_record_check_shares.v1", "disputes_sha256": hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest(), "rows_sha256": hashlib.sha256(open(sys.argv[2], "rb").read()).hexdigest(), "words_sha256": hashlib.sha256(open(sys.argv[3], "rb").read()).hexdigest(),
     "rule": "hard decisions in book order, four shares; the other units: a tenth, rounded up, those with the lowest sha256 of the decision id; words 1-%d to K1, %d-%d to K2; the search for missing hard decisions in K4" % (half, half + 1, len(W)),
     "shares": {"K%d" % (i + 1): {"hard": p, "sample": sample if i == n - 1 else [], "words": list(range(1, half + 1)) if i == 0 else list(range(half + 1, len(W) + 1)) if i == 1 else [], "missing_search": i == n - 1} for i, p in enumerate(parts)}}
open(sys.argv[4], "x", encoding="utf-8", newline="\n").write(json.dumps(S, ensure_ascii=False, indent=1) + "\n"); print({k: (len(v["hard"]), v["hard"][0][-3:], v["hard"][-1][-3:], len(v["sample"]), len(v["words"])) for k, v in S["shares"].items()}, "sample", sample, "rest", len(rest))
