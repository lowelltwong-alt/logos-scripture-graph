"""later_answer.py K AGENT: the later answer of record reader K to the R107 question, built from the records and measured, never typed.
- sent: the message file rec/aa_ptr/asked_again_RK.txt; the send tool's input is taken from this session's own record and compared byte for byte (cmp);
  the run's own record must hold it as a user message (asked_at = that record's time).
- coverage: 80-character pieces of the entries file against the run's tool results AFTER asked_at only (earlier reads of older packets don't count); under 99% = refused.
- reply: the run's last text after asked_at (answered_at = its time); each answer's grade and reason are cut from it, word for word.
Writes rec/la/later_answer_RK.json and prints what to check. Exit 1 on any failure."""
import hashlib, json, re, sys
from pathlib import Path
sys.path.insert(0, "."); from read_coverage_rev import TD, pieces, sq
k, agent = int(sys.argv[1]), sys.argv[2]
MAIN = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\9c1714af-600f-4fcc-bdef-ab98f3be8902.jsonl")
msgf = Path("rec/aa_ptr/asked_again_R%d.txt" % k); msg = msgf.read_text(encoding="utf-8")
man = json.load(open("rec/aa_inst/asked_again_manifest.json", encoding="utf-8"))["R%d" % k]
ent = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\decision_trail\readers\R%d\asked_again_entries_R%d.txt" % (k, k))
R = {json.loads(l)["decision_id"]: json.loads(l)["span"] for l in open("fr/rows_v1_final.jsonl", encoding="utf-8")}
def vo(s):
    a, _, b = s.replace("Rev.", "").partition("-"); (c1, v1), (c2, v2) = a.split("."), b.split(".")
    return "%s:%s-%s" % (c1, v1, v2) if c1 == c2 else "%s:%s-%s:%s" % (c1, v1, c2, v2)
fail = []
# 1. what the send tool received, from this session's own record
inp = None
with MAIN.open(encoding="utf-8", errors="replace") as fh:
    for line in fh:
        if '"SendMessage"' not in line or agent not in line: continue
        try: r = json.loads(line)
        except ValueError: continue
        for b in (r.get("message") or {}).get("content") or []:
            if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "SendMessage" and (b.get("input") or {}).get("to") == agent: inp = b["input"]["message"]
cmp_ok = inp is not None and inp.encode("utf-8") == msgf.read_bytes()
cmp_strip = inp is not None and inp.strip() == msg.strip()
print("send tool input vs message file: %s%s" % ("IDENTICAL BYTES" if cmp_ok else "DIFFERENT", "" if cmp_ok else " (equal after strip: %s)" % cmp_strip))
if not cmp_strip: fail.append("send input differs")
# 2. the run's record
recs = []
for line in next(TD.glob("agent-%s.jsonl" % agent)).read_text(encoding="utf-8", errors="replace").split("\n"):
    try: recs.append(json.loads(line))
    except ValueError: pass
txt = lambda r: (lambda c: c if isinstance(c, str) else "".join(x.get("text", "") for x in c or [] if isinstance(x, dict) and x.get("type") == "text"))((r.get("message") or {}).get("content"))
asked = [r for r in recs if r.get("type") == "user" and msg.strip() in txt(r)]
if len(asked) != 1: fail.append("message found %d times in the run's record" % len(asked)); print(fail); sys.exit(1)
asked_at = asked[0]["timestamp"]; i0 = recs.index(asked[0])
after = recs[i0 + 1:]
seen = []
for r in after:
    for b in (r.get("message") or {}).get("content") or []:
        if isinstance(b, dict) and b.get("type") == "tool_result":
            t = b.get("content"); t = t if isinstance(t, str) else " ".join(x.get("text", "") for x in t or [] if isinstance(x, dict))
            seen.append(sq(re.sub(r"(?m)^\s*\d+\t", "", t)))                    # as read_coverage_rev.shown: the Read tool's line numbers are not text
