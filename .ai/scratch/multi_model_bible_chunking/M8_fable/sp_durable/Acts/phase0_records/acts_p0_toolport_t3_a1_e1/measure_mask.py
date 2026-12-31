"""Lane T3: why the broken copy's dropped RP start (Acts.12.25) failed no check. Under W1 start keying an RP claim at N
is met by an RP mark at N or at the next RP-face verse, so the 'every RP start' vector at N cannot see a dropped start
when the next verse also carries an RP mark (or, in the broken copy, a WEB mark conflated into RP). Data only."""
import json, os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts", "tools"))
import acts_lib as A  # noqa: E402
pm = A.load_pmarks()
key = lambda p: "Acts.%d.%d" % p  # noqa: E731
pair = lambda k: tuple(int(x) for x in k.split(".")[1:])  # noqa: E731
rp = set(pm["rp_paragraph_starts"]) | set(pm["rp_paragraph_midverse"])
web = set(pm["web_paragraph_starts"]) | set(pm["web_paragraph_midverse"])
order = sorted(A.RP_VERSES)
nxt = {p: q for p, q in zip(order, order[1:])}
starts = sorted(set(pm["rp_paragraph_starts"]), key=pair)
mask_orig = [k for k in starts if nxt.get(pair(k)) and key(nxt[pair(k)]) in rp]
mask_conf = [k for k in starts if nxt.get(pair(k)) and key(nxt[pair(k)]) in (rp | web)]
res = {"dropped": "Acts.12.25", "next_rp_face_verse": key(nxt[(12, 25)]), "next_in_rp": key(nxt[(12, 25)]) in rp,
       "next_in_web": key(nxt[(12, 25)]) in web, "rp_starts": len(starts),
       "masked_in_real_marks": len(mask_orig), "masked_examples": mask_orig[:6],
       "masked_once_web_is_conflated": len(mask_conf)}
with open(os.path.join(OUT, "measure_mask.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
print(json.dumps(res))
