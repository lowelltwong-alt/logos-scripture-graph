"""The shared launch check plus ONE role, "record_check", for claude-sonnet-5-5 only, in the five OW-49 books (ruling R10 of the coordinating
session, 2026-12-14). The shared files stay as they are until Romans closes; then the role moves into them, and this wrapper REFUSES to run.
It changes nothing else: every other role, model, book and message gets the shared check's own answer (--selftest shows it).
The other lean books copy it as it is into <Book>/tools/; the book is a parameter.
Hebrews' own lane K1 was launched with the first version (Heb/p0_scripts/launch_check_lean.py, b66633a5502c), whose sentence did not yet name the two readers and the confirm pass.
usage: launch_check_lean.py --book B --message FILE [--lane-model M]         the launch-message check (as campaign/_launch_message_check.py)
       launch_check_lean.py --gate --book B --message FILE                   the LAST command before the Agent call (as 1Cor/review/tools/prelaunch_gate.py)
       launch_check_lean.py --selftest"""
import importlib.util, sys
from pathlib import Path
sys.dont_write_bytecode = True
ROLE, MODEL = "record_check", "claude-sonnet-5-5"; SP = Path(__file__).resolve().parents[2]; SHARED = SP / "campaign/_launch_message_check.py"; GATE = SP / "1Cor/review/tools/prelaunch_gate.py"
SENTENCE = ("This lane (role: {role}) runs on {model} under OW-49 (the same ledger, lines {lines}; read that range only), which puts Hebrews, Matthew, Acts, Mark and Luke on "
            "LEAN_BOOK_PROCESS.v1.md. It is not one of OW-49's two blind readers and not the confirm pass. It is the fresh reader that the owner's decision-trail rule of 2026-12-14 asks for in "
            "every book: it checks the saved record of the decisions, not the rows as a whole. The owner named no model for it; the coordinating session chose this one (its ruling R10), and the owner can overrule that.")
def load():
    s = importlib.util.spec_from_file_location("_launch_message_check", SHARED); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    if ROLE in m.ROLE_MODELS: raise SystemExit("REFUSED: the shared check knows the role %s now; use it, not this wrapper" % ROLE)
    shared = m.lane_sentence
    def lane_sentence(book, role, model, m8=None):
        if role != ROLE: return shared(book, role, model, m8)
        if model != MODEL: raise SystemExit("REFUSED: role %s may not run on %s; allowed: %s" % (ROLE, model, MODEL))
        if book not in m.OW49_BOOKS: raise SystemExit("REFUSED: %s is not an OW-49 book; %s has no grant there for role %s" % (book, model, role))
        rng = m.ledger_range(Path(m8) if m8 else m.SP.parent, "OW-49")
        if rng is None: raise SystemExit("REFUSED: the ledger has no single '## OWNER DIRECTIVE OW-49 (' entry")
        return SENTENCE.format(role=role, model=model, lines="%d-%d" % rng)
    m.lane_sentence = lane_sentence; m.shared_lane_sentence = shared; return m
def gate(argv):
    """Run the shared gate's own text with the one path to the launch check changed to this file."""
    old = 'str(SP / "campaign" / "_launch_message_check.py")'; src = GATE.read_text(encoding="utf-8")
    if src.count(old) != 1: raise SystemExit("GATE: REFUSED - the shared gate has changed: its call of the launch check stands %d times" % src.count(old))
    sys.argv = [str(GATE)] + argv; exec(compile(src.replace(old, repr(str(Path(__file__).resolve()))), str(GATE), "exec"), {"__name__": "__main__", "__file__": str(GATE)})
