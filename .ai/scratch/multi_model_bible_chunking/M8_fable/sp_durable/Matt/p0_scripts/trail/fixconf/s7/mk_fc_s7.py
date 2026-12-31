#!/usr/bin/env python3
"""Sitting 7 of Matthew's confirm lane FC (R284): one field, row 150 device_notes as it stands in rows_fixed.b10.jsonl, with the lines of the verses it cites and, for its counts and its one
parsing, what the original-language layer reports. Verses are taken by script from the field's own words. The paper holds neither the field's earlier wording nor a word saying that anything was
changed (checked here).
Run from sp_durable:  mk_fc_s7.py LEMMA_G3759.txt LEMMA_G2808.txt VERSE_23_13.txt OUTDIR      (the three texts are outputs of Matt/lexical/lexical_layer.py; OUTDIR must not exist)"""
import json, os, re, sys
L1, L2, V1, OUT = sys.argv[1:5]; R = "Matt/review/r1/"; D, FLD, IT = "M8-Matt-150", "device_notes", "R001"
if os.path.exists(OUT): sys.exit("STOPPED: %s exists" % OUT)
rd = lambda p: open(p, encoding="utf-8").read()
rows = lambda n: {r["decision_id"]: r for r in map(json.loads, filter(str.strip, rd(R + n).split("\n")))}
now, was = rows("rows_fixed.b10.jsonl")[D], rows("rows_fixed.b9.jsonl")[D]; NOW, WAS = now[FLD].strip(), was[FLD].strip(); assert NOW != WAS and [k for k in now if now[k] != was[k]] == [FLD]
OLD = 'RP "τῶν χηρῶν", SBLGNT "τῶν οὐρανῶν"'; assert OLD in WAS and OLD not in NOW
cited = sorted({(int(a), int(b)) for a, b in re.findall(r"(?<!\d)(\d+)[:.](\d+)(?!\d)", NOW) if (int(a), int(b)) != (4, 0)}); assert cited == [(6, 6), (23, 13), (23, 14), (23, 15), (23, 23), (23, 25), (23, 27), (23, 29), (25, 10)], cited
sys.path.insert(0, "Matt/tools"); import matt_lib  # noqa: E402
W = matt_lib.load_witnesses(); line = lambda k, v: " ".join((W[k][v] if isinstance(W[k][v], str) else W[k][v]["text"]).split()) if v in W[k] else "(this edition prints no such verse)"
wit = ["%s %d:%d: %s" % (n, *v, line(k, v)) for v in cited for n, k in (("RP", "rp"), ("SBLGNT", "sbl"), ("WEB", "web"))]
def occ(p, key):
    t = rd(p); h = re.search(r"^KEY (G\d+) \(strongs\)\s+headwords \['([^']+)'\]", t, re.M); assert h[1] == key
    o = [];
    for e, n in (("rp", "RP"), ("sbl", "SBLGNT")):
        m = re.search(r"^%s occurrences in Matt [^\n]*?: (\d+)  ([^\n]*)" % e, t, re.M); refs = [x.replace("Matt.", "").replace(".", ":") for x in m[2].split()]; assert len(refs) == int(m[1]); o.append("%s %s times: %s" % (n, m[1], ", ".join(refs)))
    return "Word list, %s %s in Matthew (a verse named twice has the word twice; the word numbers are reported by the RP morphology, the counts are made by script): %s." % (key, h[2], "; ".join(o))
wit += [occ(L1, "G3759"), occ(L2, "G2808")]
m = [x for x in rd(V1).split("\n") if re.match(r"\[3\] γραμματεῖς .*TEGMC", x)]; assert len(m) == 1
g = re.search(r"strongs (G\d+).*?(N-VPM) = ([^\[]+?) \[", m[0]); wit.append("RP morphology, 23:13, third word γραμματεῖς: %s, code %s, which the TEGMC code list reads as %s." % (g[1], g[2], g[3]))
text = "### %s | passage 150 | row field %s\nNOW:\n%s\nWITNESS:\n%s\n" % (IT, FLD, NOW, "\n".join("- " + x for x in wit))
bad = [x for x in [OLD, "changed", "corrected", "correction", "older", "before the fix", "previous", "repair", "added", "missing"] if x in text]; assert not bad, bad
os.makedirs(OUT)
open(OUT + "/sitting_7_part_1.md", "w", encoding="utf-8", newline="\n").write(text)
open(OUT + "/items.json", "w", encoding="utf-8", newline="\n").write(json.dumps([{"kind": "R", "decision": "150", "where": "row field " + FLD, "now": NOW, "witness": wit, "id": IT, "sitting": 7, "part": 1}], ensure_ascii=False, indent=1) + "\n")
print("1 item, verses %s, %d witness lines, %d characters; the earlier wording stands nowhere in the paper" % (" ".join("%d:%d" % v for v in cited), len(wit), len(text)))
