exec(open("meas.py",encoding="utf-8").read().split("def hits")[0])
def hits(a,b,toks):
    toks=[R.skeleton(t) for t in toks]
    return ["%d:%d"%x for x in rng(a,b) if any(t in sk(rp[x]) for t in toks)]
print("houtos 5:12-5:21", hits((5,12),(5,21),["οὕτως"]))
print("hos 5:12-5:21", hits((5,12),(5,21),["ὡς"]))
print("2pl 6:1-6:14", hits((6,1),(6,14),["ὑμεῖς","ὑμῶν","ὑμᾶς","ἑαυτοὺς"]))
print("1pl verbs/hemeis 6:1-6:10", hits((6,1),(6,10),["ἡμεῖς","ἡμῶν","ἡμᾶς"]))
print("hemon 4:23-25 + 5:1", hits((4,23),(5,1),["ἡμᾶς","ἡμῶν"]))
print("dikaio 4:25 5:1", hits((4,25),(5,1),["δικαίωσιν","Δικαιωθέντες"]))
print("eph ho", hits((5,12),(5,12),["ἐφ’"]), R.skeleton("ἐφ’ ᾧ"))
