"""Does anything the bare-text reader will see give a break of ours away? Read-only. It reads all of it: the text files, the form checker, the brief, the launch message, the contract, and the two ledger ranges the message names.
usage: scan_blind.py MARK_FOLDER IN_FOLDER MAP.json MARKS_CHECKER.py WORK_FOLDER OUT.json | --selftest (with the same arguments)"""
import json, re, shutil, subprocess, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); test = "--selftest" in sys.argv; H, I, MP, MC, K, O = (Path(x) for x in [x for x in sys.argv[1:] if x != "--selftest"][:6]); M8 = H.parent.parent
def scan(I, ledger=None):
    mp = json.loads(MP.read_text(encoding="utf-8")); V = {int(k): v for k, v in mp["verse"].items()}; N = {v: k for k, v in V.items()}; rows = [json.loads(x) for x in (H / "review/r1/fix_out_v2/rows_fixed.jsonl").read_text(encoding="utf-8").split("\n") if x]; BR = sorted(N[r["span"].split("-")[0][5:].replace(".", ":")] for r in rows)[1:]; f = []
    T = sorted(I.glob("T*.md")); seen = set(); heads = 0
    for p in T:
        t = p.read_text(encoding="utf-8"); B = re.split(r"(?m)^(?=## \d+$)", t); m = re.fullmatch(r"# Bare text \d+ of \d+: verses (\d+) to (\d+)\n\n", B[0]); v = [int(re.match(r"## (\d+)", b)[1]) for b in B[1:]]
        if not m or [int(m[1]), int(m[2])] != [v[0], v[-1]] or v != list(range(v[0], v[-1] + 1)): f.append("%s: heading or verse order" % p.name)
        for i, b in enumerate(B[1:]):
            if not re.fullmatch(r"## \d+\nRP: [^\n]+\nSBLGNT: [^\n]+\nWEB: [^\n]+\n" + ("" if i == len(B) - 2 else "\n"), b): f.append("%s: verse %d has another shape than the rest" % (p.name, v[i]))
            for l in b.split("\n"):
                if l.startswith(("RP: ", "SBLGNT: ")) and any(c.isupper() for c in l.split(": ", 1)[1] if "GREEK" in unicodedata.name(c, "")): f.append("%s: a Greek capital in verse %d" % (p.name, v[i]))
                if re.search(r"[¶⸀⸁⸂⸃⸄⸅⟦⟧|=\[\]§]|\d", l.split(": ", 1)[1] if ": " in l else ""): f.append("%s: a sign or a number in verse %d" % (p.name, v[i]))
        for e in ([v[0]] if v[0] > 1 else []) + ([v[-1] + 1] if v[-1] < 678 else []):
            d = min(abs(e - b) for b in BR); heads += 1; f += ["%s: an end stands %d from a break of ours" % (p.name, d)] if d < 3 else []
        seen |= set(v)
    if seen != set(V): f.append("verses missing: %s" % sorted(set(V) - seen))
    words = {p.name: p.read_text(encoding="utf-8") for p in sorted(I.iterdir()) if not re.fullmatch(r"T\d\d\.md", p.name)}; L = (M8 / "ERROR_PATTERN_LEDGER.v1.md").read_text(encoding="utf-8").split("\n"); words["contract"] = (H.parent / "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md").read_text(encoding="utf-8")
    for a, b in re.findall(r"lines (\d+)-(\d+)", words.get("launch_message_B1.txt", "")): words["ledger %s-%s" % (a, b)] = "\n".join(L[int(a) - 1:int(b)])
    notes = []
    for n, t in words.items():
        t = re.sub(r"\b[0-9a-f]{64}\b", "", t)
        for m in re.finditer(r"(?<![\d:.T-])(\d{1,2})[:.](\d{1,2})(?![\d:.]|Z)", t):
            if "%s:%s" % m.groups() in N: f.append("%s names a verse: ...%s..." % (n, t[max(0, m.start() - 40):m.end() + 20].replace("\n", " ")))
        for m in re.finditer(r"(?<!E-)\b(?:%d|%d|(?:a|one) hundred and twenty(?:-one)?)\b" % (len(rows), len(BR)), t): f.append("%s gives our count: ...%s..." % (n, t[max(0, m.start() - 40):m.end() + 20].replace("\n", " ")))
        for m in re.finditer(r'"(?:after|before)": (\d+)|\bverses? (\d+)', t):
            if int(m[1] or m[2]) <= 678: f.append("%s names verse number %s" % (n, m[1] or m[2]))
        for m in re.finditer(r"(?i)\b(book_strategy|strategy|the plan|our rows|decision_id|M8-Mark)\w*", t): notes.append("%s: ...%s..." % (n, t[max(0, m.start() - 50):m.end() + 40].replace("\n", " ")))
    # Mark's script, on copies in which our numbers are turned back into chapter and verse
    if K.exists(): shutil.rmtree(K)
    K.mkdir(parents=True)
    for p in T: (K / p.name).write_text(re.sub(r"(?m)^## (\d+)$", lambda m: "## " + V[int(m[1])], p.read_text(encoding="utf-8")), encoding="utf-8")
    for n in ("BRIEF_B1.md", "launch_message_B1.txt"):
        if n in words: (K / n).write_text(words[n], encoding="utf-8")
    r = subprocess.run([sys.executable, "-B", str(MC), "--rows", str(H / "review/r1/fix_out_v2/rows_fixed.jsonl"), "--texts", str(K / "T*.md")] + [x for n in ("BRIEF_B1.md", "launch_message_B1.txt") if n in words for x in ("--brief", str(K / n))], capture_output=True, text=True, encoding="utf-8"); assert r.returncode == 0, r.stderr[-400:]
    j = json.loads(r.stdout); f += ["Mark's script: %s %s" % (k, v) for k, v in j["shown"].items() if v]
    return {"faults": f, "read": sorted(words) + [p.name for p in T], "file_ends_looked_at": heads, "marks_script": {k: j[k] for k in ("breaks", "text_pages", "breaks_with_text_on_both_sides", "shown_in_any_way")}, "words_to_look_at": notes}
