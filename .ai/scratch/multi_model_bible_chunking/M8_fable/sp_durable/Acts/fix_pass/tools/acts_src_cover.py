"""Acts port of Mark's source-coverage measure. Against the SOURCE given, not the reader's own files: the share of each given file that came back in the
run's own tool results, and every tool call that cut, filtered or piped. Pieces of 80 characters of each non-empty line, spaces squeezed; Read's
line-number prefixes stripped. Under 99% on any given file is refused (the coordinating session's rule, 2026-12-22).
Ported from (read-only, not edited): C:/Users/lowel/AppData/Roaming/Claude/side-session-notes/local_765d715b-ad9b-43da-82bc-c8f956830398/
mark_source_coverage_2026-12-22/src_cover.py sha256 fb275b5011f236cddd2e901577c6a316ed30f3ac805f5d45608bb555efb313f9 (Romans' port beside it read for
comparison: .../local_f077ec81-ff5c-48f2-8473-8241f49e34e1/rom_source_coverage_2026-12-22/rom_src_cover.py sha256 7fb06d7c581a...).
Change from Mark's: the run's record and the given files are arguments, not Mark's receipts and packets; one run per call; rc 1 when any file is under 99%.
v2 (2026-12-22): a run record can hold the same tool_use block twice (16 ids in each of FX1 and FX2); each call id is now counted once. Shares were never affected.
usage, from sp_durable: acts_src_cover.py AGENT_RECORD.jsonl OUT.json GIVEN_FILE..."""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sq = lambda s: re.sub(r"\s+", " ", s).strip()  # noqa: E731
rec_path, out_path, files = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
if not files: sys.exit("REFUSED: name at least one given file")
CUT = [(r"\|", "pipe"), (r"\bhead\b", "head"), (r"\btail\b", "tail"), (r"\bgrep\b|\brg\b", "grep"), (r"\bjq\b", "jq"), (r"\bcut\b", "cut"), (r"\bsed -n\b", "sed -n"), (r"\bawk\b", "awk"), (r"\bpython", "python")]
recs = [json.loads(l) for l in rec_path.read_text(encoding="utf-8").splitlines() if l.strip()]; back, calls, seen = [], [], set()
for m in recs:
    c = (m.get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_use" and b.get("id") not in seen:
            seen.add(b.get("id"))
            p = b["input"]; s = p.get("command") or p.get("file_path") or p.get("pattern") or ""; how = [n for r, n in CUT if b["name"] in ("Bash", "PowerShell") and re.search(r, s)]
            if b["name"] == "Read" and ("offset" in p or "limit" in p): how.append("Read offset/limit %s/%s" % (p.get("offset"), p.get("limit")))
            calls.append({"tool": b["name"], "cuts": how, "what": s[:150]})
        if b.get("type") == "tool_result":
            q = b.get("content"); q = q if isinstance(q, str) else "\n".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); back.append(sq(re.sub(r"(?m)^ *\d+[\t\u2192]", "", q)))
B = "\n".join(back); share = {}
for f in files:
    t = Path(f).read_text(encoding="utf-8"); P = [x[i:i + 80] for l in t.splitlines() if sq(l) for x in [sq(l)] for i in range(0, len(x), 80)]
    share[f] = round(100 * sum(p in B for p in P) / len(P), 2) if P else 100.0
cutcalls = [c for c in calls if c["cuts"]]
out = {"agent_record": str(rec_path), "given": files, "share_of_each_given_file_shown": share, "least": min(share.values()), "accepted_at_99": min(share.values()) >= 99,
       "tool_calls": len(calls), "calls_with_a_cut_filter_or_pipe": len(cutcalls), "kinds": dict(collections.Counter(k.split(" ")[0] for c in cutcalls for k in c["cuts"])), "those_calls": cutcalls}
with open(out_path, "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
for f, v in share.items(): print("%6.2f %s" % (v, f.split("/")[-1]))
print("least %.2f accepted %s calls %d cut/filter/pipe %d %s" % (out["least"], out["accepted_at_99"], len(calls), len(cutcalls), out["kinds"]))
sys.exit(0 if out["accepted_at_99"] else 1)
