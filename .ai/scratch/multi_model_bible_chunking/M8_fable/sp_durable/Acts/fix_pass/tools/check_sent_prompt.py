"""Compare the prompt a lane actually received (the first user message of its own record) with the launch message file, byte for byte after LF
normalisation. Prints MATCH or MISMATCH with the first differing position and both sides around it (60 characters), and the sha256 of each side.
Made 2026-12-22 after the orchestrator typed part of a digest into SW4's prompt (the gate checks the file, not what was sent).
usage: check_sent_prompt.py RECORD.jsonl MESSAGE_FILE [--last]"""
import hashlib, json, sys
sys.stdout.reconfigure(encoding="utf-8")
rec, mf = sys.argv[1:3]; sent = None; last = "--last" in sys.argv[3:]  # --last: the latest prompt (a follow-up sent by message), not the first
for l in open(rec, encoding="utf-8"):
    d = json.loads(l) if l.strip() else {}
    m = d.get("message") or {}
    if d.get("type") == "user" and m.get("role") == "user":
        c = m.get("content"); t = c if isinstance(c, str) else "".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
        if t.strip():
            sent = t
            if not last: break
if sent is None: print("NO PROMPT FOUND"); sys.exit(2)
want = open(mf, encoding="utf-8", newline="").read().replace("\r\n", "\n").rstrip("\n"); got = sent.replace("\r\n", "\n").rstrip("\n")
h = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()[:12]  # noqa: E731
if want == got: print("MATCH sent %s file %s chars %d" % (h(got), h(want), len(got))); sys.exit(0)
if last and got.count(want) == 1:  # a follow-up sent by message arrives inside the harness's wrapper; the file's text must stand in it whole, once
    a = got.index(want); print("MATCH inside the message wrapper: file %s chars %d | wrapper before %d chars %r | after %d chars %r"
                               % (h(want), len(want), a, got[:a][:160], len(got) - a - len(want), got[a + len(want):][:160])); sys.exit(0)
i = next((k for k in range(min(len(want), len(got))) if want[k] != got[k]), min(len(want), len(got)))
print("MISMATCH at %d | file: %r | sent: %r | sent %s file %s" % (i, want[max(0, i - 30):i + 30], got[max(0, i - 30):i + 30], h(got), h(want))); sys.exit(1)