if not test:
    o = scan(I); O.write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps(o, ensure_ascii=False, indent=1)); sys.exit(bool(o["faults"]))
P = K.parent / "planted"; mp = {v: k for k, v in json.loads(MP.read_text(encoding="utf-8"))["verse"].items()}; right = []
def plant(name, file, fn, want):
    if P.exists(): shutil.rmtree(P)
    shutil.copytree(I, P); q = P / file; s = q.read_text(encoding="utf-8"); n = fn(s); assert n != s, name; q.write_text(n, encoding="utf-8"); g = scan(P)["faults"]; right.append((name, any(want in x for x in g)))
plant("a span in the brief", "BRIEF_B1.md", lambda s: s + "\nas in 5:11-5:14\n", "names a verse"); plant("our count in the brief", "BRIEF_B1.md", lambda s: s + "\nOne entry each, 121 in all.\n", "gives our count"); plant("a real verse in the example", "BRIEF_B1.md", lambda s: s.replace('"after": 901', '"after": 58'), "names verse number")
plant("a capital", "T02.md", lambda s: re.sub(r"(?m)^RP: (\w)", lambda m: "RP: " + m[1].upper(), s, count=1), "Greek capital"); plant("a blank line more", "T03.md", lambda s: s.replace("\n\n## ", "\n\n\n## ", 3), "another shape"); plant("a paragraph sign", "T04.md", lambda s: s.replace("WEB: ", "WEB: ¶", 1), "a sign"); plant("a file ending at a break", "T01.md", lambda s: re.sub(r"to \d+\n", "to 30\n", s[:s.index("## 31")].rstrip("\n") + "\n", count=1), "an end stands")
shutil.rmtree(P); print({k: "found" if v else "MISSED" for k, v in right}); sys.exit(not all(v for _, v in right))
