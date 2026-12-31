"""K1 helper: pinned digest check, bounded range reader, bounded line search. Read-only on pinned files."""
import hashlib, os, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
PINS = [
    (r"Acts\tools\TOOLKIT.md", "725ff6ac99b8fa0db6d909b7464c84fc1aa9ae3ccd4f28845abdcda8f288b3e0"),
    (r"Acts\Acts_rp.txt", "ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82"),
    (r"Acts\Acts_sbl.txt", "8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528"),
    (r"Acts\Acts_web_clean.txt", "d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d"),
    (r"Acts\pmarks_Acts.json", "17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3"),
    (r"Acts\web_greek_offset_map.json", "cc2607465e9e523955efee13fa553971f10de4243b906ed52fe32199dbfb7d57"),
    (r"Acts\verse_inventory.json", "5c62c3a6e173893ffd80f24971c292e857f20bbbb89a6945887aecac976d3440"),
    (r"Acts\web_greek_verse_check.json", "60936de05e7c3aa46191f787044208ee547a873dda78770746eb0e239453cc2a"),
    (r"Acts\Acts_web.usfm", "dd2c9cab2078ad801d2d4834138c10ed333838dee0172da511e99d4c9fd65e68"),
    (r"Acts\acts_stage_report.json", "cc1b45afb7cebcf254c59424fb27ea9c8b431b9570bff4e24657e860dbda9154"),
    (r"Acts\acts_device_inventory.json", "ec3f0a6bc749edc2e74d19c2e2e1c66a56080587050d7cc586735ebe240cd852"),
    (r"Acts\book_strategy_Acts.md", "7f3e4ea1516306e12ff614c3bb661f0ed9ec25dfdc48744fe673745b031c8007"),
    (r"Acts\strategy_plan_Acts.json", "fadb7d3f04d8fe0b4294bc5da0c32d7609d3a09143599e369b7a65212b122ddd"),
    (r"Acts\_validate_strategy_acts.py", "874f3ee8b7104c7978ed8ecbf61a77b23413219565cb120e115abcf2749c9c5d"),
    (r"Acts\tools\acts_lib.py", "d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c"),
    (r"..\greek_substrate\tools\greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
    (r"campaign\grader_models.v1.json", "cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d"),
    (r"campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
    (r"..\ERROR_PATTERN_LEDGER.v1.md", "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
]


def p(rel):
    return os.path.normpath(os.path.join(SP, rel))


def digests():
    bad = 0
    for rel, want in PINS:
        with open(p(rel), "rb") as f:
            b = f.read()
        got = hashlib.sha256(b).hexdigest()
        ok = got == want
        bad += not ok
        print(("OK  " if ok else "BAD ") + rel + (" " if ok else " got=" + got + " want=" + want)
              + " bytes=%d crlf=%d" % (len(b), b.count(b"\r\n")))
    print("mismatches", bad)


def show(rel, a, b):
    a, b = int(a), int(b)
    assert b - a < 120
    with open(p(rel), encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            if a <= i <= b:
                print("%d|%s" % (i, line.rstrip("\n")[:1500]))
            if i > b:
                break


def grep(rel, pat, maxn=60):
    rx = re.compile(pat)
    n = 0
    with open(p(rel), encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            if rx.search(line):
                n += 1
                if n <= int(maxn):
                    print("%d|%s" % (i, line.rstrip("\n")[:220]))
    print("matches", n)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "digests":
        digests()
    elif cmd == "show":
        show(*sys.argv[2:5])
    elif cmd == "grep":
        grep(*sys.argv[2:])
    elif cmd == "tail":
        with open(p(sys.argv[2]), encoding="utf-8") as f:
            ls = f.read().split("\n")
        for spec in sys.argv[3:]:
            ln, frm = (int(x) for x in spec.split(":"))
            print("%d[%d:]|%s" % (ln, frm, ls[ln - 1][frm:frm + 1600]))
    elif cmd == "nlines":
        with open(p(sys.argv[2]), "rb") as f:
            print(f.read().count(b"\n"))
