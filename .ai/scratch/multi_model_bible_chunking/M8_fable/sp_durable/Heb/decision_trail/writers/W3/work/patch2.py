import sys
W=sys.argv[1]
def ed(f,subs):
    t=open(f'{W}/{f}',encoding='utf-8').read()
    for a,b in subs:
        n=t.count(a); assert n==1,(f,n,a[:80]); t=t.replace(a,b)
    open(f'{W}/{f}','w',encoding='utf-8',newline='\n').write(t)
ed('rows_a.py',[
 ("Near side: the noun G3056 heads 4:12, {r(4,12,0,3)}, and ends 4:13, {r(4,13,17,19)} (MEASURED), and an inclusio closes there on the statement about God's word (INFERRED).",
  "Near side: the noun G3056 stands in the opening clause of 4:12, {r(4,12,0,3)}, and is the closing word of 4:13, {r(4,13,17,19)} (MEASURED), and an inclusio closes there on the statement about God's word (INFERRED)."),
 ("(near side of the onset: the noun G3056 at the head of 4:12 and the end of 4:13) (MEASURED)","(near side of the onset: the noun G3056 in the opening clause of 4:12 and at the end of 4:13) (MEASURED)"),
 ('["Sign verse in the span: 4:15 (EXTRACTED).",\n  f"At 4:15 one word','["Sign verse in the span: 4:15 (EXTRACTED).",\n  "The frame of 4:12-4:13 is one of wording: the noun is the word of God in 4:12 and is often taken as an account to be given in 4:13 (INFERRED).",\n  f"At 4:15 one word'),
 ("since {r(5,4,1,2)} and {r(5,5,4,5)} match in wording (MEASURED).","since {r(5,4,1,2)} and {r(5,5,4,5)} have the same negative and the same pronoun in two cases (REPORTED)."),
 ('"CITATION at 5:5 and 5:6 (EXTRACTED)","RP pilcrow at 5:11, after','"CITATION at 5:5 and 5:6 (EXTRACTED)","a relative pronoun at 5:7 where the quotation has ended (REPORTED)","RP pilcrow at 5:11, after'),
 ('"WEB paragraph starts at 5:11 and 6:1, which carry no weight here (EXTRACTED)"','"WEB paragraph starts at 5:11 and 6:1, kept out of the argument (EXTRACTED)"'),
])
ed('rows_b.py',[
 ("and the phrase that ended 5:10 stands again, {r(6,20,6,9)} (MEASURED),","and the phrase of 5:6 that also ended 5:10 stands again, {r(6,20,6,9)} (MEASURED),"),
 ('"The quotation of 6:14 is one step in the argument and its blessing words are not taken up in the comment, so the unit is typed as exposition (INFERRED).",',
  '"The comment of 6:15-6:20 takes up the oath and not the words of blessing, so the unit is typed as exposition (INFERRED).",\n  "The verb for blessing, G2127, stands at 6:14 and next at 7:1, 7:6 and 7:7 (MEASURED), where Abraham is blessed by Melchizedek (INFERRED).",'),
 ('["G1860","G1861","G3660","G3727","G3173","G0276","G1680","G2902","G3198","G5010"]','["G1860","G1861","G3660","G3727","G3173","G0276","G1680","G2127","G3198","G5010"]'),
])
