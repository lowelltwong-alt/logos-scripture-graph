"""Lane A2 reader: prints a line range of one named file, or a JSON sub-value.
Usage:
  python -B rd.py lines PATH START END
  python -B rd.py json PATH KEYPATH [MAXCHARS]   (KEYPATH dot-separated; '' = top-level keys)
Reads only the exact path given; writes nothing.
"""
import json
import sys


def main():
    mode, path = sys.argv[1], sys.argv[2]
    if mode == "lines":
        a, b = int(sys.argv[3]), int(sys.argv[4])
        with open(path, "rb") as f:
            lines = f.read().decode("utf-8").split("\n")
        for i in range(a, min(b, len(lines)) + 1):
            sys.stdout.write("%d\t%s\n" % (i, lines[i - 1]))
        sys.stdout.write("[total lines %d]\n" % len(lines))
    elif mode == "json":
        with open(path, "rb") as f:
            obj = json.loads(f.read().decode("utf-8"))
        kp = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != "-" else ""
        mx = int(sys.argv[4]) if len(sys.argv) > 4 else 6000
        cur = obj
        if kp:
            for k in kp.split("."):
                if isinstance(cur, list):
                    cur = cur[int(k)]
                else:
                    cur = cur[k]
        if isinstance(cur, dict) and not kp:
            for k, v in cur.items():
                s = json.dumps(v, ensure_ascii=False)
                sys.stdout.write("%s: %s %d\n" % (k, type(v).__name__, len(s)))
        else:
            s = json.dumps(cur, ensure_ascii=False, indent=1)
            sys.stdout.write(s[:mx] + ("\n[truncated %d]\n" % len(s) if len(s) > mx else "\n"))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
