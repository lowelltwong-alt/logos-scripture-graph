"""Build one prose reader's brief and launch message for Acts (R13, R253; the corrected wording is read by someone who did not write the script). Made by port_v13.py from build_record_launch_acts_v7.py sha256 7d83cb6d99a0f2538d537caa68098bfde8513b62d3fe1815d8cba1ab62184b72: same gate, pins and pin guard.
usage: build_prose_launch_acts_v2.py --reader V3|V4 --packet review/record_check/prose_v2 [--execution N] [--dry-run [--show DIR]]"""
import hashlib, json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; REV = HERE.parents[1] / "review"; WL = HERE.parents[1] / "writer_lanes"; sys.path.insert(0, str(WL)); sys.dont_write_bytecode = True
import build_writer_launch as B                                                                          # noqa: E402
from build_launch import MESSAGE, write_once, sha, common, M8, worker_block                              # noqa: E402
import _launch_message_check as lmc                                                                      # noqa: E402
K = sys.argv[sys.argv.index("--reader") + 1]; assert re.fullmatch(r"V\d+", K), K
EX = int(sys.argv[sys.argv.index("--execution") + 1]) if "--execution" in sys.argv else 1; TAG = "" if EX == 1 else "_e%d" % EX
lane = "PROSE_" + K; SP = B.SP; MODEL = "claude-sonnet-5-6"; attempt = "acts_prose_%s_a1" % K; out = Path(B.SCR) / ("lane_%s%s" % (lane, TAG))
WORK = "reading the corrected wording of the saved record of why each candidate passage of the book was divided as it was"
PK = "Acts/" + sys.argv[sys.argv.index("--packet") + 1]; TODO = "%s/todo_%s.json" % (PK, K); TEMPLATE = "BRIEF_PROSE_ACTS.v2.template.md"; ASM = "Acts/fix_pass/tools/assemble_prose_check_acts.py"
grant = lmc.AUTHORITY["Acts"][0]; rng = lmc.ledger_range(M8, grant)
if rng is None: raise SystemExit("REFUSED: %s is absent from the ledger, or present more than once" % grant)
authority = lmc.authority_paragraph("Acts", M8, role="reader", model=MODEL); eff = worker_block(M8)
T = json.loads((SP / TODO).read_text(encoding="utf-8")); D = json.loads((SP / "Acts/disputes.json").read_text(encoding="utf-8"))
assert T["reader"] == K and T["rows_sha256"] == D["rows_sha256"] and T["disputes_sha256"] == sha((SP / "Acts/disputes.json").read_bytes()), "REFUSED: the packet is not made on the record in force"
N_ALL = sum(len(q["ids"]) for f in sorted((SP / PK).glob("todo_V*.json")) for q in json.loads(f.read_text(encoding="utf-8"))["parts"])
for f, h in T["files"].items():
    if sha((SP / PK / f).read_bytes()) != h: raise SystemExit("REFUSED: %s is not at its packet digest" % f)
n_p = sum(len(q["ids"]) for q in T["parts"]); n_c = sum(sum(q["changed"].values()) for q in T["parts"])
SHARE = "**Your share.** The passages with corrected wording are shared among several readers. You are %s, with %d passages and %d changed texts in %d files. Do not open another reader's files.\n\n" % (K, n_p, n_c, len(T["parts"]))
order = [q["file"] for q in T["parts"]]; assert sorted(order) == sorted(T["files"]), "REFUSED: the todo's files and its parts disagree"
PINS = [(TODO, "READ whole, FIRST", "your files, their passages and the number of changed texts in each")] + [("%s/%s" % (PK, f), "READ whole, with the Read tool", "file %d of %d; its answer file is A%d.json" % (n, len(order), n)) for n, f in enumerate(order, 1)] + \
       [(ASM, "RUN after you save answer files, with --so-far, and once at the end without it, as THE CHECK and FINISH say; do not edit", "it checks your answer files and writes your report")] + common(grant, rng)


def build(dry):
    rows, uses = ["| File | sha256 |", "|---|---|"], ["", "How each pinned file is used:", ""]
    for rel, use, why in PINS:
        b = (SP / rel).read_bytes()
        if b"\r" in b: raise SystemExit("REFUSED: %s holds CR bytes" % rel)
        rows.append("| `SP\\%s` | `%s` |" % (rel.replace("/", "\\"), sha(b))); uses.append("- `SP\\%s`: %s; %s." % (rel.replace("/", "\\"), use, why))
    body = (HERE / TEMPLATE).read_text(encoding="utf-8")
    fill = {"{{SHARE}}": SHARE, "{{A_LIST}}": ", ".join("`A%d.json` for `%s`" % (n, f) for n, f in enumerate(order, 1)), "{{TODO}}": str(SP / TODO), "{{PACKET}}": str(SP / PK), "{{CALLS}}": "15", "{{N_ROWS}}": "154", "{{READER}}": K, "{{MODEL}}": MODEL, "{{ATTEMPT}}": attempt,
            "{{EXECUTION}}": attempt + "#e%d" % EX, "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out, "{{OUT}}": str(out), "{{SP}}": str(SP), "{{PINS}}": "\n".join(rows + uses)}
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
