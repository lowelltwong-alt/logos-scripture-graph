"""Install Acts' word layer into SP/Acts/lexical/ after its three blind checks (filed in Acts/phase0_landed). Model:
Matt/p0_scripts/install_lexical_matt.v2.py. Differences: the verified products of the LX2 lane are copied instead of being
built again (the disk is nearly full); the whole result string is compared, because PASS_WITH_DECLARED_GAP exits 0 (LX1 N2);
LX2's verdict is not_fit, so this refuses unless a saved ruling accepts exactly the defects it lists.
Guard for all seven live books, all checks, then create-only writes, in one process.
usage: install_lexical_acts.py --products DIR --ruling SP_RELATIVE_FILE --accept LX2-D1 --accept LX2-D2 --workdir NEW_DIR [--dry]"""
import argparse, hashlib, json, os, shutil, subprocess, sys
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
A, DEST = SP / "Acts", SP / "Acts" / "lexical"
CAND, REC = A / "lexical_port" / "lexical_layer.py", A / "lexical_port" / "PORT_RECORD.v2.json"
BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]
DECL = ["COND-K", "N-ASM-S"]
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def die(m): sys.exit("install_lexical_acts: REFUSED: %s" % m)


def run(args, cwd=None):
    return subprocess.run([sys.executable, "-I", "-X", "utf8", "-B", *map(str, args)], capture_output=True, text=True, encoding="utf-8",
                          cwd=cwd, env=dict(os.environ, PYTHONUTF8="1"))


def put(p, b):
    with open(p, "xb") as fh: fh.write(b)
    if sha(p.read_bytes()) != sha(b): die("post-write digest differs at %s" % p)


ap = argparse.ArgumentParser()
for k in ("--products", "--ruling", "--workdir"): ap.add_argument(k, required=True)
ap.add_argument("--accept", action="append", default=[]); ap.add_argument("--dry", action="store_true")
a = ap.parse_args()
for t in ("Acts/lexical_port/lexical_layer.py", "Acts/lexical_port/PORT_RECORD.v2.json", "Acts/lexical_port"):
    for b in BOOKS:   # the destination does not exist yet, so nothing can pin it; the guard covers what is read
        try: v = json.loads(run([SP / "campaign/_inflight_pin_guard.py", "--book", b, "--target", t], cwd=str(SP)).stdout).get("verdict")
        except ValueError: v = None
        if v != "CLEAR": die("pin guard %s on %s reads %r" % (b, t, v))
port, cand = json.loads(REC.read_text(encoding="utf-8")), CAND.read_bytes()
if sha(cand) != port["candidate"]["sha256"]: die("the candidate is not the port record's")
lanes = {}
for L, f in (("LX1", "lexical_copy_review_lx1.json"), ("LX2", "lexical_copy_review_lx2.json"), ("LX3", "lexical_codes_review_lx3.json")):
    p = A / "phase0_landed" / L / f
    man = {m["file"]: m for m in map(json.loads, (p.parent / "MANIFEST.v1.jsonl").read_text(encoding="utf-8").splitlines())}
    if sha(p.read_bytes()) != man[f]["sha256"]: die("%s's review is not the filed one" % L)
    r = json.loads(p.read_text(encoding="utf-8")); ids = [d["id"] for d in r["defects"]]
    lanes[L] = {"review": p.relative_to(SP).as_posix(), "sha256": man[f]["sha256"], "verdict": r["verdict"], "defects": ids}
    if (r["verdict"] in ("fit_to_install", "declare_confirmed")) == bool(ids): die("%s's verdict and defects disagree" % L)
    if ids and sorted(ids) != sorted(a.accept): die("%s stands at %s with %s; accepted: %s" % (L, r["verdict"], ids, a.accept))
if any(lanes[L]["defects"] for L in ("LX1", "LX3")): die("only LX2's defects have a ruling")
rul = SP / a.ruling
rtext = rul.read_text(encoding="utf-8")
if any(x not in rtext for x in ("normalisation.N1", "built_by", "COND-K", "N-ASM-S")): die("the ruling record does not name both sentences and both codes")
prods = {}
for n, want in port["products"].items():
    b = (Path(a.products) / n).read_bytes()
    if sha(b) != want or b"\r" in b: die("%s is not the lanes' product" % n)
    prods[n] = b
if DEST.exists() or Path(a.workdir).exists(): die("the destination or the workdir exists")
free = shutil.disk_usage(str(SP)).free
if free < 1_200_000_000: die("only %d bytes free; the declared selftest needs about 180 MB and 1 GB must stay" % free)
if a.dry: print(json.dumps({"dry": "all inputs verified", "lanes": lanes, "free": free}, indent=1)); sys.exit(0)
DEST.mkdir()
put(DEST / "lexical_layer.py", cand)
args = [DEST / "lexical_layer.py", "--selftest", "--book", "Acts", "--workdir", a.workdir]
for c in DECL: args += ["--accept-undecoded", c]
args += ["--accept-unaligned", "Acts.24.7=13"]
r = run(args)
res = json.loads((Path(a.workdir) / "selftest_result.json").read_text(encoding="utf-8"))
want = port["selftest"]["declared"]
bad = [c for c in res["checks"] if c["result"] != "PASS"]
if r.returncode or res.get("result") != want["result"] or res.get("verdict") != want["verdict"] or len(res["checks"]) != want["checks"] or bad:
    die("the declared selftest from the installed tool reads rc %d, %r, %r, %d checks, %d not PASS" % (r.returncode, res.get("result"), res.get("verdict"), len(res["checks"]), len(bad)))
