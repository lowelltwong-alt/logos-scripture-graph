import sys, json, re
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\phase0_landed"
files = [r"\SB\strategy_ruling_sb.json", r"\T1B\t1_ruling_t1b.json", r"\T3B\t3_ruling_t3b.json", r"\FXB\fx_ruling_fxb.json"]
RX = re.compile(r"19:(1[1-9]|2[01])|19\.(1[1-9]|2[01])|20[:.]\d|21[:.][1-8]\b|P3[2-5]\b|\bW9\b|kai eidon run|thousand|millenn|recapitul|21:5|speaker|Speaker")
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(v, path + "." + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk(v, path + "[%d]" % i)
    elif isinstance(o, str):
        yield path, o
for f in files:
    d = json.load(open(SP + f, encoding="utf-8"))
    print("#####", f, "top keys:", list(d.keys()) if isinstance(d, dict) else type(d))
    n = 0
    for path, s in walk(d):
        if RX.search(s):
            n += 1
            print("--", path, "::", s[:900])
    print("hits", n)
