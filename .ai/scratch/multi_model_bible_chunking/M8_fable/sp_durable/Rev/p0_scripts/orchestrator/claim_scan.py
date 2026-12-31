import json, re, sys
from collections import Counter
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); out = Path(sys.argv[1])
CLAIM = re.compile(r"\b(holds?|teach(es|ing)?|taught|traditions?|traditional(ly)?|interpret(er|ers|ation|ations|ive)|commentator\w*|scholar\w*|exegete\w*|many (readers|read)|some (readers|read)|most (readers|read)|commonly|widely|usually read|often read|is read as|are read as|read (it|this|them) as|understood as|identif(y|ies|ied) (it|him|her|them|the)|symboli[sz]\w*|represents?|stands? for|refers? to (the )?(church|Rome|Nero|Israel|Christ|Satan|Jesus|God)|allud\w+|allusion|echo(es)?|Old Testament|Ezekiel|Daniel|Isaiah|Zechariah|Exodus|Jeremiah|church|Rome|Roman|Nero|emperor|temple|Jerusalem)\b", re.I)
GEN = re.compile(r"general knowledge|well known|well-known|background|it is known|ASSUMED", re.I)
SRC = re.compile(r"\((EXTRACTED|MEASURED|REPORTED|INFERRED|ASSUMED|TRANSCRIBED|UNAVAILABLE)\)")
rows = []
for i in range(1, 11):
    P = "W%d" % i; a = SP / ("Rev/review/accepted/%s_rows.jsonl" % P); f = a if a.exists() else SP / ("Rev/writer_landed/%s/%s_rows.jsonl" % (P, P))
    rows += [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines()]
sel = []; n = 0
for r in rows:
    for k, v in r.items():
        if not isinstance(v, str) or k in ("decision_id", "book", "model_id", "span", "confidence"): continue
        for s in re.split(r"(?<=[.)])\s+(?=[A-Z\u0391-\u03A9])", v):
            n += 1; tiers = SRC.findall(s); plan = re.search(r"book_strategy_Rev\.md|strategy_plan_Rev\.json|the strategy|the plan", s)
            only_plan = plan and not re.search(r"rp:Rev|sbl:Rev|web:Rev|pmarks|rev_device|rev_words|rev_lemmas|Rev_rp|Rev_sbl|m_w\d|measure|\.py", s)
            why = [w for w, c in (("ASSUMED", "ASSUMED" in tiers), ("general", bool(GEN.search(s))), ("plan-only", bool(only_plan)), ("claim-word", bool(CLAIM.search(s)))) if c]
            if why and ("ASSUMED" in why or "general" in why or (("plan-only" in why or not tiers) and "claim-word" in why) or (re.search(r"\b(holds?|teach\w*|tradition\w*|interpret\w*|commentator\w*|scholar\w*|many readers|some readers|is read as|are read as|understood as)\b", s, re.I))):
                sel.append((r["span"], k, "+".join(why), s))
print("sentences", n, "selected", len(sel), Counter(x[2] for x in sel).most_common(8))
out.write_text("\n".join("%d. %s | %s | %s | %s" % (i + 1, a, b, c, d) for i, (a, b, c, d) in enumerate(sel)), encoding="utf-8", newline="\n"); print("chars", out.stat().st_size)
