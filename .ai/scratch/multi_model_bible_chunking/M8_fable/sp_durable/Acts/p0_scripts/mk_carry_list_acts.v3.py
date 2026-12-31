"""List every file of Acts that goes to main when it closes, with its sha256: CARRY_LIST.v1.json. It copies nothing and publishes nothing.
Made from Matt/p0_scripts/mk_carry_list_matt.py, with Acts' own folders.
Version 2 (2026-12-30): the list no longer gives a digest for itself; version 1 gave that of the list being replaced.
Version 3 (2026-12-30): files whose names the publishing tool refuses are left out: eight setup files with "mirror" in the name, and two earlier copies of what a worker was sent. The two stay listed with their digests
under cited_and_left_out; the eight are counted under left_out_of_the_book_folder.
In: the rows as written, reviewed, fixed and final; both readers' records, the ruling, the fix pass, the confirm and record checks; the disputes record; the decision trail and its index; the notes; the strategy;
what the owner decided; the receipts; Acts' three texts, its verse list and its setup and checking scripts, so that the checks run from main; each worker's instructions and launch message; and every script or
evidence file that a row, an entry, the notes or the worker list names.
Out, whatever cites it: anything named NOT_FOR_COMMIT, transcripts and shell output, orchestrator_scratch, greek_substrate, lexical_substrate and what was built from them, reading packets (the
scripts that made them and both whole Greek texts of Acts are in the list), .pre_ copies, trial copies, caches. What is cited and left out is listed with the reason.
Checked in every file: e-mail addresses, tokens and keys (REFUSED), a lone carriage return (REFUSED) and the local account name (counted; most of those files are bound by hash and cannot be edited).
A working copy with Windows line endings is listed as it is published, with plain line endings and with both digests; the working copy is not changed.
usage: mk_carry_list_acts.v3.py M8_FOLDER OUT.json [NOTES_DRAFT]   (without NOTES_DRAFT the file NOTES.md is read)"""
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BOOK = "Acts"
M8, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
SP = M8 / "sp_durable"
B = SP / BOOK
NOTES = Path(sys.argv[3]).resolve() if len(sys.argv) > 3 else B / "NOTES.md"
FINAL = B / "fix_pass/applied/rows_after_fix_lanes.v3.jsonl"
CONFIRM = B / "close/confirm.final.v2.json"
WORDS = B / "decision_trail/acts_greek_parse_disagreements.v2.json"
RUNS = B / "decision_trail/worker_runs.v5.jsonl"
TEST = B / "decision_trail/trail_reader_test.v1.json"
PACKET = "a reading packet: the scripts that made it are in this list, and so are both whole Greek texts of Acts"
NEVER = [
    (r"NOT_FOR_COMMIT", "marked not for commit"),
    (r"orchestrator_scratch|/scratch_records_", "the orchestrator's scratch is never committed"),
    (r"greek_substrate|lexical_substrate", "source texts and lexicons are never committed with a book"),
    (r"/lexical/|/lexical_port(_v\d)?/|/phase0_landed/LX\d", "built from the lexicon files; never committed"),
    (r"/decision_trail/readers/R[FS]/[^/]+/work/w_G\d+\.txt$", "holds lexicon entries; never committed"),
    (r"/freeze/", "the state files of the running work, not of the result"),
    (r"/CARRY_LIST\.v1\.json$", "this list itself: it is added to the copy for main beside the files it names"),
    (r"\.pre_[0-9a-f]+(?:\.[a-z]+)?$", "an earlier copy kept when a file was replaced"),
    (r"shell_output|/transcripts?/|\.output$|/__pycache__/|\.pyc$|/tool-results/", "transcripts, shell output or cache"),
    (r"/mirror/|/m8/", "a mirror"),
    (r"/fix_pass/trial/|/fix_pass/corrections_draft/|/not_sent/|\.unsent_", "a trial copy, or instructions that were never sent"),
    (r"/review/r1/(?:packets|texts)/(?!.*\.json$)", PACKET),
    (r"/review/record_check/packet[^/]*/(?!.*\.json$)|/review/record_check/prose_v\d/V\d+_P\d+\.md$", PACKET),
    (r"/decision_trail/story_packets/(?:SHARE_\d_facts\.md|r212_p1/disputes_step1\.json)$", PACKET),
    (r"/(?:decision_trail|fix_pass)/confirm/[^/]+/view_[^/]+\.md$", PACKET),
    (r"^(?!/sp_durable/Acts/tools/check_refs_mirror\.py$).*mirror[^/]*$", "a setup script or record whose name the publishing tool refuses (it has the word mirror)"),
    (r"/fix_pass/landing/FX3/e1_refused/pack_view_built_by_the_lane\.txt$|/fix_pass/packs/pack_FX3\.jsonl$|/writer/repair_pack\.v\d", PACKET),
]
DIGESTS_ONLY = {"sp_durable/Acts/close/transcripts_on_disk.v1.json"}  # a list of places and digests, no transcript (ruling R248 point 6)
FOLDERS = [
    ("writer_landed/**/*", "rows as written"), ("writer/**/*", "rows as written: the repair run"), ("fix_pass/**/*", "the fix pass and the corrections"), ("review/**/*", "review: records, instructions, tools"),
    ("close/*", "the close: how the joined records were made, and what the checks said"), ("disputes.json", "disputes record"), ("DISPUTES_Acts.md", "disputes record"), ("decision_trail/**/*", "decision trail"),
    ("NOTES.md", "notes"), ("fable_end_review/**/*", "for the end review"), ("book_strategy_Acts.md", "strategy"), ("strategy_plan_Acts.json", "strategy"), ("strategy_candidate/**/*", "strategy: how it was made and checked"),
    ("pmarks_Acts.json", "paragraph marks the rows cite"), ("acts_device_inventory.json", "device counts the rows cite"), ("owner_inputs/*", "what the owner decided"), ("*_attempt_receipts.jsonl", "worker receipts"),
    ("tools/**/*", "checking scripts"), ("tool_candidates/**/*", "checking scripts"), ("toolkit_review/**/*", "review of the checking scripts"), ("writer_lanes/**/*", "the writers' instructions, launch messages and checks"),
    ("phase0_lanes/**/*", "the setup: instructions and launch messages"), ("phase0_records/**/*", "the setup: records"), ("phase0_landed/**/*", "the setup: what the workers returned"),
    ("_*_acts.py", "setup scripts"), ("p0_scripts/**/*", "scripts of the setup, the checks and the log"), ("Acts_rp.txt", "text the checking scripts read"), ("Acts_sbl.txt", "text the checking scripts read"), ("Acts_web*", "text the checking scripts read"),
    ("verse_inventory.json", "verse counts the checking scripts read"), ("web_greek_*.json", "verse counts the checking scripts read"), ("acts_stage_report.json", "what the setup made"), ("acts_start_readiness.v1.json", "what the setup made"),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rel(p):
    return p.resolve().relative_to(M8).as_posix()




def never(r):
    return None if r in DIGESTS_ONLY else next((w for x, w in NEVER if re.search(x, "/" + r)), None)


pick, why, left = {}, collections.defaultdict(set), {}


def add(p, reason):
    r = rel(p)
    n = never(r) or ("" if r.startswith("sp_durable/Acts/") else "shared by several books, or another book's: it reaches main by its own way, never with this book")
    if n:
        left.setdefault(r, {"reason": n, "cited_in": set()})["cited_in"].add(reason)
    else:
        pick[r] = p
        why[r].add(reason)


for pat, reason in FOLDERS:
    for p in sorted(B.glob(pat)):
        if p.is_file() and not never(rel(p)):
            add(p, reason)
runs = [json.loads(x) for x in RUNS.read_text(encoding="utf-8").split("\n") if x]
for r in runs:
    for k in ("instructions", "launch_message"):
        p = M8 / r[k]["path"]
        assert p.is_file() and sha(p.read_bytes()) == r[k]["sha256"], (r["run"], k)
        add(p, "worker list: " + k.replace("_", " "))
ix = collections.defaultdict(list)
for p in sorted(B.rglob("*")):
    if p.is_file() and ".pre_" not in p.name:
        ix[p.name].append(p)
NAME = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.\-]*\.(?:py|jsonl|json|md|txt|csv|usfm|yaml|tsv)\b")
unseen = collections.defaultdict(set)
src = [("rows", FINAL), ("disputes record", B / "disputes.json"), ("disputes record", B / "DISPUTES_Acts.md"), ("notes", NOTES), ("word list", WORDS)]
for n, t in [(n, p.read_text(encoding="utf-8")) for n, p in src] + [("worker list", " ".join(r["role"] for r in runs))]:
    for f in sorted(set(NAME.findall(t))):
        hit = ix.get(f) or [q for d in (SP / "campaign", M8 / "tools", M8 / "checks") if d.is_dir() for q in sorted(d.rglob(f)) if q.is_file()] or [q for q in (M8 / f,) if q.is_file()]
        live = [p for p in hit if not never(rel(p))]
        if live:
            add(sorted(live, key=lambda p: (len(p.parts), str(p)))[0], "cited in: " + n)
        elif hit:
            add(hit[0], "cited in: " + n)
        else:
            away = [q for d in ("campaign", "greek_substrate", "lexical_substrate") if (SP / d).is_dir() for q in sorted((SP / d).rglob(f))] + sorted(M8.glob("*substrate*/**/" + f))
            if away:
                add(away[0], "cited in: " + n)
            else:
                unseen[f].add(n)
