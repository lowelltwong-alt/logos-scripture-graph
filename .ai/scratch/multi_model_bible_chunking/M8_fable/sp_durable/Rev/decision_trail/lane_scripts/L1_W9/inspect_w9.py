"""Inspection helper for lane L1 W9 (reads pinned files by exact path; writes nothing)."""
import json, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
ROWS = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W9\work\W9_rows.jsonl"


def rows():
    out = []
    with open(ROWS, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                out.append(json.loads(line))
    return out


def main():
    mode = sys.argv[1]
    if mode == "keys":
        rs = rows()
        for r in rs:
            print(r.get("decision_id"), r.get("span"), r.get("unit_type"), r.get("parent_collection"), r.get("confidence"))
            print("  ", {k: (len(v) if isinstance(v, (str, list, dict)) else v) for k, v in r.items()})
    elif mode == "row":
        rid = sys.argv[2]
        fields = sys.argv[3:] or None
        for r in rows():
            if r.get("decision_id") == rid:
                for k, v in r.items():
                    if fields and k not in fields:
                        continue
                    print("==", k, "==")
                    print(json.dumps(v, ensure_ascii=False, indent=1))
    elif mode == "rulings":
        for p, key in [(r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"),
                       (r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"),
                       (r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")]:
            with open(SP + p, encoding="utf-8") as f:
                d = json.load(f)
            print("####", p, key)
            print(json.dumps(d.get(key), ensure_ascii=False, indent=1))
    elif mode == "plan":
        with open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8") as f:
            d = json.load(f)
        print("top keys:", list(d.keys()))
        want = set(sys.argv[2:])
        def walk(o, path):
            if isinstance(o, dict):
                if any(str(o.get(k)) in want for k in ("id", "parent_id", "part_id", "part")):
                    print(path, json.dumps(o, ensure_ascii=False)[:1500])
                for k, v in o.items():
                    walk(v, path + "." + k)
            elif isinstance(o, list):
                for i, v in enumerate(o):
                    walk(v, path + "[%d]" % i)
        walk(d, "$")


if __name__ == "__main__":
    main()
