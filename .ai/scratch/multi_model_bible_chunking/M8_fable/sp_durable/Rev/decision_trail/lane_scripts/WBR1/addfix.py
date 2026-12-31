"""Add a fix to findings that have none: old = the finding's own text, new = text + suffix (or a full new).

usage: python -B addfix.py <patch.json> <work dir>
patch: {"E01": {"R1-01": {"suffix": "..."} | {"new": "..."}}}
Writes the spec files back as LF bytes.
"""
import json
import sys


def main():
    patch = json.load(open(sys.argv[1], encoding="utf-8"))
    work = sys.argv[2].rstrip("/\\")
    for name, items in patch.items():
        path = work + "/" + name + "_spec.json"
        spec = json.load(open(path, encoding="utf-8"))
        done = 0
        for f in spec["findings"]:
            p = items.get(f["id"])
            if p is None:
                continue
            if f["fixes"]:
                print("SKIP has fixes", f["id"])
                continue
            new = p["new"] if "new" in p else f["text"] + p["suffix"]
            f["fixes"] = [{"old": f["text"], "new": new}]
            done += 1
            print(name, f["id"], f["where"], "|", f["text"][:110])
        if done != len(items):
            print("MISSING in", name, done, len(items))
        data = json.dumps(spec, ensure_ascii=False, indent=1) + "\n"
        with open(path, "wb") as h:
            h.write(data.encode("utf-8"))


main()