PATHS = re.compile(r"(?:sp_durable/)?(?:Acts/)?[A-Za-z0-9_][A-Za-z0-9_.\-]*(?:/[A-Za-z0-9_][A-Za-z0-9_.\-]*)+\.[a-z0-9]+")
for n, p in [("rows", FINAL), ("disputes record", B / "disputes.json"), ("reader test", TEST), ("joined confirm record", CONFIRM), ("notes", NOTES), ("receipt sidecar", B / "close/receipt_sidecar.v1.json"), ("worker list", RUNS)]:
    for f in sorted(set(PATHS.findall(p.read_text(encoding="utf-8")))):
        for q in (B / f, SP / f, M8 / f):
            if q.is_file() and ".pre_" not in q.name:
                add(q, "named by path in: " + n)
                break
IMP = re.compile(r"^\s*(?:from|import) ([A-Za-z_]\w*)|(?:;|\bimport) ?(?:from|import) ([A-Za-z_]\w*)", re.M)
for r, p in list(pick.items()):  # a listed script brings the book's own modules it imports
    stack = [p] if r.endswith(".py") else []
    while stack:
        q = stack.pop()
        for m in IMP.findall(q.read_text(encoding="utf-8")):
            for c in (q.parent / ((m[0] or m[1]) + ".py"), B / "tools" / ((m[0] or m[1]) + ".py")):
                if c.is_file() and rel(c) not in pick:
                    add(c, "imported by " + q.name)
                    if rel(c) in pick:
                        stack.append(c)
