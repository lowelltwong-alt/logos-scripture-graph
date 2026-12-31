# v9 (brief template v9, reader K35), made by port_v16.py from build_record_launch_acts_v8.py sha256 dfeee3dd7c2cb56704c3a1f16c3aa07e70f1b273134444744f98ed454a977390
# v8 (brief template v8, reader K34), made by port_v13.py from build_record_launch_acts_v7.py sha256 7d83cb6d99a0f2538d537caa68098bfde8513b62d3fe1815d8cba1ab62184b72
# v7 (brief template v7, readers K27 on), made by port_v9.py from build_record_launch_acts_v6.py sha256 3d21bac815b9242b07aa39d0b0280c64331e69b9e6f6e09e0e813e6adf59848b
# v6 (one-part shares, brief template v6, a line in the message on how to open the brief, readers K17 on), made by port_v6.py from build_record_launch_acts_v5.py sha256 ba4ffaa8f7411114e83c00fc1e824a0e73c8c321145ae655a54675b4e4ae47fe
# v5 (two-part shares, brief template v5, assembler v3, readers K7 on), made by port_v5.py from build_record_launch_acts_v4.py sha256 eb128acadb215a0e9f1ca78c3b36d58fa879723ec78642500b1f7f618bfcaf19
# v4 (R212, R231: claude-sonnet-5-6; readers K4 to K9), made by port_v4.py from build_record_launch_acts_v3.py sha256 23a6baf140c1d0a292a4393bf9925ca688b860093ca05450cb4e79dcb56c8af0
# v3 (few replies), made by port_v3.py from build_record_launch_acts_v2.py sha256 c2bbca68a535455fb28816778b1c5f65db7547aabb4217978e3d41da1c996bf1
# v2 (R209), made by port_v2.py from build_record_launch_acts.py sha256 b4667abd0e913fea721b80e37389cf569192c058c76df6c3a630f1e4cfa0f8f1
"""Build one record-check reader's brief and launch message for Acts (T10; the coordinating session's ruling of 2026-12-22: one grading pass in Mark's form,
each entry graded once by a fresh Sonnet reader). Modelled on build_confirm_launch_d.py (same gate, pins and pin guard). Role reader; model claude-sonnet-5-6.
usage: build_record_launch_acts_v9.py --reader K35 --packet review/record_check/packet_v10 [--execution N] [--dry-run [--show DIR]]
  REL is the packet folder under sp_durable/Acts (todo_Kn.json and the Q files, made by mk_record_packet_acts.py). Brief and message are written
  create-only in Acts/review, after the pin guard says CLEAR for each."""
import hashlib, json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; REV = HERE.parents[1] / "review"; WL = HERE.parents[1] / "writer_lanes"; sys.path.insert(0, str(WL)); sys.dont_write_bytecode = True
import build_writer_launch as B                                                                          # noqa: E402
from build_launch import MESSAGE, write_once, sha, common, M8, worker_block                              # noqa: E402
import _launch_message_check as lmc                                                                      # noqa: E402
K = sys.argv[sys.argv.index("--reader") + 1]; assert re.fullmatch(r"K\d+", K), K
EX = int(sys.argv[sys.argv.index("--execution") + 1]) if "--execution" in sys.argv else 1; TAG = "" if EX == 1 else "_e%d" % EX
lane = "RECORD_" + K; SP = B.SP; MODEL = "claude-sonnet-5-6"; attempt = "acts_record_%s_a1" % K; out = Path(B.SCR) / ("lane_%s%s" % (lane, TAG))
WORK = "checking the saved record of why each candidate passage of the book was divided as it was"
PK = "Acts/" + sys.argv[sys.argv.index("--packet") + 1]; TODO = "%s/todo_%s.json" % (PK, K); TEMPLATE = "BRIEF_RECORD_ACTS.v9.template.md"; ASM = "Acts/fix_pass/tools/assemble_record_check_acts_v3.py"
grant = lmc.AUTHORITY["Acts"][0]; rng = lmc.ledger_range(M8, grant)
if rng is None: raise SystemExit("REFUSED: %s is absent from the ledger, or present more than once" % grant)
authority = lmc.authority_paragraph("Acts", M8, role="reader", model=MODEL); eff = worker_block(M8)
T = json.loads((SP / TODO).read_text(encoding="utf-8")); D = json.loads((SP / "Acts/disputes.json").read_text(encoding="utf-8"))
assert T["reader"] == K and T["rows_sha256"] == D["rows_sha256"] and T["disputes_sha256"] == sha((SP / "Acts/disputes.json").read_bytes()), "REFUSED: the packet is not made on the record in force"
for f, h in T["files"].items():
    if sha((SP / PK / f).read_bytes()) != h: raise SystemExit("REFUSED: %s is not at its packet digest" % f)
