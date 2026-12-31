"""Check disputes_data.v1.jsonl and ROMANS_DISPUTES.v1.md against the files they name.

  python -B check_disputes.py --book-root <parent of the review folder> --out-root <folder that holds disputes/> [--faults]

Opens only: the three files in <out-root>/disputes (data, record, renderer module) and the files named by path in the data.
Writes <out-root>/disputes/disputes_check.v1.json. No clock, no directory scan, no network. Exit 0 when every check passes and,
with --faults, when every planted fault is caught.
"""
import argparse
import copy
import hashlib
import json
import re
import sys

import render_disputes as R

INDEX = "review/boundary_trail_index.v1.json"
ROWS = "rows_v1_final.jsonl"
PARSING = "../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl"
WITNESS = {"rp": "Rom_rp.txt", "sbl": "Rom_sbl.txt"}
SIGNS = "⸀⸁⸂⸃⸄⸅"
PUNCT = ".,;··;:!?—()[]⟦⟧" + SIGNS
PART_KEYS = [k for k, _ in R.PARTS]
SEAM_FIELDS = {"span", "boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "confidence"}
# Disputed places named by the brief, by strategy sections 5 and 7 or the plan's end-review list, by the class ruling (S6) or by the
# whole-book ruling (BQ3, BQ4). Read by this lane; the list is a judgment (INFERRED), the test against it is exact.
NAMED = ("2:5/2:6 4:15/4:16 4:16/4:17 4:17/4:18 4:21/4:22 5:11/5:12 5:14/5:15 5:17/5:18 7:6/7:7 7:12/7:13 7:20/7:21 7:25/8:1 "
         "14:23/14:24 14:26/15:1 16:15/16:16 16:19/16:20 16:20/16:21 1:15/1:16 1:25/1:26 3:8/3:9 3:31/4:1 4:3/4:4 4:25/5:1 5:21/6:1 6:23/7:1 "
         "8:17/8:18 9:5/9:6 9:29/9:30 9:33/10:1 10:4/10:5 12:2/12:3 12:13/12:14 12:16/12:17 13:10/13:11 14:12/14:13 15:6/15:7 "
         "15:21/15:22 15:29/15:30 2:16/2:17").split()
OPPOSITE = ["10:4/10:5", "12:16/12:17"]
TIER_WORDS = r"MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE|THIN"
CODES = (r"\bW\d-\d|\bW\d\b|\bL[12]\b|\bL[12]-|\bFX-|\bP?B?\d?-?W\d-\d|\bC\d+-R\d|\bC1\b|\bC10\b|\bBQ\d|\bS6\b|\bS6-|\bT-[a-z]|\bP\d\d\b|\bPB2?\b|"
         r"\bTB\b|\bBB\b|§|\bOW-|\bROM-FE")
STORY_BAD = re.compile(TIER_WORDS + "|" + CODES + r"|\blens\b|\blane\b|\bmedium_low\b")
TEXT_BAD = re.compile(CODES)
SENT = re.compile(r"(?<=[.!?])[”\")]*(?: \[\d+\])?\.?\s+(?=[A-Z\"“(Α-Ω])")
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿̀-ͯ’ʼ]*")
REF = re.compile(r"\d+:\d+")


class Book:
    """Reads named files under the book root once."""

    def __init__(self, root):
        self.root, self.raw, self.hays, self.parse = root, {}, {}, None

    def bytes(self, path):
        if path not in self.raw:
            with open(self.root + "/" + path, "rb") as f:
                self.raw[path] = f.read()
        return self.raw[path]

    def sha(self, path):
        return hashlib.sha256(self.bytes(path)).hexdigest()

    def text(self, path):
        return self.bytes(path).decode("utf-8")

    def objs(self, path):
        t = self.text(path)
        return [json.loads(x) for x in t.split("\n") if x.strip()] if path.endswith(".jsonl") else json.loads(t)

    def hay(self, path):
        if path not in self.hays:
            out = [self.text(path)]

            def walk(o):
                if isinstance(o, str):
                    out.append(o)
                elif isinstance(o, dict):
                    for v in o.values():
                        walk(v)
                elif isinstance(o, list):
                    for v in o:
                        walk(v)
            if path.endswith((".json", ".jsonl")):
                walk(self.objs(path))
            self.hays[path] = out
        return self.hays[path]

    def verse(self, w, ref):
        if w not in self.hays:
            self.hays[w] = dict(x.split("\t", 1) for x in self.text(WITNESS[w]).split("\n") if "\t" in x)
        return "".join(c for c in self.hays[w].get(ref, "") if c not in SIGNS)

    def token(self, pid):
        if self.parse is None:
            self.parse = {d["id"]: d for d in self.objs(PARSING)}
        return self.parse.get(pid)