S = "\n".join(seen)
P = [p for ln in ent.read_text(encoding="utf-8").split("\n") for p in pieces(sq(ln)) if len(p) >= 12]; cov = sum(len(p) for p in P if p in S) / sum(map(len, P))   # per line, as cov_run.py --packets
print("entries file shown after asked_at: %.4f of %d characters" % (cov, sum(map(len, P))))
if cov < .99: fail.append("entries file under 99%%: %.4f" % cov)
tools = [(b.get("name"), json.dumps(b.get("input"), ensure_ascii=False)[:160]) for r in after for b in (r.get("message") or {}).get("content") or [] if isinstance(b, dict) and b.get("type") == "tool_use"]
print("tool calls after asked_at:", len(tools)); [print("  ", t) for t in tools]
allowed = {str(ent)} | set(re.findall(r"C:\\\S+?record_packet\\R\d_[AB]\d\d\.md", msg))
for nm, s in [(b.get("name"), json.dumps(b.get("input"), ensure_ascii=False).replace("\\\\", "\\")) for r in after for b in (r.get("message") or {}).get("content") or [] if isinstance(b, dict) and b.get("type") == "tool_use"]:
    if nm not in ("Read", "Grep", "PowerShell") or not any(x in s for x in allowed) or (nm == "PowerShell" and "Get-FileHash" not in s): fail.append("tool call outside the message's bounds: %s %s" % (nm, s[:120]))
print("allowed files:", len(allowed), "| calls outside them:", sum(f.startswith("tool call outside") for f in fail))
models = sorted({(r.get("message") or {}).get("model") for r in after if r.get("type") == "assistant"})
print("models after asked_at:", models)
if models != ["claude-fable-5-2"]: fail.append("model %s" % models)
last = [r for r in after if r.get("type") == "assistant" and txt(r).strip()]
reply, answered_at = txt(last[-1]).strip(), last[-1]["timestamp"]
# 3. answers, cut from the reply
answers = []
heads = []
for a in man["asked_about"]:
    u = a["decision_id"]; v = vo(R[u]); full = R[u].replace("Rev.", "").replace(".", ":")
    pat = re.compile(r"(?m)^[*_#\s]*(?:Rev(?:elation)?\.?\s*)?(%s|%s)\b" % (re.escape(v), re.escape(v.split("-")[0] + "-" + full.split("-")[1])))
    hit = list(pat.finditer(reply))
    if len(hit) != 1: fail.append("%s: %d paragraphs begin with %s" % (u, len(hit), v)); continue
    heads.append((hit[0].start(), u, v))
heads.sort()
tail = re.search(r"(?m)^\s*I (?:opened|wrote|ran) ", reply)           # the reader's closing note on what it opened is not part of any answer
for n, (at, u, v) in enumerate(heads):
    end = heads[n + 1][0] if n + 1 < len(heads) else (tail.start() if tail and tail.start() > at else len(reply))
    seg = reply[at:end]
    m = re.search(r"\b(real|thin|false)\b", seg, re.I)
    why = seg[m.end():].lstrip(" .:;,—–-*_").strip()
    answers.append({"decision_id": u, "grade": m.group(1).lower(), "why": why})
    print("%s %s -> %s | %s" % (u, v, m.group(1).lower(), why[:160].replace("\n", " ")))
answers.sort(key=lambda o: [x["decision_id"] for x in man["asked_about"]].index(o["decision_id"]))
d = {"schema": "m8.reader_later_answer.v1", "book": "Rev", "run": man["run"], "first_report_sha256": man["first_report_sha256"], "question": man["question"],
     "sent": msg, "sent_sha256": hashlib.sha256(msgf.read_bytes()).hexdigest(), "entries_file": "Rev/decision_trail/readers/R%d/%s" % (k, ent.name), "entries_file_sha256": hashlib.sha256(ent.read_bytes()).hexdigest(),
     "entries_file_shown": round(cov, 4), "asked_at": asked_at, "asked_about": man["asked_about"], "reply": reply, "answered_at": answered_at, "answers": answers,
     "measured": "asked_at, answered_at, the reply and the share of the entries file shown are taken from the run's own record by rec/later_answer.py; the send tool's input from the coordinating session's own record"}
Path("rec/la").mkdir(exist_ok=True); out = Path("rec/la/later_answer_R%d.json" % k)
out.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("asked_at", asked_at, "| answered_at", answered_at, "|", out, hashlib.sha256(out.read_bytes()).hexdigest()[:12], "| FAIL" if fail else "| OK", fail)
sys.exit(1 if fail else 0)
