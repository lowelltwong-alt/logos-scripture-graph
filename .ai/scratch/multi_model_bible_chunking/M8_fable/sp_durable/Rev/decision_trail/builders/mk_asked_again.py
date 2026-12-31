"""mk_asked_again.py DISPUTES OUTDIR: the one R107 question to each record reader about its own thin reasons, the message text and the digests the later answer must name.
The question is ASKED_AGAIN of check_minimum_trail.py, word for word; each entry is printed as it now stands; entry digests come from the check's own --entry-digests."""
import json, subprocess, sys, hashlib
from pathlib import Path
DISP, OUT = sys.argv[1], Path(sys.argv[2]); OUT.mkdir(exist_ok=True)
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); CHK = SP / "campaign/decision_index/check_minimum_trail.py"
sys.path.insert(0, str(CHK.parent)); import check_minimum_trail as T
assert T.ASKED_AGAIN == "With the entry as it now stands, how do you grade the reason: real, thin or false? Give your reason."
WANT = {2: ["W4-009", "W5-004", "W5-010"], 3: ["W6-003", "W7-001"], 4: ["W8-006"], 5: ["W8-012"]}
R = {json.loads(l)["decision_id"]: json.loads(l)["span"] for l in open("fr/rows_v1_final.jsonl", encoding="utf-8")}
P = json.load(open("rec/p10/papers.json", encoding="utf-8")); D = json.load(open(DISP, encoding="utf-8"))
def vo(s):
    a, _, b = s.replace("Rev.", "").partition("-"); (c1, v1), (c2, v2) = a.split("."), b.split(".")
    return "%s:%s-%s" % (c1, v1, v2) if c1 == c2 else "%s:%s-%s:%s" % (c1, v1, c2, v2)
first = {k: hashlib.sha256(Path("lane_WBR%d/record_check_R%d.json" % (k, k)).read_bytes()).hexdigest() for k in WANT}
man = {}
for k, ids in WANT.items():
    ents, files, about = [], [], []
    for u in ids:
        e = [x for x in D["entries"] if x["decision_id"] == u or R[u] in (x.get("spans") or [])]; assert len(e) == 1, (u, len(e))
        dg = subprocess.run([sys.executable, "-B", str(CHK), "--entry-digests", DISP, u, R[u]], capture_output=True, text=True, encoding="utf-8").stdout.split()[0]
        assert dg == T.entry_digest(e[0]), u
        f = [x["file"] for x in P["readers"][k - 1]["reasons"] if any(R[u] in g for g in x["passages"])]; assert len(f) == 1, (u, f)
        ents.append((u, e[0])); files.append(f[0]); about.append({"decision_id": u, "entry_sha256": dg})
    vs = [vo(R[u]) for u in ids]; one = len(ids) == 1
    names = vs[0] if one else ", ".join(vs[:-1]) + " and " + vs[-1]
    fl = sorted(set(files))
    txt = ["Record reader %d of Revelation: one question about your own grades, asked once. Your first report stays on file as you gave it." % k, "",
           "You graded the reason of %s thin. The record's %s for %s printed below as %s now stand%s. The reasons themselves are those in your reasons file%s %s, unchanged." % (
               names, "entry" if one else "entries", "it is" if one else "them are", "it" if one else "they", "s" if one else "", "" if len(fl) == 1 else "s",
               " and ".join(str(SP / "Rev/decision_trail/record_packet" / x) for x in fl)), ""]
    for (u, e), v in zip(ents, vs):
        txt += ["The entry for %s, as it now stands:" % v, json.dumps(e, ensure_ascii=False, indent=1), ""]
    txt += [T.ASKED_AGAIN, "", "Answer in your reply, one paragraph for each passage: begin with its verses, then the word real, thin or false, then your reason. You may open your reasons file%s above by %s exact path; open nothing else, run no listing or glob, and write no file." % ("" if len(fl) == 1 else "s", "its" if len(fl) == 1 else "their")]
    p = OUT / ("asked_again_R%d.txt" % k); p.write_text("\n".join(txt) + "\n", encoding="utf-8", newline="\n")
    man["R%d" % k] = {"run": "rev_record_check_r%d_a1#e1" % k, "first_report_sha256": first[k], "question": T.ASKED_AGAIN, "message_file": p.name, "message_sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "asked_about": about, "disputes_sha256": hashlib.sha256(Path(DISP).read_bytes()).hexdigest()}
    print(p.name, len(p.read_text(encoding="utf-8")), "chars |", names, "|", man["R%d" % k]["message_sha256"][:12])
json.dump(man, open(OUT / "asked_again_manifest.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
