"""T4F2 runs: install OUT's selfcheck into the mirror, build the broken copies, run the selfcheck, record in report.json.
Usage: runs.py TOOL_CALLS_USED NEXT_CURSOR RUN [RUN ...]; RUN is full | art | B1 | B2 | B3 | B4. Never --absent-ok."""
import hashlib, json, os, subprocess, sys

sys.stdout.reconfigure(encoding="utf-8")
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4F2"
TOOLS = os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts", "tools")
PIN_TK = "725ff6ac99b8fa0db6d909b7464c84fc1aa9ae3ccd4f28845abdcda8f288b3e0"
INSERT_AT = "  the bytes, with the signs.\n"       # a prose paragraph in "Encoding + skeleton notes"
BROKEN = {
    "B1": ("census line number 126 changed to 127", "census assertion",
           "`_test_ngram7_mask.py` (lines 23, 105, 126)", "`_test_ngram7_mask.py` (lines 23, 105, 127)"),
    "B2": ("199 changed to 198 in the apostrophe clause", "apostrophe assertion",
           "Apostrophes are U+2019 (199 of them;", "Apostrophes are U+2019 (198 of them;"),
    "B3": ("sentence 'Romans prints 433 verses.' added to a prose paragraph", "TOOLKIT.md floor",
           INSERT_AT, "  the bytes, with the signs. Romans prints 433 verses.\n"),
    "B4": ("census-shaped clause `sweep.py` (lines 433) added outside the census sentence", "TOOLKIT.md floor",
           INSERT_AT, "  the bytes, with the signs. `sweep.py` (lines 433)\n"),
}
TARGET = {
    "census assertion": "TOOLKIT.md's write-call census equals this file's re-derivation (the generator's WRITE_RX"
                        " over its tool list, line by line)",
    "apostrophe assertion": "TOOLKIT.md's apostrophe clause equals the re-count of Acts_web_clean.txt",
    "TOOLKIT.md floor": "TOOLKIT.md carries no predecessor-only number of three or more digits (E-65 floor)",
}


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    used, cursor, runs = int(sys.argv[1]), sys.argv[2], sys.argv[3:]
    sc = open(os.path.join(OUT, "_toolkit_selfcheck.py"), "rb").read()
    assert b"\r" not in sc, "CR in selfcheck"
    with open(os.path.join(TOOLS, "_toolkit_selfcheck.py"), "wb") as f:
        f.write(sc)
    tk_path = os.path.join(TOOLS, "TOOLKIT.md")
    tkb = open(tk_path, "rb").read()
    assert hashlib.sha256(tkb).hexdigest() == PIN_TK, "mirror TOOLKIT.md drifted"
    tk = tkb.decode("utf-8")
    rep = json.load(open(os.path.join(OUT, "report.json"), encoding="utf-8"))
    for r in runs:
        cmd = [sys.executable, "-B", "_toolkit_selfcheck.py"]
        if r == "art":
            cmd.append("--artifacts-only")
        if r in BROKEN:
            what, target, old, new = BROKEN[r]
            assert tk.count(old) == 1, (r, "anchor not unique")
            bdir = os.path.join(OUT, "broken", r)
            os.makedirs(bdir, exist_ok=True)
            bp = os.path.join(bdir, "TOOLKIT.md")
            with open(bp, "w", encoding="utf-8", newline="\n") as f:
                f.write(tk.replace(old, new, 1))
            cmd += ["--toolkit", bp]
        p = subprocess.run(cmd, cwd=TOOLS, capture_output=True, text=True, encoding="utf-8",
                           env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
        try:
            o = json.loads(p.stdout)
        except ValueError:
            print(r, "rc", p.returncode, "NO JSON", p.stdout[-600:], p.stderr[-1500:])
            continue
        row = {"run": r, "mode": "artifacts_only" if r == "art" else "full", "exit": p.returncode,
               "checks": o["checks"], "passed": o["passed"], "failed": o["failed"], "verdict": o["verdict"],
               "declared_unread": o["declared_unread"], "e65_exempt_unverified": o["e65_exempt_unverified"],
               "e65_sources_read": len(o["e65_sources_read"]), "toolkit": o["toolkit"]}
        if r in BROKEN:
            what, target, old, new = BROKEN[r]
            row.update(change=what, target_check=TARGET[target], toolkit_sha256=sha(row["toolkit"]),
                       fails_only_on_target=o["failed"] == [TARGET[target]])
            rep["broken_copies"] = [x for x in rep["broken_copies"] if x["run"] != r] + [row]
        else:
            rep["selfcheck_runs"].append(row)
        print(json.dumps({k: row[k] for k in row if k not in ("toolkit",)}, ensure_ascii=False))
    rep["tool_calls_used"], rep["next_cursor"] = used, cursor
    # only files this lane has written by now (no existence probe): final_message.md is written before the last call
    outs = ["_toolkit_selfcheck.py"] + ["broken/%s/TOOLKIT.md" % x["run"] for x in rep["broken_copies"]]
    if cursor == "done":
        outs.append("final_message.md")
    rep["sha256"] = {}
    for n in outs:
        rep["sha256"][n] = sha(os.path.join(OUT, *n.split("/")))
    rep["sha256"]["mirror/M8/sp_durable/Acts/tools/_toolkit_selfcheck.py"] = sha(os.path.join(TOOLS, "_toolkit_selfcheck.py"))
    rep["sha256_note"] = "report.json cannot carry its own digest"
    with open(os.path.join(OUT, "report.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
