import sys, os, re, json, hashlib

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
BRIEF = SP + r"\Rev\review\BRIEF_D5.md"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_close\rev_close_D5"


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def pins():
    out = []
    with open(BRIEF, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\| `SP\\(.+?)` \| `([0-9a-f]{64})` \|", line)
            if m:
                rel = m.group(1)
                p = os.path.normpath(os.path.join(SP, rel))
                out.append((rel, p, m.group(2)))
    return out


def resolve(rel):
    for r, p, h in pins():
        if r == rel or r.endswith(rel):
            return p
    raise SystemExit("not pinned: " + rel)


def jl(p):
    with open(p, encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]


def short(v, n=300):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...[%d]" % len(s)


def main():
    cmd = sys.argv[1]
    if cmd == "hash":
        res = []
        bad = 0
        for rel, p, h in pins():
            got = sha(p)
            ok = got == h
            bad += (not ok)
            res.append({"rel": rel, "path": p, "sha256": got, "match": ok, "bytes": os.path.getsize(p)})
            if not ok:
                print("MISMATCH", rel, got)
        with open(OUT + r"\work\pin_check.json", "w", encoding="utf-8", newline="\n") as f:
            json.dump(res, f, indent=1)
        print("pins", len(res), "mismatch", bad)
    elif cmd == "props":
        rows = jl(resolve(sys.argv[2]))
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 300
        print("count", len(rows))
        for r in rows:
            print("=====")
            for k, v in r.items():
                print(" ", k, ":", short(v, n))
    elif cmd == "keys":
        with open(resolve(sys.argv[2]), encoding="utf-8") as f:
            d = json.load(f)
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 200
        if isinstance(d, dict):
            for k, v in d.items():
                print(k, ":", type(v).__name__, len(v) if hasattr(v, "__len__") else "", short(v, n))
        else:
            print("list", len(d), short(d[0], n))
    elif cmd == "get":
        # get <rel-or-abs> <dotted.path with ints> [n]
        p = sys.argv[2]
        p = p if os.path.isabs(p) else resolve(p)
        if p.endswith(".jsonl"):
            d = jl(p)
        else:
            with open(p, encoding="utf-8") as f:
                d = json.load(f)
        for part in [x for x in sys.argv[3].split(".") if x]:
            d = d[int(part)] if isinstance(d, list) else d[part]
        n = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
        print(sha(p))
        if isinstance(d, dict):
            for k, v in d.items():
                print(k, ":", short(v, n))
        elif isinstance(d, list):
            print("list", len(d))
            for i, v in enumerate(d):
                print(i, short(v, n))
        else:
            print(short(d, n))
    elif cmd == "grep":
        # grep <rel-or-abs> <regex> [ctx chars]
        p = sys.argv[2]
        p = p if os.path.isabs(p) else resolve(p)
        ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 200
        mx = int(sys.argv[5]) if len(sys.argv) > 5 else 12
        with open(p, encoding="utf-8") as f:
            t = f.read()
        print(sha(p), "bytes", len(t.encode("utf-8")))
        ms = list(re.finditer(sys.argv[3], t))
        print("matches", len(ms))
        for m in ms[:mx]:
            a = max(0, m.start() - ctx)
            b = min(len(t), m.end() + ctx)
            print("@%d line %d: %s" % (m.start(), t.count("\n", 0, m.start()) + 1, t[a:b].replace("\n", " \\n ")))
            print("--")


main()
