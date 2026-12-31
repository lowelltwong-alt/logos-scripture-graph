"""Finish Acts' disputes record after gen_disputes_acts.py merge, per the coordinating session's rulings of 2026-12-22. Run from sp_durable.
  merge_finish_acts.py overlay S1.json S1_E2.json SPEC.json OUT.json
      apply SW1's follow-up fields onto its share; refuses a field outside the follow-up's allowance (008: still_open, story; the others:
      still_open), or an id outside SPEC (story_packets/SW1_e2_ids.json). by/date are kept from the follow-up.
  merge_finish_acts.py finish MERGED.json OUT.json --unavailable ID,ID,... [--cut ID=MARKER ...]
      D: end_review_items [{item, words, file, sha256}] on every entry a routed item names (fable_end_review/routed_items*.jsonl, no .pre_);
      E: would_change_it set to UNAVAILABLE for the listed ids, each refused if already UNAVAILABLE;
      --cut: would_change_it kept up to MARKER (present exactly once), closed with a full stop;
      F: the exact token medium_low becomes medium-low in story text only, each touched story checked to hold it; none may remain.
      Prints a JSON report; writes OUT create-only, LF."""
import glob, hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))  # noqa: E731
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def write(out, obj):
    with open(out, "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(obj, ensure_ascii=False, indent=1) + "\n")


def overlay(s1p, e2p, specp, out):
    s1, e2, spec = J(s1p), J(e2p), J(specp); assert set(e2) == set(spec["ids"]), sorted(set(e2) ^ set(spec["ids"]))
    for k, v in e2.items():
        allowed = {"still_open", "story", "by", "date"} if k == spec["story_too"] else {"still_open", "by", "date"}
        assert set(v) <= allowed and "still_open" in v and k in s1, (k, sorted(v))
        s1[k] = dict(s1[k], **v)
    write(out, s1); print(json.dumps({"overlaid": len(e2), "entries": len(s1)}))


def finish(mp, out, unav, cuts):
    d = J(mp); E = {e["decision_id"]: e for e in d["entries"]}; rep = {"D": {}, "E": [], "cut": [], "F": {}}
    for f in sorted(x for x in glob.glob("Acts/fable_end_review/routed_items*.jsonl") if ".pre_" not in x):
        b = Path(f).read_bytes(); h = sha(b)
        for ln in b.decode("utf-8").splitlines():
            if not ln.strip(): continue
            it = json.loads(ln)
            for k in it.get("decision_ids", []):
                assert k in E, (it["id"], k)
                E[k].setdefault("end_review_items", []).append({"item": it["id"], "words": it["what"], "file": "sp_durable/" + f.replace("\\", "/"), "sha256": h})
                rep["D"][k] = rep["D"].get(k, 0) + 1
    for k in unav:
        assert E[k]["would_change_it"] != "UNAVAILABLE", ("already UNAVAILABLE", k); E[k]["would_change_it"] = "UNAVAILABLE"; rep["E"].append(k)
    for k, mk in cuts:
        assert k not in unav and E[k]["would_change_it"].count(mk) == 1, (k, mk)
        E[k]["would_change_it"] = E[k]["would_change_it"].split(mk)[0].rstrip(" ;,") + "."; rep["cut"].append(k)
    for k, e in E.items():
        n = e["story"].count("medium_low")
        if n: e["story"] = e["story"].replace("medium_low", "medium-low"); rep["F"][k] = n
    assert not any("medium_low" in e["story"] for e in E.values())
    d["finished_by"] = "Acts/decision_trail/merge_finish_acts.py (rulings of the coordinating session, 2026-12-22: D end_review_items, E UNAVAILABLE, F spelling)"
    write(out, d)
    print(json.dumps({"entries": len(E), "D_entries": len(rep["D"]), "D_items": sum(rep["D"].values()), "E": rep["E"], "cut": rep["cut"], "F_entries": len(rep["F"]), "F_tokens": sum(rep["F"].values())}))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "overlay": overlay(*a[1:5])
    else:
        unav = [x for x in a[a.index("--unavailable") + 1].split(",") if x] if "--unavailable" in a else []
        cuts = [tuple(a[i + 1].split("=", 1)) for i, x in enumerate(a) if x == "--cut"]
        finish(a[1], a[2], ["M8-Acts-" + x if not x.startswith("M8-") else x for x in unav], [("M8-Acts-" + k if not k.startswith("M8-") else k, m) for k, m in cuts])
