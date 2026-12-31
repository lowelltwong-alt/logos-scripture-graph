import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
FILES = [r"Rev\phase0_landed\SB\strategy_ruling_sb.json", r"Rev\phase0_landed\T1B\t1_ruling_t1b.json",
         r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", r"Rev\phase0_landed\FXB\fx_ruling_fxb.json",
         r"Rev\strategy_plan_Rev.json"]
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W4\work\scan_rulings_out.txt"
hit = re.compile(r"(?<![\d.:])(?:6|7):\d{1,2}(?!\d)|(?<![\d.:])8:[1-6](?!\d)|Rev\.(?:6|7)\.\d|Rev\.8\.[1-6](?!\d)|\bW4\b|\bP1[345]\b|writer")
def walk(x, path=""):
    if isinstance(x, str):
        yield path, x
    elif isinstance(x, list):
        for i, y in enumerate(x):
            yield from walk(y, "%s[%d]" % (path, i))
    elif isinstance(x, dict):
        for k, y in x.items():
            yield from walk(y, "%s.%s" % (path, k))
with open(OUT, "w", encoding="utf-8", newline="\n") as o:
    for rel in FILES:
        d = json.load(open(SP + "\\" + rel, encoding="utf-8"))
        o.write("##### %s top keys: %s\n" % (rel, list(d.keys()) if isinstance(d, dict) else type(d).__name__))
        for path, s in walk(d):
            if rel.endswith("strategy_plan_Rev.json") and not path.startswith(".for_fable_end_review"):
                continue
            if hit.search(s):
                o.write("%s :: %s\n" % (path, s[:600].replace("\n", " ")))
print("written")
