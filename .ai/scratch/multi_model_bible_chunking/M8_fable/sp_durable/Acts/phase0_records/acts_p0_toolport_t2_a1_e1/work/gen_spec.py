"""Lane T2: generate _adapt_tools_acts_spec.py from line-anchored edits.

Edits live in edits.py (EDITS, TOOLS). Each edit addresses one line of the PASS-1 BASE (the adapter's own stage
output with an empty spec, saved under work/pass1_base/<tool>) by number, checks an anchor substring on that line,
and yields either a SUB (whole old line -> whole new line, count measured) or a KEEP (substring present in the
final line, with its reason). Witness text is never typed: a new fragment may carry a token
  <<WEB c:v a:b>>   characters a..b of that verse's WEB text (Acts_web_clean.txt, joined as load_web_clean does)
  <<RP c:v a:b>>    characters a..b of the RP verse (Acts_rp.txt)
  <<SBL c:v a:b>>   characters a..b of the SBLGNT verse (Acts_sbl.txt)
which this script resolves from the mirror's witness files. b may be empty (to the end).
"""
import hashlib, json, os, re, sys

OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T2"
MIR = OUT + r"\mirror\M8\sp_durable"
SPEC = MIR + r"\Acts\tools\_adapt_tools_acts_spec.py"
BASE = OUT + r"\work\pass1_base"
sys.path.insert(0, OUT + r"\work")
sys.path.insert(0, MIR + r"\Acts\tools")

TOK = re.compile(r"<<(WEB|RP|SBL) (\d+):(\d+) (w?)(\d*):(\d*)>>|<<WEBLINE (\d+) (\d*):(\d*)>>")
_W = {}
RAW_WEB = open(MIR + r"\Acts\Acts_web_clean.txt", encoding="utf-8").read()
SLICES = []


def witness(face):
    """WEB: acts_lib.load_web_clean (the text the WEB checks read); RP/SBL: the TSV files read here directly."""
    if face in _W:
        return _W[face]
    if face == "WEB":
        import acts_lib
        d = acts_lib.load_web_clean()
    else:
        d = {}
        for line in open(MIR + r"\Acts\Acts_%s.txt" % face.lower(), encoding="utf-8").read().split("\n"):
            if "\t" in line:
                r, t = line.split("\t", 1)
                _b, c, v = r.split(".")
                d[(int(c), int(v))] = t
    _W[face] = d
    return d


def resolve(s):
    def rep(m):
        if m.group(7):
            t = RAW_WEB.split("\n")[int(m.group(7)) - 1]
            a = int(m.group(8)) if m.group(8) else 0
            b = int(m.group(9)) if m.group(9) else len(t)
            out = t[a:b]
            src = "Acts_web_clean.txt line %s [%s:%s]" % (m.group(7), m.group(8), m.group(9))
        else:
            face, c, v = m.group(1), int(m.group(2)), int(m.group(3))
            t = witness(face)[(c, v)]
            if m.group(4):
                ws = t.split(" ")
                a = int(m.group(5)) if m.group(5) else 0
                b = int(m.group(6)) if m.group(6) else len(ws)
                out = " ".join(ws[a:b])
            else:
                a = int(m.group(5)) if m.group(5) else 0
                b = int(m.group(6)) if m.group(6) else len(t)
                out = t[a:b]
            src = "%s %d:%d %s%s:%s" % (face, c, v, m.group(4), m.group(5), m.group(6))
            if face == "WEB" and out not in RAW_WEB:
                raise SystemExit("WEB slice not byte-present in Acts_web_clean.txt: %r" % out)
        if any(q in out for q in "'\"\\"):
            raise SystemExit("slice carries a quote or backslash: %r" % out)
        SLICES.append({"token": m.group(0), "source": src, "text": out})
        return out
    return TOK.sub(rep, s)


