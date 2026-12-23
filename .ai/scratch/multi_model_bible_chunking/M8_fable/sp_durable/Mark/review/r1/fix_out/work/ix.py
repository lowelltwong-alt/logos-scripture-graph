"""ix.py num G0059 G3694 ... : verses of a number in each edition.   ix.py v 11:8-11:11 : each word with its number.
ix.py sk STEM ... : verses whose word skeleton contains STEM, both editions."""
import json, sys
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Mark\tools")
D = json.load(open("idx.json", encoding="utf-8"))
def refs(num, w): return ["%d:%d" % (r[1], r[2]) for r in D if r[0] == w and num in r[6]]
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "num":
        for n in a[1:]:
            lem = sorted({r[5] for r in D if n in r[6]})
            for w in ("rp", "sbl"):
                R = [r for r in D if r[0] == w and n in r[6]]
                L = ["%d:%d%s" % (r[1], r[2], "?" if r[7] else "") for r in R]
                print(n, lem if w == "rp" else "", w, len(L), " ".join(L[:60]) + (" ..." if len(L) > 60 else ""))
    elif a[0] == "v":
        for sp in a[1:]:
            s, e = (sp.split("-") + [sp])[:2]; s = tuple(map(int, s.split(":"))); e = tuple(map(int, e.split(":")))
            for w in ("rp", "sbl"):
                cur = None
                for r in D:
                    if r[0] == w and s <= (r[1], r[2]) <= e:
                        if cur != (r[1], r[2]): cur = (r[1], r[2]); print("\n%s %d:%d" % (w, *cur), end=" ")
                        print("%s[%s%s]" % (r[4], ",".join(r[6]), "?" if r[7] else ""), end=" ")
                print()
    elif a[0] == "sk":
        import mark_lib
        for s in a[1:]:
            for w in ("rp", "sbl"):
                L = ["%d:%d(%s)" % (r[1], r[2], r[4]) for r in D if r[0] == w and s in mark_lib.skeleton(r[4])]
                print(s, w, len(L), " ".join(L[:80]))
