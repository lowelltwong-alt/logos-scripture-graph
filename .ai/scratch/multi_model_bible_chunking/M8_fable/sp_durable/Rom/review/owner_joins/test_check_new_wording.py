"""Plant one fault at a time in the new wording; the check must fail on each."""
import subprocess, sys, tempfile; from pathlib import Path
SP, DR = Path(sys.argv[1]), Path(sys.argv[2]); chk = Path(__file__).with_name("check_new_wording.py"); t = DR.read_text(encoding="utf-8")
F = [("graft stem at 11:17, 11:19, 11:23 and 11:24", "graft stem at 11:17, 11:20, 11:23 and 11:24"), ("Ἴδε οὖν χρηστότητα", "Ἴδε οὖν χρηστότης"), ("olive word at 11:17 and 11:24 only", "olive word at 11:17, 11:20 and 11:24 only"),
 ("vessel stem 9:21, 9:22, 9:23", "vessel stem 9:20, 9:22, 9:23"), ("(book_strategy_Rom.md section 5) (EXTRACTED), so C10", "(book_strategy_Rom.md section 9) (EXTRACTED), so C10"), ("the calling stem runs 9:24, 9:25 and 9:26", "the calling stem runs 9:23, 9:25 and 9:26"),
 ("rival 9:33/10:1 recorded", "rival 9:32/10:1 recorded"), ("Ἠσαΐας δὲ κράζει", "Ἠσαΐας δὲ λέγει"), ("The branch", "The branch"), ("the branch noun stops at 11:21", "the branch noun stops at 11:20"), ("esaias_legei_krazei at 9:27", "kathos_gegraptai at 9:27"), ("In the catena:", "In the catena of 9:41:")]
miss = 0
with tempfile.TemporaryDirectory() as d:
    for a, b in F:
        if a == b: continue
        assert t.count(a) >= 1, a
        x = Path(d) / "x.jsonl"; x.write_bytes(t.replace(a, b).encode("utf-8"))
        r = subprocess.run([sys.executable, "-B", str(chk), str(SP), str(x), str(Path(d) / "o.json")], capture_output=True, stdin=subprocess.DEVNULL, cwd=str(DR.parent), env={**__import__("os").environ, "OWNER_WORDS": str(DR.parent / "owner_words_2026-12-22.md")})
        got = r.returncode == 1 and b"clean" in r.stdout; miss += not got; print("caught" if got else "MISSED", "|", b[:70])
sys.exit(bool(miss))