def main():
    from edits import TOOLS, EDITS
    subs, keep, log = {}, {}, []
    for tool in TOOLS:
        eds = EDITS.get(tool, [])
        if not eds:
            continue
        with open(os.path.join(BASE, tool), encoding="utf-8") as f:
            base = f.read()
        base_lines = base.split("\n")
        mut = {}
        cur = base
        pending_keeps = []
        for e in eds:
            ln, anchor, kind = e[0], e[1], e[2]
            orig = base_lines[ln - 1]
            if anchor not in orig:
                raise SystemExit("ANCHOR %s:%d %r not in %r" % (tool, ln, anchor, orig[:120]))
            if kind in ("sub", "block"):
                if kind == "sub":
                    line = mut.get(ln, orig)
                    old_frag, new_frag = e[3], resolve(e[4].replace("<<SELF>>", orig))
                    if old_frag == "*":
                        new_line = new_frag
                    elif old_frag not in line:
                        raise SystemExit("OLDFRAG %s:%d %r" % (tool, ln, old_frag))
                    else:
                        new_line = line.replace(old_frag, new_frag, 1)
                    old, new = line, new_line
                    mut[ln] = new_line
                else:
                    end = e[3]
                    old = "\n".join(base_lines[ln - 1:end])
                    new = resolve(e[4])
                n = cur.count(old)
                if n < 1:
                    raise SystemExit("LINE GONE %s:%d" % (tool, ln))
                subs.setdefault(tool, []).append((old, new, n))
                cur = cur.replace(old, new)
                log.append({"tool": tool, "line": ln, "kind": kind, "count": n,
                            "logic": bool(e[5]) if len(e) > 5 else False})
            elif kind == "keep":
                frag, why = e[3], e[4]
                pending_keeps.append((ln, frag))
                if (frag, why) not in keep.get(tool, []):
                    keep.setdefault(tool, []).append((frag, why))
                log.append({"tool": tool, "line": ln, "kind": "keep"})
            else:
                raise SystemExit("bad kind %r" % kind)
        for ln, frag in pending_keeps:
            if frag not in cur:
                raise SystemExit("KEEPFRAG absent from output %s:%d %r" % (tool, ln, frag))
        multi = [(x["line"], x["count"]) for x in log if x["tool"] == tool and x.get("count", 1) > 1]
        if multi:
            print("MULTI-COUNT", tool, multi)
    body = ['"""Base spec for _adapt_tools_acts.py: Romans toolkit -> Acts.',
            '',
            'Generated by lane T2 (acts_p0_toolport_t2_a1, claude-opus-5-5, grader_fallback OW-25) from line-anchored',
            'edits over the adapter\'s own pass-1 output; witness text is sliced from the Acts witness files, never typed.',
            'TOOLS: the tools ported.  SUBS: {tool: [(old, new, count)]}, applied in order, each count exact.',
            'KEEP: {tool: [(substring, why)]}: a residual line carrying the substring stays, for the reason given.',
            'Later lanes extend this file by appending one entry per tool to each literal.',
            '"""',
            '',
            'TOOLS = [']
    body += ["    %r," % t for t in TOOLS]
    body += [']', '', 'SUBS = {']
    for t in TOOLS:
        if t in subs:
            body.append("    %r: [" % t)
            for o, n, c in subs[t]:
                body.append("        (%r,\n         %r,\n         %d)," % (o, n, c))
            body.append("    ],")
    body += ['}', '', 'KEEP = {']
    for t in TOOLS:
        if t in keep:
            body.append("    %r: [" % t)
            for k, w in keep[t]:
                body.append("        (%r,\n         %r)," % (k, w))
            body.append("    ],")
    body += ['}', '']
    data = "\n".join(body)
    compile(data, SPEC, "exec")
    with open(SPEC, "w", encoding="utf-8", newline="\n") as f:
        f.write(data)
    with open(OUT + r"\work\gen_log.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump({"log": log, "slices": SLICES}, f, indent=0, ensure_ascii=False)
        f.write("\n")
    print(json.dumps({"spec_sha256": hashlib.sha256(data.encode("utf-8")).hexdigest(),
                      "subs": sum(len(v) for v in subs.values()), "keeps": sum(len(v) for v in keep.values()),
                      "logic_subs": sum(1 for x in log if x.get("logic"))}))


if __name__ == "__main__":
    main()
