"""Port the record-check tools to shares of one part, with a plan of about eight replies (2026-12-29: K8, the first two-part reader, was compacted at 165,457 tokens and used 19 replies,
2,274,474 tokens; one part ends near 137,000). The checks themselves are unchanged. Every replacement must match the stated number of times. Create-only.
usage (from SP): port_v6.py OUT"""
import hashlib, sys
from pathlib import Path
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); TL = Path("Acts/fix_pass/tools"); h = lambda s: hashlib.sha256((TL / s).read_bytes()).hexdigest()  # noqa: E731
def port(src, dst, reps):
    b = (TL / src).read_bytes(); t = b.decode("utf-8"); assert b"\r" not in b
    for old, new, n in reps:
        assert t.count(old) == n, (src, t.count(old), old[:90]); t = t.replace(old, new)
    p = out / dst; assert not p.exists(), dst; p.write_bytes(t.encode("utf-8")); print(dst, hashlib.sha256(t.encode("utf-8")).hexdigest()[:12])
S1, S2, S3 = "BRIEF_RECORD_ACTS.v5.template.md", "build_record_launch_acts_v5.py", "land_record_v3.py"
t = (TL / S1).read_text(encoding="utf-8"); i = t.index("**Finish one part before you open the next.**"); j = t.index("**Step 1. Are the reasons real?**"); OLD = t[i:j]
NEW = """**Few replies.** Every reply reads your whole context again, so the number of replies sets the cost. Tool calls made together in one reply add almost nothing. Put everything a step needs into one reply. One part needs about eight replies:
1. the digest of this brief, and the brief (done once you read this);
2. together: the digests of the pinned files in one command, the word lookup's `rules`, `Q_marks.md` whole and the part's reasons file whole. Open the files with the Read tool; the shell cuts its output at about 7,000 characters;
3. every verse and word lookup your grades need, as separate calls in one reply;
4. the G file and, after it in the same reply, the command in FINISH with `--so-far` added. It checks only what is saved. If it names a fault in the G file, correct it now, before you open any records file;
5. the part's records file, whole, and nothing else;
6. every lookup and search that step 2 needs, as separate calls in one reply;
7. the E file and, after it in the same reply, the command with `--so-far` again (after your last file, the command as FINISH gives it). Correct whatever it names;
8. your final message.

This is a plan, not a limit. Where a check needs another reply, take it; never skip or shorten a check to save one. If your share has something after its first part, finish and check the part first, then open the rest. Never open a records file in the same reply as a reasons file.
Your context is cut back when it grows too long, and what you had read is then gone: a grade or an answer written after that counts only if the file it rests on was read again. Your share fits if every file is opened once.

"""
port(S1, "BRIEF_RECORD_ACTS.v6.template.md", [
    ("<!-- v5 (one part", "<!-- v6 (one part a reader, a plan of about eight replies), made by port_v6.py from BRIEF_RECORD_ACTS.v5.template.md sha256 %s -->\n<!-- v5 (one part" % h(S1), 1),
    (OLD, NEW, 1), ("work through your {{N_PARTS}} parts, {{PART_LIST}}, in that order", "work through your {{N_PARTS}}, {{PART_LIST}}", 1)])
port(S2, "build_record_launch_acts_v6.py", [
    ("# v5 (two-part shares,", "# v6 (one-part shares, brief template v6, a line in the message on how to open the brief, readers K17 on), made by port_v6.py from build_record_launch_acts_v5.py sha256 %s\n# v5 (two-part shares," % h(S2), 1),
    ("usage: build_record_launch_acts_v5.py --reader K7..K16 --packet review/record_check/packet_v4", "usage: build_record_launch_acts_v6.py --reader K17..K33 --packet review/record_check/packet_v5", 1),
    ('"BRIEF_RECORD_ACTS.v5.template.md"', '"BRIEF_RECORD_ACTS.v6.template.md"', 1),
    ("each with a share of about equal size. You are %s, with parts %s:", "each with a small share. You are %s, with part %s:", 1),
    ('"{{N_PARTS}}": str(len(T["parts"]))', '"{{N_PARTS}}": "one part" if len(T["parts"]) == 1 else "%d parts" % len(T["parts"])', 1),
    ('    msg = MESSAGE.format(work=WORK, authority=authority, brief=str(brief), sha=sha(data), efficiency=eff, out=str(out))\n',
     '    msg = MESSAGE.format(work=WORK, authority=authority, brief=str(brief), sha=sha(data), efficiency=eff, out=str(out))\n    old = "Then read the brief whole and execute it."\n    if msg.count(old) != 1: raise SystemExit("REFUSED: the message does not hold the reading line once")\n    msg = msg.replace(old, "Then read the brief whole and execute it. Open it with the Read tool in one call, in the same reply as the digest command: the shell cuts its output at about 7,000 characters.")\n', 1)])
port(S3, "land_record_v4.py", [
    ("# v3: packet_v4", "# v4: packet_v5 for readers K17 on (one part each), packet_v4 for K8. Made by port_v6.py from land_record_v3.py sha256 %s\n# v3: packet_v4" % h(S3), 1),
    ('else "packet_v4")', 'else "packet_v5" if int(K[1:]) >= 17 else "packet_v4")', 1)])
