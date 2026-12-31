"""List every file of Matthew that goes to main when it closes, with its sha256: CARRY_LIST.v1.json. It copies nothing and publishes nothing. Made from Luke/p0_scripts/mk_carry_list_luke.py (sha256 ef2be42ea53d...).
In: the rows as written, reviewed, fixed and final; both readers' records, the rulings, the fix pass, the confirm and record checks; the disputes record; the decision trail; the notes; the strategy; what the
owner decided; the receipts; Matthew's three texts, its verse list and its setup and checking scripts, so that the checks run from main; each worker's instructions and launch message; and every script or evidence file that a row, an entry, the notes or the worker list names.
Out, whatever cites it: transcripts (the list of their places and digests goes in), shell output, orchestrator_scratch, greek_substrate, lexical_substrate and what was built from them, reading packets (they hold nearly the whole of both
Greek texts and are made again by the listed scripts from the listed files), .pre_ copies, drafts, caches. What is cited and left out is listed with the reason.
A working copy with Windows line endings is listed as it is published, with plain line endings, and with both digests; the working copy is not changed.
Checked in every file: e-mail addresses, tokens and keys (REFUSED), and the local account name (listed; most of those files are bound by hash and cannot be edited).
usage: mk_carry_list_matt.py M8_FOLDER OUT.json [NOTES_DRAFT]   (a draft of the notes is read for a trial only; without it NOTES.md is read)"""
import collections, hashlib, json, re, sys
from pathlib import Path
M8, OUT, BOOK = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), "Matt"; SP = M8 / "sp_durable"; B = SP / BOOK; NOTES = Path(sys.argv[3]) if len(sys.argv) > 3 else B / "NOTES.md"; sha = lambda b: hashlib.sha256(b).hexdigest(); rel = lambda p: p.resolve().relative_to(M8).as_posix()  # noqa: E731
NEVER = [(r"/phase0_records/orchestrator/(?!top/launch_message_|.*/launch_message_|.*BRIEF_)|orchestrator_scratch|/scratch_records_", "the orchestrator's scratch is never committed"), (r"greek_substrate|lexical_substrate", "source texts and lexicons are never committed"),
         (r"/lexical/|/lexical_port(_v2)?/", "built from the lexicon files; never committed"),
         (r"/review/r1/(?:packets|record_packet(?:_v\d)?|joins/packets|trial_v3/packet\w*)/(?!.*todo.*\.json$)|/review/r1/confirm\w*/(?:P\d\d_(?:rows|text)|[SL]\d\d)\.md$|/review/r1/ruling\w*/RULING_(?:rows|text)\.md$", "a reading packet: together they hold nearly the whole of both Greek texts; made again by the listed scripts"),
         (r"/decision_trail/(?:trial|index_trial1)/|/review/(?:superseded|not_sent)/|/not_sent/|\.unsent_", "a trial copy, or instructions that were never sent"), (r"/CARRY_LIST\.v1\.json$", "this list itself: the copy for main is added beside it by fill_copy.py"), (r"\.pre_[0-9a-f]+$", "an earlier copy kept when a file was replaced"),
         (r"shell_output|transcript|\.output$|/__pycache__/|\.pyc$|/tool-results/", "transcripts, shell output or cache"), (r"/mirror/|/m8/", "a mirror"),
         (r"/freeze/", "the state files of the running work, not of the result"),
         (r"/review/judge/J1_text\.md$|/review/r1/confirm/packet_\d/(?!.*\.json$)|/decision_trail/readers/fixconf/packets[^/]*/sitting_\d+_part_\d+\.md$|/decision_trail/readers/LA/packet/|/decision_trail/story_packets/", "a reading packet: it holds long stretches of the texts; made again by the listed scripts"),
         (r"/writer_measures/W\d\d/(?:.*/)?(?:s01_out|digest|dump|text|text_dump|v18|range_text|range_dump|range_27_11_28_20)\.txt$|/writer_measures/W10/(?:.*/)?range_data\.json$", "a writer's working copy of the texts; the texts themselves are listed"),
         (r"/readers/RF/F\d/work/w_G\d+\.txt$|/writer_measures/W04/work/lemmas\.txt$|/writer_measures/W07/work/e[12]\.txt$|/writer_measures/W08/work/d[12]\.txt$|/writer_measures/W12/work/lex/|/phase0_landed/LX\d/", "holds lexicon entries, or was built from the lexicon files; never committed"),
         (r"/Matt/p0_scripts/gen_disputes\.v_k13\.py$", "a stray copy, identical to p0_scripts/trail/gen_disputes.v_k13.py, which is listed")]
DIGESTS_ONLY = {"sp_durable/Matt/close/transcripts_on_disk.v1.json", "sp_durable/Matt/p0_scripts/trail/list_transcripts_matt.py"}  # a list of places and digests and the script that makes it, no transcript (ruling R248 point 6)
never = lambda r: None if r in DIGESTS_ONLY else next((w for x, w in NEVER if re.search(x, "/" + r)), None); pick, why, left = {}, collections.defaultdict(set), {}  # noqa: E731