man = json.loads(prods["MANIFEST.v1.json"].decode("utf-8"))
if port["products"].get("MANIFEST.v1.json") is None or "align_sha256" not in man["normalisation"]["N1"] or not man["built_by"]["attempt"].startswith("rev_"):
    die("the manifest does not hold the two sentences the ruling names")
fixes = {"schema": "m8_lexical_manifest_corrections.v1", "book": "Acts", "manifest_sha256": port["products"]["MANIFEST.v1.json"],
         "why": "the manifest is written by the tool, whose text was made for Revelation; it stays as built, and these two statements are not true for Acts",
         "see_also": "INSTALL_RECEIPT.v1.json, in this folder", "ruling": a.ruling, "found_by": "lane LX2 (LX2-D1, LX2-D2)", "corrections": [
             {"field": "normalisation.N1", "manifest_says": man["normalisation"]["N1"],
              "true_for_acts": "No alignment-check result is pinned for Acts: align_sha256 is null in its BOOKS row. The alignment was compared with no outside script. What the selftest does show is that every RP word with a Greek letter aligns except the 13 of 24:7."},
             {"field": "built_by", "manifest_says": man["built_by"],
              "true_for_acts": "Those attempts made Revelation's tool, the source. Acts' copy was made by Acts/p0_scripts/mk_port_lexical_acts.py, port_lexical_acts.py and patch_accept_unaligned_acts.py (Acts/lexical_port/PORT_RECORD.v2.json) and checked by lanes LX1, LX2 and LX3."}]}
prods["MANIFEST.CORRECTIONS.v1.json"] = (json.dumps(fixes, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
for n, b in prods.items(): put(DEST / n, b)
cnt = {n: prods[n].count(b"K_AS_LEMMA_UNNUMBERED") for n in prods if n.endswith("s.v1.jsonl")}
receipt = {
    "schema": "m8_acts_lexical_install_receipt.v1", "installed_to": "sp_durable/Acts/lexical/",
    "files": {n: {"sha256": sha((DEST / n).read_bytes()), "bytes": (DEST / n).stat().st_size} for n in ["lexical_layer.py", *prods]},
    "tool_lineage": {"source": port["source"], "port_record": "sp_durable/Acts/lexical_port/PORT_RECORD.v2.json", "port_record_sha256": sha(REC.read_bytes()),
                     "changes": "one BOOKS row for Acts, and the selftest-only option --accept-unaligned Acts.24.7=13", "departure": port["departure"]},
    "lanes": lanes,
    "manifest_sentences_untrue_for_Acts": {
        "corrections_file": "sp_durable/Acts/lexical/MANIFEST.CORRECTIONS.v1.json", "accepted_by": a.ruling, "accepted_by_sha256": sha(rul.read_bytes()),
        "normalisation.N1": "says BOOKS names a pinned alignment-check result for the book; Acts has none (align_sha256 is null). The tool compares its alignment with nothing and says so",
        "built_by": "names Revelation's attempt as the maker of this tool; that attempt made the source, and Acts' copy was made by the port record's scripts"},
    "notes": ["LX1 N1: the option does not look at only_parsed, which is empty for Acts, so nothing is hidden now.",
              "LX1 N2: PASS_WITH_DECLARED_GAP exits 0; this installer compared the whole result and verdict strings.",
              "LX1 N4: the generator scripts are Acts/p0_scripts/mk_port_lexical_acts.py, port_lexical_acts.py and patch_accept_unaligned_acts.py.",
              "LX2: 18 RP words whose parse code ends in -K print as 'Comparative'; they are words fused with 'and'. The writer brief says so.",
              "The manifest's selftest_flags field is empty for Acts; the declared flags are recorded here only."],
    "24:7": {"what": "RP prints 24:7 only in ACT24.csv; its 13 words have no lemma, number, parsing or gloss", "record": "sp_durable/Acts/decision_trail/acts_24_7_word_data.v1.md",
             "must_say_so": "the writer brief and both readers' extracts"},
    "authority": {"option": port["departure"]["authority"], "codes": "D1 is a recording rule, not a list (Revelation's ruling to Mark, REPORTED); COND-K and N-ASM-S were "
                  "confirmed by two blind lanes, LX2 and LX3, and covered by the ruling named above", "grant": "OW-48, OW-49"},
    "lens_rule": "An Abbott-Smith entry whose key is K_AS_LEMMA_UNNUMBERED has REPORTED text and an INFERRED attachment (Revelation's ruling to Mark, REPORTED).",
    "k_as_lemma_unnumbered_occurrences_MEASURED": cnt,
    "declared_selftest_from_installed_tool": {"rc": r.returncode, "result": res["result"], "verdict": res["verdict"], "checks": len(res["checks"]),
                                              "flags": want["flags"], "workdir": a.workdir},
    "products_from": {"folder": str(a.products), "why": "built by lane LX2, byte-equal over its four builds and the orchestrator's trial build; not built again"},
    "never_commit": ["acts_words.v1.jsonl", "acts_lemmas.v1.jsonl"], "never_commit_reason": "derived from lexical_substrate, which is never committed",
    "installer": "sp_durable/Acts/p0_scripts/install_lexical_acts.py"}
rb = (json.dumps(receipt, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
put(DEST / "INSTALL_RECEIPT.v1.json", rb)
print(json.dumps({"installed": {n: v["sha256"][:12] for n, v in receipt["files"].items()}, "receipt": sha(rb), "result": res["result"], "checks": len(res["checks"])}, indent=1))
