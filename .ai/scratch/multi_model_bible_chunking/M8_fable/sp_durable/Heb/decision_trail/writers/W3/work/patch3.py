import sys
W=sys.argv[1]; f=W+'/rows_a.py'; t=open(f,encoding='utf-8').read()
for a,b in [
 ("The frame of 4:12-4:13 is one of wording: the noun is the word of God in 4:12 and is often taken as an account to be given in 4:13 (INFERRED).","The frame of 4:12-4:13 is one of wording, for the noun G3056 need not carry the same sense in both verses (INFERRED)."),
 ("Readers also place 4:14-4:16 with what goes before, in two different ways, and that question stays open here (INFERRED).","A case can also be made, in two different ways, for joining 4:14-4:16 to what goes before, and that question stays open here (INFERRED)."),
 ('["G3576","G4731","G1051","G0746","G3825","G5046","G5047","G3056","G1421"]','["G3576","G4731","G1051","G4747","G0746","G3825","G5046","G5047","G3056"]'),
]:
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
open(f,'w',encoding='utf-8',newline='\n').write(t)