def entry_text(o):
    return [(k, p) for k in PART_KEYS for p in o["parts"][k]["paragraphs"]]


def run(book, data, md):
    """Return {check name: {"n": items tested, "fail": [messages]}}."""
    res = {}

    def check(name, n, fail):
        res[name] = {"n": n, "fail": fail}

    idx = {s["seam"]: s for s in book.objs(INDEX)["seams"]}
    full = [o for o in data if o["kind"] == "full"]
    short = [o for o in data if o["kind"] == "short"]
    none = [o for o in data if o["kind"] == "not_questioned"]
    place = {}
    for o in data:
        for s in o["seams"]:
            place.setdefault(s, []).append(o["kind"])
    fail = ["%s in %d places" % (s, len(place.get(s, []))) for s in idx if len(place.get(s, [])) != 1]
    fail += ["%s is not a seam of the index" % s for s in place if s not in idx]
    check("every_index_seam_once", len(idx), fail)
    check("not_questioned_list_matches_index", sum(len(o["seams"]) for o in none),
          [s for o in none for s in o["seams"] if idx.get(s, {}).get("level") != "NOT_QUESTIONED"])
    check("short_entries_are_reason_questioned", len(short),
          [s for o in short for s in o["seams"] if idx.get(s, {}).get("level") != "REASON_QUESTIONED"])

    need = {}
    for s, x in idx.items():
        if x["level"] in ("SEAM_CHANGED", "SPAN_QUESTIONED"):
            need.setdefault(s, []).append(x["level"])
        for f in x["findings"]:
            second = [q["disposition"] for q in f.get("second_ruling") or []]
            if f["kind"] == "DEFECT" and f["field"] in SEAM_FIELDS and f["first_ruling"]["disposition"] == "dismissed":
                need.setdefault(s, []).append("DEFECT dismissed " + f["finding"])
            if f["kind"] == "DEFECT" and f["field"] in SEAM_FIELDS and "correction" in second and f["first_ruling"]["disposition"] == "dismissed":
                need.setdefault(s, []).append("DEFECT reversed " + f["finding"])
    low = [r["span"].split("-")[0][4:].replace(".", ":") for r in book.objs(ROWS) if r["confidence"] == "low"]
    for s in idx:
        if s.split("/")[1] in low:
            need.setdefault(s, []).append("opens a low row")
    for s in NAMED:
        need.setdefault(s, []).append("named as disputed")
    for s in OPPOSITE:
        need.setdefault(s, []).append("the two lenses took opposite sides")
    have = {s for o in full for s in o["seams"]}
    check("every_required_seam_has_a_full_entry", len(need), ["%s: %s" % (s, "; ".join(w)) for s, w in need.items() if s not in have])

    fail, n = [], 0
    for o in full:
        path = {t["n"]: t["path"] for t in o["trail"]}
        for k in PART_KEYS:
            p = o["parts"][k]
            body = " ".join(p["paragraphs"])
            shown = re.findall(r"“([^”]*)” \[(\d+)\]", body)
            if body.count("“") != len(shown) or len(shown) != len(p["quotes"]):
                fail.append("%s %s: %d quotation marks, %d with a file, %d in the data" % (o["entry_id"], k, body.count("“"), len(shown), len(p["quotes"])))
            for q in p["quotes"]:
                n += 1
                if (q["text"], str(q["file"])) not in shown:
                    fail.append("%s %s: not shown: %s" % (o["entry_id"], k, q["text"][:60]))
                if path.get(q["file"]) != q["path"]:
                    fail.append("%s %s: trail number %s is not %s" % (o["entry_id"], k, q["file"], q["path"]))
                if not any(q["text"] in h for h in book.hay(q["path"])):
                    fail.append("%s %s: not in %s: %s" % (o["entry_id"], k, q["path"], q["text"][:80]))
            for t, f in shown:
                if not any(t == q["text"] for q in p["quotes"]):
                    fail.append("%s %s: shown but not in the data: %s" % (o["entry_id"], k, t[:60]))
    check("every_quotation_exact", n, fail)

    fail, n = [], 0
    for o in data:
        for t in o["trail"]:
            n += 1
            try:
                if book.sha(t["path"]) != t["sha256"]:
                    fail.append("%s %s" % (o["seams"][0], t["path"]))
            except OSError:
                fail.append("%s cannot open %s" % (o["seams"][0], t["path"]))
            if "`%s` `%s`" % (t["path"], t["sha256"][:12]) not in md:
                fail.append("%s not shown in the record: %s" % (o["seams"][0], t["path"]))
    check("every_path_and_digest", n, fail)

    fail, n = [], 0
    for o in full:
        for k in PART_KEYS:
            p = o["parts"][k]
            body = " ".join(p["paragraphs"])
            for g in p["greek"]:
                n += 1
                v = book.verse(g["witness"], g["ref"])
                lab = "%s, %s" % (g["ref"][4:].replace(".", ":"), "RP" if g["witness"] == "rp" else "SBLGNT")
                if "parse_id" in g:
                    d = book.token(g["parse_id"])
                    if not d or d["ref"] != g["ref"] or d["witness"] != g["witness"] or d["token"].strip(PUNCT) != g["text"] \
                            or d["parse_code"]["value"] != g["parse_code"]:
                        fail.append("%s %s: parsing line does not fit %s at %s" % (o["entry_id"], k, g["text"], lab))
                    if g["text"] not in [t.strip(PUNCT) for t in v.split()]:
                        fail.append("%s %s: %s is not a word of %s" % (o["entry_id"], k, g["text"], lab))
                elif not g["text"] or g["text"] not in v:
                    fail.append("%s %s: %s does not stand in %s" % (o["entry_id"], k, g["text"], lab))
                if "%s (%s" % (g["text"], lab) not in body:
                    fail.append("%s %s: not shown with its verse: %s %s" % (o["entry_id"], k, g["text"], lab))
            rest = re.sub(r"“[^”]*”", " ", body)
            for g in sorted(p["greek"], key=lambda x: -len(x["text"])):
                rest = rest.replace(g["text"], " ")
            extra = GREEK.findall(rest)
            if extra:
                fail.append("%s %s: Greek without a verse: %s" % (o["entry_id"], k, " ".join(extra)[:80]))
        if GREEK.search(o["story"]):
            fail.append("%s story holds Greek" % o["entry_id"])
    check("every_greek_word_in_its_verse", n, fail)

    fail, n = [], 0
    for o in full:
        want = {f["finding"] for s in o["seams"] for f in idx.get(s, {"findings": []})["findings"]}
        got = {f["finding"]: f for f in o["findings"]}
        n += len(want)
        fail += ["%s: missing %s" % (o["entry_id"], x) for x in sorted(want - set(got))]
        fail += ["%s: extra %s" % (o["entry_id"], x) for x in sorted(set(got) - want)]
        for s in o["seams"]:
            for f in idx.get(s, {"findings": []})["findings"]:
                g = got.get(f["finding"])
                if g and (g["first"] != f["first_ruling"]["disposition"] or g["kind"] != f["kind"]
                          or g["second"] != [q["disposition"] for q in f.get("second_ruling") or []]):
                    fail.append("%s: ruling of %s differs from the index" % (o["entry_id"], f["finding"]))
        for x in got:
            if "`%s`" % x not in md:
                fail.append("%s: %s not shown" % (o["entry_id"], x))
    check("every_finding_accounted", n, fail)
    check("short_findings_match_index", len(short),
          [o["seams"][0] for o in short if o["findings"] != [f["finding"] for f in idx.get(o["seams"][0], {"findings": []})["findings"]]])

    fail = []
    for o in full:
        k = len([x for x in SENT.split(o["story"]) if x.strip()])
        if not 4 <= k <= 8:
            fail.append("%s: %d sentences" % (o["entry_id"], k))
        m = STORY_BAD.search(o["story"])
        if m:
            fail.append("%s: story holds %r" % (o["entry_id"], m[0]))
    check("stories", len(full), fail)
    fail, n = [], 0
    for o in full:
        for k, p in entry_text(o):
            n += 1
            q = re.sub(r"ROM-FE-[A-Z0-9-]+", "", p) if k == "open" else p
            m = TEXT_BAD.search(q)
            if m:
                fail.append("%s %s: code %r outside the trail" % (o["entry_id"], k, m[0]))
    check("no_codes_outside_the_trail", n, fail)

    fail, seen, n = [], {}, 0
    for o in full:
        for p in [o["story"]] + [p for _, p in entry_text(o)]:
            for s in SENT.split(p):
                s = s.strip()
                if len(s) < 25:
                    continue
                n += 1
                if seen.setdefault(s, o["entry_id"]) != o["entry_id"]:
                    fail.append("%s and %s: %s" % (seen[s], o["entry_id"], s[:80]))
    for o in short:
        for s in (o["questioned"], o["answered"]):
            n += 1
            if len(s) >= 25 and seen.setdefault(s, o["seams"][0]) != o["seams"][0]:
                fail.append("%s and %s: %s" % (seen[s], o["seams"][0], s[:80]))
    check("no_sentence_reused", n, fail)

    fail = []
    for o in full:
        w = " ".join(o["parts"]["writer"]["paragraphs"])
        ru = " ".join(o["parts"]["ruling"]["paragraphs"])
        if not REF.search(o["rival_text"]) or not REF.search(o["rival"]):
            fail.append("%s: no rival verse" % o["entry_id"])
        a, b = o["rival"].split("/")
        if not (o["rival"] in w or b in w):
            fail.append("%s: rival %s not discussed under the writer" % (o["entry_id"], o["rival"]))
        if "claude-fable-5-2" not in ru:
            fail.append("%s: the ruling does not say who ruled" % o["entry_id"])
        if not (o["parts"]["ruling"]["quotes"] or o["thin"] or "UNAVAILABLE" in ru):
            fail.append("%s: no ruling quoted and not marked" % o["entry_id"])
        for k in PART_KEYS:
            if not " ".join(o["parts"][k]["paragraphs"]).strip():
                fail.append("%s: part %s is empty" % (o["entry_id"], k))
        if o["labels"] != []:
            fail.append("%s: labels must be empty" % o["entry_id"])
        if o["thin"] and "**THIN:** %s." % o["thin"] not in md:
            fail.append("%s: THIN mark not shown" % o["entry_id"])
    check("rival_ruling_and_parts", len(full), fail)
    routed = {x["id"] for x in book.objs("fable_end_review/routed_items.v1.jsonl")}
    ids = [(o["entry_id"], x) for o in full for k in PART_KEYS for x in o["parts"][k]["routed"]]
    check("routed_items_exist", len(ids), ["%s %s" % x for x in ids if x[1] not in routed])
    check("summary_line_under_every_story", len(full),
          [] if md.count(R.SUMMARY) == sum(1 for o in full if "written" not in o) and md.count(R.LATER) == sum(1 for o in full if "written" in o) else ["%d lines" % md.count(R.SUMMARY)])
    again = R.render(data)
    check("second_render_identical", 2, [] if again == md and R.render(copy.deepcopy(data)) == again else ["the record is not what the data renders"])
    check("bytes_utf8_lf", 1, ["CR found"] if "\r" in md else [])
    return res


