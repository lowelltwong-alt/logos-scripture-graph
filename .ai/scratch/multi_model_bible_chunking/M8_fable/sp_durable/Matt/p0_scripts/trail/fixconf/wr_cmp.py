"""Compare two worker_runs files: runs only in each (by the first id-like key), and how many common runs differ. usage: wr_cmp.py A B"""
import json, sys
a, b = ([json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] for p in sys.argv[1:3]); key = next(k for k in ("execution", "execution_id", "attempt", "agent_id") if k in a[0])
A, Bm = {json.dumps(x[key]): x for x in a}, {json.dumps(x[key]): x for x in b}; print("key", key, "| only in A", [k for k in A if k not in Bm][:5], "| only in B", [k for k in Bm if k not in A][:5], "| common differing", sum(A[k] != Bm[k] for k in A if k in Bm))