BAD = [("e-mail address", rb"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.(?:com|org|net|edu|io|dev|ai)\b"),
       ("token or key", rb"gh[pousr]_[A-Za-z0-9]{20,}|github[_]pat_|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[abp]-|-----BEGIN [A-Z ]*PRIVATE KEY|[Bb]earer [A-Za-z0-9._-]{20,}|(?:password|api_key|secret)\s*[=:]\s*[\"'][^\"']{6,}")]
files, hits, named, cr = [], [], 0, []
kept_back, other = collections.Counter(), []  # every file of the book's folder is either listed or counted here with its reason
for p in sorted(B.rglob("*")):
    if p.is_file() and rel(p) not in pick:
        n = never(rel(p)) or ("a writer's working file that no record names" if "/writer_measures/" in rel(p) else "")
        kept_back[n or "other: see left_out_other"] += 1
        other += [] if n else [rel(p)]
empty = [r for r, p in sorted(pick.items()) if not p.stat().st_size]
for r, p in sorted(pick.items()):
    raw = p.read_bytes()
    b = raw.replace(b"\r\n", b"\n")
    hits += [(r, w, m.group(0)[:12].decode("latin-1") + "...") for w, x in BAD for m in [re.search(x, b)] if m]
    cr += [r] if b"\r" in b else []
    n = len(re.findall(rb"[Uu]sers[\\/]+lowel", b))
    named += bool(n)
    files.append({"path": r, "sha256": sha(b), "bytes": len(b), "why": sorted(why[r])} | ({"local_account_name": n} if n else {}) | ({"working_copy_sha256": sha(raw)} if raw != b else {}))
st = B / "book_strategy_Acts.md"
files.append({"path": "book_strategy/Acts.md", "copy_of": rel(st), "sha256": sha(st.read_bytes()), "bytes": st.stat().st_size, "why": ["the place main keeps every book's strategy"]})
if hits or cr:
    print("REFUSED:", hits[:20], "| lone carriage return:", cr[:20])
    sys.exit(1)
plain = sum("working_copy_sha256" in f for f in files)
o = {"schema": "m8_carry_list.v1", "book": BOOK, "rows_sha256": sha(FINAL.read_bytes()), "disputes_sha256": sha((B / "disputes.json").read_bytes()), "notes_read": NOTES.name, "empty_ok": empty, "files": files, "count": len(files),
     "bytes": sum(f["bytes"] for f in files), "left_out_of_the_book_folder": dict(sorted(kept_back.items())), "left_out_other": other,
     "cited_and_left_out": [{"path": k, "reason": v["reason"], "cited_in": sorted(v["cited_in"])} | ({} if k.endswith("/CARRY_LIST.v1.json") else {"sha256": sha((M8 / k).read_bytes())}) for k, v in sorted(left.items())],
     "named_but_not_a_file_of_this_book": {k: sorted(v) for k, v in sorted(unseen.items())}, "files_with_the_local_account_name": named, "windows_line_endings_made_plain": plain,
     "checked": "no e-mail address, token or key and no Windows line ending in any listed file as published. Where a file has working_copy_sha256, the working copy has Windows line endings and that digest, which receipts may quote; the published copy differs from it in the line endings only and has the digest in sha256"}
with OUT.open("xb") as fh:
    fh.write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"files": len(files), "KB": o["bytes"] // 1024, "account name in": named, "line endings made plain": plain, "empty": len(empty), "left out of the folder": o["left_out_of_the_book_folder"], "other": other[:40],
                  "earlier copies kept because a worker was given them": sorted(r for r in pick if ".pre_" in r), "cited and left out": collections.Counter(v["reason"][:45] for v in left.values()), "not found": o["named_but_not_a_file_of_this_book"]}, indent=1, ensure_ascii=False))
