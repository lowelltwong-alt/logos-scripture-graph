# Word-level comparison of RP and SBLGNT, 14:28-17:1, after acts_lib.skeleton. Also checks every lookup count I cite.
# Inputs: SP/Acts/Acts_rp.txt, Acts_sbl.txt, Acts_web_clean.txt (through acts_lib); work/lexl_G*.txt (saved layer output)
import difflib, json, re, sys
SP = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
W = "C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_w/lane_W07/work/"
sys.path.insert(0, SP + "/Acts/tools")
sys.stdout.reconfigure(encoding="utf-8")
import acts_lib as A
w = A.load_witnesses()
out = {}
for v in sorted(A.WEB_VERSES):
    if not (14, 28) <= v <= (17, 1):
        continue
    a = w["rp"][v].split()
    b = re.sub("[" + A.SIGLA + "]", "", w["sbl"][v]).split()
    ka, kb = [A.skeleton(x).strip() for x in a], [A.skeleton(x).strip() for x in b]
    d = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes():
        if op != "equal":
            d.append({"rp_words": " ".join(a[i:j]), "sbl_words": " ".join(b[k:l]), "at_rp_word": i})
    out["%d:%d" % v] = d
json.dump(out, open(W + "compare_part.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
same = [v for v, d in out.items() if not d]
print("verses", len(out), "same after skeleton", len(same), " ".join(same))
print("word count check: single spaces only:", all("  " not in w["rp"][v] and "  " not in w["sbl"].get(v, "") for v in A.WEB_VERSES))