def failed(res):
    return [k for k, v in res.items() if v["fail"]]


def faults(book, data):
    """Plant one fault at a time on a copy of the data, render the copy, and name the checks that catch it."""
    out = []

    def plant(name, expect, change, hand=None):
        d = copy.deepcopy(data)
        change(d)
        md = R.render(d)
        if hand:
            md = hand(md)
        f = failed(run(book, d, md))
        out.append({"fault": name, "expected_check": expect, "caught_by": f, "caught": expect in f})

    full = [i for i, o in enumerate(data) if o["kind"] == "full"]
    short = [i for i, o in enumerate(data) if o["kind"] == "short"]
    a, b = full[0], full[1]

    def quote(d):
        for k in PART_KEYS:
            p = d[a]["parts"][k]
            if p["quotes"]:
                old = p["quotes"][0]["text"]
                new = old + " indeed"
                p["quotes"][0]["text"] = new
                p["paragraphs"] = [x.replace(old, new) for x in p["paragraphs"]]
                return

    def digest(d):
        t = d[a]["trail"][0]
        t["sha256"] = ("0" if t["sha256"][0] != "0" else "1") + t["sha256"][1:]

    def greek(d):
        for k in PART_KEYS:
            p = d[a]["parts"][k]
            for g in p["greek"]:
                if "parse_id" not in g:
                    c, v = g["ref"][4:].split(".")
                    new = "Rom.%s.%d" % (c, int(v) + 1)
                    old = "%s (%s:%s" % (g["text"], c, v)
                    p["paragraphs"] = [x.replace(old, "%s (%s:%d" % (g["text"], c, int(v) + 1)) for x in p["paragraphs"]]
                    g["ref"] = new
                    return

    def word(d):
        for k in PART_KEYS:
            for g in d[b]["parts"][k]["greek"] + d[a]["parts"][k]["greek"]:
                if "parse_id" in g:
                    g["parse_code"] = g["parse_code"] + "X"
                    return
        for o in d:
            if o["kind"] == "full":
                for k in PART_KEYS:
                    for g in o["parts"][k]["greek"]:
                        if "parse_id" in g:
                            g["parse_code"] += "X"
                            return

    def reuse(d):
        s = [x for x in SENT.split(d[a]["story"])][1]
        d[b]["parts"]["change"]["paragraphs"].append(s)

    plant("a short seam is dropped", "every_index_seam_once", lambda d: d.pop(short[0]))
    plant("a seam is dropped from a full entry", "every_required_seam_has_a_full_entry", lambda d: d[a]["seams"].pop())
    plant("a quotation is changed", "every_quotation_exact", quote)
    plant("a digest is wrong", "every_path_and_digest", digest)
    plant("a Greek phrase is put at the next verse", "every_greek_word_in_its_verse", greek)
    plant("a parse code is changed", "every_greek_word_in_its_verse", word)
    plant("a finding is left out", "every_finding_accounted", lambda d: d[a]["findings"].pop())
    plant("a row id stands in a story", "stories", lambda d: d[b].__setitem__("story", d[b]["story"] + " See W3-004 here."))
    plant("a sentence is reused", "no_sentence_reused", reuse)
    plant("a rival has no verse", "rival_ruling_and_parts", lambda d: d[a].__setitem__("rival_text", "another place"))
    plant("the record is edited by hand", "second_render_identical", lambda d: None, lambda m: m.replace("The boss", "The Boss", 1))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--book-root", required=True)
    ap.add_argument("--out-root", required=True)
    ap.add_argument("--faults", action="store_true")
    a = ap.parse_args()
    root = a.out_root.rstrip("/\\")
    book = Book(a.book_root.rstrip("/\\"))
    with open(root + "/" + R.DATA, "rb") as f:
        dbytes = f.read()
    with open(root + "/" + R.MD, "rb") as f:
        mbytes = f.read()
    data = R.load(root + "/" + R.DATA)
    res = run(book, data, mbytes.decode("utf-8"))
    fl = faults(book, data) if a.faults else []
    ok = not failed(res) and all(x["caught"] for x in fl)
    full = [o for o in data if o["kind"] == "full"]
    rep = {"schema": "disputes_check.v1", "book": "Rom", "result": "GREEN" if ok else "RED", "tier": "MEASURED by check_disputes.py",
           "inputs": {R.DATA: hashlib.sha256(dbytes).hexdigest(), R.MD: hashlib.sha256(mbytes).hexdigest()},
           "book_files_opened": {p: book.sha(p) for p in sorted(book.raw)},
           "counts": {"full_entries": len(full), "full_seams": sum(len(o["seams"]) for o in full),
                      "thin_entries": sum(1 for o in full if o["thin"]),
                      "short_entries": sum(o["kind"] == "short" for o in data),
                      "not_questioned_seams": sum(len(o["seams"]) for o in data if o["kind"] == "not_questioned"),
                      "quotations": sum(len(o["parts"][k]["quotes"]) for o in full for k in PART_KEYS),
                      "greek_citations": sum(len(o["parts"][k]["greek"]) for o in full for k in PART_KEYS)},
           "checks": res, "planted_faults": fl}
    with open(root + "/disputes/disputes_check.v1.json", "wb") as f:
        f.write((json.dumps(rep, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode("utf-8"))
    print(rep["result"], rep["counts"])
    for k, v in res.items():
        print("PASS" if not v["fail"] else "FAIL", k, v["n"])
        for x in v["fail"][:12]:
            print("    ", x[:230])
    for x in fl:
        print("caught" if x["caught"] else "MISSED", "|", x["fault"], "|", ", ".join(x["caught_by"]))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