def add(p, reason):
    r = rel(p); n = never(r) or ("" if r.startswith("sp_durable/Matt/") else "shared by several books: it reaches main by its own way, never with one book")
    if n: left.setdefault(r, {"reason": n, "cited_in": set()})["cited_in"].add(reason)
    else: pick[r] = p; why[r].add(reason)


for pat, reason in [("writer_landed/**/*", "rows as written"), ("review/*", "review: tools, instructions and launch messages"), ("review/r1/**/*", "review: records"), ("close/*", "the close: final rows, the joined confirm record, how they were made"), ("disputes.json", "disputes record"), ("disputes.read_by_*.json", "disputes record as readers read it"), ("checks/*", "checks of the setup"), ("review/judge/*", "review: the judge"), ("review/port/*", "review: how its tools were made"), ("DISPUTES_%s.md" % BOOK, "disputes record"), ("decision_trail/**/*", "decision trail"), ("NOTES.md", "notes"), ("fable_end_review/**/*", "for the end review"),
                    ("book_strategy_%s.md" % BOOK, "strategy"), ("strategy_plan_%s.json" % BOOK, "strategy"), ("pmarks_%s.json" % BOOK, "paragraph marks the rows cite"), ("matt_device_inventory.json", "device counts the rows cite"), ("owner_inputs/*", "what the owner decided"), ("*_attempt_receipts.jsonl", "worker receipts"),
                    ("tools/*", "checking scripts"), ("writer_lanes/*", "the writers' instructions, launch messages and the check of their rows"), ("_*_matt.py", "setup scripts"), ("p0_scripts/trail/**/*", "scripts of the decision trail"), ("p0_scripts/fix/**/*", "scripts of the fix pass"), ("p0_scripts/judge/**/*", "scripts of the ruling"), ("p0_scripts/shown/**/*", "scripts of the count of breaks shown beforehand"), ("p0_scripts/claims/**/*", "scripts of the claim checks"), ("p0_scripts/mk_carry_list_matt.py", "how this list was made"), ("%s_rp.txt" % BOOK, "text the checking scripts read"), ("%s_sbl.txt" % BOOK, "text the checking scripts read"), ("%s_web*" % BOOK, "text the checking scripts read"),
                    ("verse_inventory.json", "verse counts the checking scripts read"), ("web_greek_*.json", "verse counts the checking scripts read"), ("matt_stage_report.json", "what the setup made"), ("matt_start_readiness.v1.json", "what the setup made")]:
    for p in sorted(B.glob(pat)):
        if p.is_file() and ".pre_" not in p.name and "__pycache__" not in p.parts: add(p, reason)
runs = [json.loads(x) for x in sorted((B / "decision_trail").glob("worker_runs.v*.jsonl"))[-1].read_text(encoding="utf-8").split("\n") if x]
for r in runs:
    for k in ("instructions", "launch_message"):
        p = M8 / r[k]["path"]; assert p.is_file() and sha(p.read_bytes()) == r[k]["sha256"], (r["run"], k); add(p, "worker list: " + k.replace("_", " "))
ix = collections.defaultdict(list)
for p in B.rglob("*"):
    if p.is_file() and ".pre_" not in p.name: ix[p.name].append(p)
NAME = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.\-]*\.(?:py|jsonl|json|md|txt|csv|usfm|yaml|tsv)\b"); unseen = collections.defaultdict(set); FINAL = B / "review/r1/rows_fixed.b10.jsonl"
src = [("rows", FINAL), ("disputes record", B / "disputes.json"), ("disputes record", B / ("DISPUTES_%s.md" % BOOK)), ("notes", NOTES), ("word list", sorted((B / "decision_trail").glob("greek_disagreements.v*.json"))[-1])]
for n, t in [(n, p.read_text(encoding="utf-8")) for n, p in src] + [("worker list", " ".join(r["role"] for r in runs))]:
    for f in sorted(set(NAME.findall(t))):
        hit = ix.get(f) or [q for d in (SP / "campaign", M8 / "tools", M8 / "checks") if d.is_dir() for q in sorted(d.rglob(f)) if q.is_file()] or [q for q in (M8 / f,) if q.is_file()]
        live = [p for p in hit if not never(rel(p)) and "/phase0_records/" not in rel(p)] or [p for p in hit if not never(rel(p))]
        if live: add(sorted(live, key=lambda p: (len(p.parts), str(p)))[0], "cited in: " + n)
        elif hit: add(hit[0], "cited in: " + n)
        else:
            away = [q for d in ("campaign", "greek_substrate", "lexical_substrate") if (SP / d).is_dir() for q in sorted((SP / d).rglob(f))] + [q for q in sorted(M8.glob("*substrate*/**/" + f))]
            add(away[0], "cited in: " + n) if away else unseen[f].add(n)
