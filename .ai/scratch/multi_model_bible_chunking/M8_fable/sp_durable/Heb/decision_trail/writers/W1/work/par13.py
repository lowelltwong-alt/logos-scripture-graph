import re
W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W1_e2\work"
t=open(W+r"\lex_verse_1_3.txt",encoding="utf-8").read()
for sec in re.split(r"^== ",t,flags=re.M)[1:]:
    print(sec.split("\n")[0])
    for l in sec.split("\n"):
        if l.startswith("[") : print("  ",re.sub(r"\[(REPORTED|INFERRED)[^\]]*\]","",l)[:190])