# The word extracts of the review round (Acts/review/mk_reader_words.py; about 178 MB in scratch, never committed, rebuilt to the same bytes from the layer):
# words.json must be at the digest recorded here, and every extract at its digest in words.json, or nothing is built.
WORDS = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\words_t"); WORDS_JSON = "b138c9546ef9"; LOOKUP = "Acts/review/word_lookup.py"
if not sha((WORDS / "words.json").read_bytes()).startswith(WORDS_JSON): raise SystemExit("REFUSED: words.json is not at %s" % WORDS_JSON)
for e in json.loads((WORDS / "words.json").read_text(encoding="utf-8"))["extracts"]:
    if sha((WORDS / e["file"]).read_bytes()) != e["sha256"]: raise SystemExit("REFUSED: the word extract %s is not at its digest" % e["file"])
p1, p2 = T["parts"][0]["part"], T["parts"][-1]["part"]; n_dec = sum(len(p["ids"]) - len(p["no_entry"]) for p in T["parts"])
PL = ", ".join("%02d" % p["part"] for p in T["parts"])
SHARE = "**Your share.** The record is read by fresh readers, each with a small share. You are %s, with part %s: %d hard decisions%s. Do not open any other part.\n\n" % (K, PL, n_dec, " and %d others" % len(T["sample"]) if T["sample"] else "")
LAST_STEP = "" if not T["last_part"] else """
**After the last part: the list and the words.** Read `Q_last.md` whole.
1. Its first section shows the %d passages that are not on the list of hard decisions, with the kinds of reason the entries give for being listed. Does any of them meet one? It goes into `missing_from_list`.
2. Its second section shows %d words that RP and SBLGNT parse differently, each with an answer on whether the boundary rests on it. Look at the verse. Is the answer right, and is its reason true of this passage?
""" % (len(T["not_listed"]), T["words"])
LAST_FILE = "" if not T["last_part"] else """
And one more, `{{OUT}}\\L.json`:

```
{"reviewer_model": "{{MODEL}}", "words": [{"n": 1, "verdict": "true", "why": "<what shows it; for false, which part is wrong and what should stand>"}],
 "missing_from_list": [{"decision_id": "...", "why": "<which kind of reason it meets>", "record": "<whose words>"}]}
```
"""
order = ["Q_marks.md"] + [f for p in T["parts"] for f in p["files"]] + (["Q_last.md"] if T["last_part"] else [])
assert sorted(order) == sorted(T["files"]), "REFUSED: the todo's files and its parts disagree"
PINS = [(TODO, "READ whole, FIRST", "your parts, their passages and the digests of your files")] + \
       [("%s/%s" % (PK, f), "READ whole, in this order", "Q_marks.md first; then each part's reasons file before its records file" if f == "Q_marks.md" else "the last part" if f == "Q_last.md" else "part %s" % f[1:3]) for f in order] + \
       [(LOOKUP, "RUN in place, with the words folder as the brief shows it; do not open it as text, and never open a word extract itself", "the word lookup: every word of a verse, or every verse of Acts where a word stands, in both editions"),
        (ASM, "RUN after each file you save, with --so-far, and once at the end without it, as THE CHECK and FINISH say; do not edit", "it checks your answer files and writes your report")] + common(grant, rng)


