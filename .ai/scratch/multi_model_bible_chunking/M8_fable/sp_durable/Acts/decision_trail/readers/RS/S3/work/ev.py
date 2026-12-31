import sys,re
t=open("C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/review/r1/texts/"+sys.argv[1]+".md",encoding="utf-8").read().split("\n")
want=set(sys.argv[2:])
cur=None
for l in t:
    if l.startswith("## "): cur=l[3:].strip()
    elif cur in want and l.startswith("RP:"):
        w=l[3:].split()
        print(cur,"|"," ".join(w[:9]),"...", " ".join(w[-7:]))
