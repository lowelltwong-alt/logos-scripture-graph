import sys, json
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\tools")
import rev_lib as R
W = R.load_witnesses(); pm = R.load_pmarks()
rps=set(pm['rp_paragraph_starts']); webp=set(pm['web_paragraph_starts']); sv=pm['sbl_variant_sites']; diff=set(pm['rp_sbl_differences']); fn=pm['web_footnote_verses']
verses=[(16,v) for v in range(17,22)]+[(17,v) for v in range(1,19)]+[(18,v) for v in range(1,25)]+[(19,v) for v in range(1,13)]
out=[]
for c,v in verses:
    r="Rev.%d.%d"%(c,v)
    flags=[]
    if r in rps: flags.append("RP¶")
    if r in webp: flags.append("WEB¶")
    if r in sv: flags.append("SIGN"+json.dumps(sv[r]))
    if r in diff: flags.append("DIFF")
    if r in fn: flags.append("FN%d"%fn[r])
    out.append("== %d:%d %s"%(c,v," ".join(flags)))
    out.append("RP : "+W['rp'][(c,v)])
    if r in diff or r in sv: out.append("SBL: "+W['sbl'][(c,v)])
    out.append("WEB: "+R.norm_english(W['web'][(c,v)]))
open("dump_W8.txt","w",encoding="utf-8",newline="\n").write("\n".join(out)+"\n")
print(len(out))
