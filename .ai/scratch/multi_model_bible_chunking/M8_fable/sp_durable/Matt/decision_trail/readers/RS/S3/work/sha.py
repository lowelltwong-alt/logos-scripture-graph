import hashlib,os
base=os.path.dirname(os.path.abspath(__file__))+"/.."
for n in ("part_review.json","join_review.json"):
    p=os.path.join(base,n)
    print(n, hashlib.sha256(open(p,"rb").read()).hexdigest() if os.path.exists(p) else "MISSING")