def build(dry):
    rows, uses = ["| File | sha256 |", "|---|---|"], ["", "How each pinned file is used:", ""]
    for rel, use, why in PINS:
        b = (SP / rel).read_bytes()
        if b"\r" in b: raise SystemExit("REFUSED: %s holds CR bytes" % rel)
        rows.append("| `SP\\%s` | `%s` |" % (rel.replace("/", "\\"), sha(b))); uses.append("- `SP\\%s`: %s; %s." % (rel.replace("/", "\\"), use, why))
    body = (HERE / TEMPLATE).read_text(encoding="utf-8")
    fill = {"{{SHARE}}": SHARE, "{{LAST_STEP}}": LAST_STEP, "{{LAST_FILE}}": LAST_FILE, "{{N_PARTS}}": "one part" if len(T["parts"]) == 1 else "%d parts" % len(T["parts"]), "{{FIRST}}": "%02d" % p1, "{{FIRST_N}}": str(p1), "{{PART_LIST}}": PL, "{{G_LIST}}": ", ".join("`G%02d.json`" % p["part"] for p in T["parts"]), "{{E_LIST}}": ", ".join("`E%02d.json`" % p["part"] for p in T["parts"]),
            "{{SAMPLE}}": ", ".join("`%s`" % k for k in T["sample"]) or "none in your parts", "{{TODO}}": str(SP / TODO), "{{PACKET}}": str(SP / PK), "{{CALLS}}": str(35 + 3 * len(T["ids"])),
            "{{N_ROWS}}": str(len(D["entries"]) + len(T["not_listed"])), "{{LANE}}": K, "{{MODEL}}": MODEL, "{{ATTEMPT}}": attempt, "{{EXECUTION}}": attempt + "#e%d" % EX,
            "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out, "{{OUT}}": str(out), "{{SP}}": str(SP), "{{PINS}}": "\n".join(rows + uses), "{{WORDS}}": str(WORDS)}
    for k, v in fill.items():
        if k not in body: raise SystemExit("REFUSED: the template has no %s" % k)
        body = body.replace(k, v)
    if "{{" in body or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: unfilled placeholders, or not one LANE-MODEL line")
    # The campaign launch check refuses a brief whose EFFICIENCY-OUT line does not name this lane's exact OUT. The dry run can't run that check (it reads the brief
    # in place), so the rule is checked here too: K1's first build (2026-12-22) lacked the line and was refused at the real build.
    if body.count("EFFICIENCY-OUT: %s\n" % out) != 1: raise SystemExit("REFUSED: the brief must hold one EFFICIENCY-OUT line naming %s" % out)
    # 2026-12-29: the first dry run of v4 still told the reader to run the v1 assembler, which writes another model's name; the pin table alone did not show it.
    ran = set(re.findall(r"python -B SP(\\[\w\\.]+\.py)", body)); pinned = {"\\" + p[0].replace("/", "\\") for p in PINS}
    if not ran or ran - pinned: raise SystemExit("REFUSED: the brief runs a program it does not pin: %s" % (sorted(ran - pinned) or "none named"))
    m2 = B.OTHER_BOOK.search(body)
    if m2: raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % m2.group(0))
    data = body.encode("utf-8"); brief, mfile = REV / ("BRIEF_%s%s.md" % (lane, TAG)), REV / ("launch_message_%s%s.txt" % (lane, TAG))
    msg = MESSAGE.format(work=WORK, authority=authority, brief=str(brief), sha=sha(data), efficiency=eff, out=str(out))
    old = "Then read the brief whole and execute it."
    if msg.count(old) != 1: raise SystemExit("REFUSED: the message does not hold the reading line once")
    msg = msg.replace(old, "Then read the brief whole and execute it. Open it with the Read tool in one call, in the same reply as the digest command: the shell cuts its output at about 7,000 characters.")
    res = {"reader": K, "lane": lane + TAG, "out": str(out), "brief_sha256": sha(data), "brief_lines": body.count("\n"), "pins": len(PINS), "packet_characters": T["characters"], "message_sha256": sha(msg.encode("utf-8"))}
    if dry:
        if "--show" in sys.argv:
            d = Path(sys.argv[sys.argv.index("--show") + 1]); (d / brief.name).write_bytes(data); (d / mfile.name).write_bytes(msg.encode("utf-8"))
        return res
    for t in (brief, mfile):
        v = B.run("campaign/_inflight_pin_guard.py", "--book", "Acts", "--target", "Acts/review/" + t.name)
        if v.get("verdict") != "CLEAR": raise SystemExit("REFUSED: pin guard %s" % json.dumps(v)[:300])
    write_once(brief, data); write_once(mfile, msg.encode("utf-8"))
    res["pin_check"] = B.run("campaign/_brief_pin_check.py", "--brief", str(brief)).get("verdict")
    res["launch_check"] = B.run("campaign/_launch_message_check.py", "--book", "Acts", "--message", str(mfile), "--lane-model", MODEL).get("verdict")
    return res


r = build("--dry-run" in sys.argv); print(json.dumps(r)); sys.exit(0 if "--dry-run" in sys.argv or (r["pin_check"], r["launch_check"]) == ("MATCH", "MATCH") else 1)
