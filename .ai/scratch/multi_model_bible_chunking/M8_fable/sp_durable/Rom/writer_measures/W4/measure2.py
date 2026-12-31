import sys
sys.dont_write_bytecode = True
sys.path.insert(0, r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/tools")
import rom_lib as R
w = R.load_witnesses(); rp = w["rp"]
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
rng = order[order.index((6, 14)):order.index((8, 18)) + 1]
J = {x: " " + " ".join(R.skeleton(rp[x]).split()) + " " for x in rng}
for ph in ["διὰ τῆς ἐντολῆς", "τῷ νόμῳ τοῦ θεοῦ", "νόμῳ θεοῦ", "τῷ νόμῳ τῆς ἁμαρτίας", "νόμῳ ἁμαρτίας", "τοῦ νόμου τῆς ἁμαρτίας", "ἕτερον νόμον", "νοός", "νοΐ", "κατὰ σάρκα", "κατὰ πνεῦμα", "ζωὴν αἰώνιον", "ζωὴ αἰώνιος", "ἐν χριστῷ Ἰησοῦ", "ὅτε γὰρ", "θάνατ", "ζῳοποι"]:
    s = " " + " ".join(R.skeleton(ph).split())
    print(ph, ["%d:%d" % x for x in rng if s in J[x]])