TEST = sorted((B / "decision_trail").glob("trail_reader_test.v*.json"))[-1]; PATHS = re.compile(r"(?:sp_durable/)?(?:Matt/)?[A-Za-z0-9_][A-Za-z0-9_.\-]*(?:/[A-Za-z0-9_][A-Za-z0-9_.\-]*)+\.[a-z0-9]+")
for n, p in [("disputes record", B / "disputes.json"), ("reader test", TEST), ("joined confirm record", B / "close/confirm.final.v3.json"), ("notes", NOTES), ("list of digests", B / "decision_trail/checks/r284/record_digests.v4.json")]:
    for f in sorted(set(PATHS.findall(p.read_text(encoding="utf-8")))):
        for q in (B / f, SP / f, M8 / f):
            if q.is_file() and ".pre_" not in q.name: add(q, "named by path in: " + n); break
for r, p in list(pick.items()):  # a carried script brings the book's own modules it imports
    stack = [p] if r.endswith(".py") else []
    while stack:
        q = stack.pop()
        for m in re.findall(r"^\s*(?:from|import) ([A-Za-z_]\w*)|(?:;|\bimport) ?(?:from|import) ([A-Za-z_]\w*)", q.read_text(encoding="utf-8"), re.M):
            for c in (q.parent / ((m[0] or m[1]) + ".py"), B / "tools" / ((m[0] or m[1]) + ".py")):
                if c.is_file() and rel(c) not in pick:
                    add(c, "imported by " + q.name)
                    if rel(c) in pick: stack.append(c)
BAD = [("e-mail address", rb"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.(?:com|org|net|edu|io|dev|ai)\b"), ("token or key", rb"gh[pousr]_[A-Za-z0-9]{20,}|github[_]pat_|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[abp]-|-----BEGIN [A-Z ]*PRIVATE KEY|[Bb]earer [A-Za-z0-9._-]{20,}|(?:password|api_key|secret)\s*[=:]\s*[\"'][^\"']{6,}")]
files, hits, named = [], [], []; empty = [r for r, p in sorted(pick.items()) if not p.stat().st_size]; cr = []
for r, p in sorted(pick.items()):
    raw = p.read_bytes(); b = raw.replace(b"\r\n", b"\n"); hits += [(r, w, m.group(0)[:12].decode("latin-1") + "...") for w, x in BAD for m in [re.search(x, b)] if m]; n = len(re.findall(rb"[Uu]sers[\\/]+lowel", b)); named += [r] if n else []; cr += [r] if b"\r" in b else []
    files.append({"path": r, "sha256": sha(b), "bytes": len(b), "why": sorted(why[r])} | ({"local_account_name": n} if n else {}) | ({"working_copy_sha256": sha(raw)} if raw != b else {}))
st = B / ("book_strategy_%s.md" % BOOK); files.append({"path": "book_strategy/%s.md" % BOOK, "copy_of": rel(st), "sha256": sha(st.read_bytes()), "bytes": st.stat().st_size, "why": ["the place main keeps every book's strategy"]})
if hits or cr: print("REFUSED:", hits[:20], "| Windows line endings:", cr[:20]); sys.exit(1)
o = {"schema": "m8_carry_list.v1", "book": BOOK, "rows_sha256": sha(FINAL.read_bytes()), "disputes_sha256": sha((B / "disputes.json").read_bytes()), "empty_ok": empty, "files": files, "count": len(files), "bytes": sum(f["bytes"] for f in files), "cited_and_left_out": [{"path": k, "reason": v["reason"], "cited_in": sorted(v["cited_in"]), "sha256": sha((M8 / k).read_bytes())} for k, v in sorted(left.items())],
     "named_but_not_a_file_of_this_book": {k: sorted(v) for k, v in sorted(unseen.items())}, "files_with_the_local_account_name": len(named), "windows_line_endings_made_plain": sum("working_copy_sha256" in f for f in files), "checked": "no e-mail address, token or key and no Windows line ending in any listed file as published. Where a file has working_copy_sha256, the working copy has Windows line endings and that digest, which receipts may quote; the published copy differs from it in the line endings only and has the digest in sha256"}
OUT.open("xb").write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); g, gs = collections.Counter(), collections.Counter()
for f in files: k = "/".join(f["path"].split("/")[1:4]) if f["path"].count("/") > 2 else f["path"]; g[k] += 1; gs[k] += f["bytes"]
print(json.dumps({"files": len(files), "KB": o["bytes"] // 1024, "account name in": len(named), "line endings made plain": o["windows_line_endings_made_plain"], "empty": empty, "left out": collections.Counter(v["reason"][:40] for v in left.values()), "not found": o["named_but_not_a_file_of_this_book"]}, indent=1, ensure_ascii=False)); print({k: (g[k], gs[k] // 1024) for k in g if gs[k] > 40000})