def selftest():
    import contextlib, hashlib, io, tempfile
    m, n, bad = load(), 0, []
    plain = importlib.util.module_from_spec(importlib.util.spec_from_file_location("plain", SHARED)); plain.__spec__.loader.exec_module(plain)
    def t(name, ok):
        nonlocal n; n += 1
        if not ok: bad.append(name)
    def said(f, *a):
        try: return f(*a)
        except SystemExit as e: return "EXIT " + str(e)
    models = (m.OPUS, m.FABLE, m.SONNET, "claude-haiku-5-5", None)
    for b in sorted(m.OW49_BOOKS) + ["Rom", "Rev", "Gal"]:
        for r in sorted(m.ROLE_MODELS) + ["boss", "record check", "", None]:
            for x in models: t("same answer as the shared check: %s %s %s" % (b, r, x), said(m.lane_sentence, b, r, x) == said(plain.lane_sentence, b, r, x))
        for x in models:
            s = said(m.lane_sentence, b, ROLE, x); t("%s %s %s" % (b, ROLE, x), s.startswith("This lane (role: record_check)") if b in m.OW49_BOOKS and x == MODEL else s.startswith("EXIT REFUSED"))
            t("the shared check alone refuses %s %s %s" % (b, ROLE, x), said(plain.lane_sentence, b, ROLE, x).startswith("EXIT REFUSED"))
    with tempfile.TemporaryDirectory() as td:
        m8 = Path(td) / "M8_fable"; sp = m8 / "sp_durable"; sp.mkdir(parents=True); (sp / "In.txt").write_bytes(b"input\n"); h = hashlib.sha256(b"input\n").hexdigest()
        (m8 / m.LEDGER_NAME).write_text("## OWNER DIRECTIVE OW-49 (x) - y\n\na\n\n## E-3 (x)\n\nd\n", encoding="utf-8")
        def msg(role=ROLE, model=MODEL, lane=MODEL, edit=lambda s: s):
            b = sp / ("L_%s.md" % lane); b.write_bytes(("LANE-MODEL: %s\n| `SP\\In.txt` | `%s` |\n" % (lane, h)).encode())
            return "\n".join(s for _, s in m.COMMON + m.OW36) + "\n" + edit(m.lane_sentence("Heb", role, model, m8)) + "\nBRIEF: %s sha256 %s\n" % (b, hashlib.sha256(b.read_bytes()).hexdigest())
        good = msg()
        t("a full record_check message", not m.check(sp, "Heb", good)); t("the shared check refuses that message", bool(plain.check(sp, "Heb", good))); t("launched on Fable", bool(m.check(sp, "Heb", good, m.FABLE))); t("launched on Opus", bool(m.check(sp, "Heb", good, m.OPUS)))
        t("the brief of another model's lane", bool(m.check(sp, "Heb", msg(lane=m.OPUS)))); t("the sentence altered", bool(m.check(sp, "Heb", msg(edit=lambda s: s.replace("not the rows as a whole", "and the rows as a whole")))))
        t("the note on who chose the model left out", bool(m.check(sp, "Heb", msg(edit=lambda s: s.split(" The owner named no model")[0])))); t("confirm renamed by hand", bool(m.check(sp, "Heb", msg("confirm", MODEL, edit=lambda s: s.replace("role: confirm", "role: record_check")))))
        t("the line range altered", bool(m.check(sp, "Heb", msg(edit=lambda s: s.replace("lines 1-3", "lines 1-4"))))); t("a second model named", bool(m.check(sp, "Heb", good + "\nThe rows are from %s." % m.OPUS))); t("a confirm message still passes", not m.check(sp, "Heb", msg("confirm", MODEL)))
        for name, s in m.COMMON + m.OW36: t("without " + name, bool(m.check(sp, "Heb", good.replace(s, ""))))
    out = io.StringIO()
    with contextlib.redirect_stdout(out): rc = m.selftest()
    t("the shared check's own selftest, run through the wrapper: " + out.getvalue().strip()[-200:], not rc)
    print("CHECKS %d FAILED %d" % (n, len(bad)), bad[:8], "| shared selftest:", out.getvalue().strip()[-120:]); return 1 if bad else 0
if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: raise SystemExit(selftest())
    if "--gate" in sys.argv: gate([x for x in sys.argv[1:] if x != "--gate"])
    else: raise SystemExit(load().main())
