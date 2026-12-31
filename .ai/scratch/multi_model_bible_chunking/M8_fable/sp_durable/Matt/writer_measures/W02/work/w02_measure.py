# phrase sweeps over the whole of Matthew in both witnesses; every "(MEASURED: w02_measure.py)" claim in the rows rests on a line printed here
from w02_lib import *
Q=[(5,1,"idon de tous ochlous"),(5,3,"auton estin e basileia ton ouranon"),(5,13,"umeis este to"),(5,17,"me nomisete oti elthon"),
(5,21,"ekousate oti errethe tois archaiois"),(5,27,"ekousate oti errethe"),(5,31,"errethe de"),(5,33,"palin ekousate"),(5,22,"ego de lego umin"),
(5,27,"ou moicheuseis"),(5,29,"sumpherei gar soi"),(5,29,"kai bale apo sou"),(5,43,"agapeseis ton plesion sou"),(6,1,"pros to theathenai"),(6,4,"o pater sou o blepon"),
(6,4,"en to krupto"),(6,4,"en to phanero"),(6,10,"genetheto to thelema sou"),(7,16,"apo ton karpon auton epignosesthe autous"),
(7,19,"dendron me poioun karpon kalon ekkoptetai kai eis pur balletai"),(7,24,"tous logous toutous"),(7,12,"panta oun osa"),(7,28,"exeplessonto"),
(7,28,"epi te didache autou"),(4,25,"ekolouthesan auto ochloi polloi"),(7,21,"kurie kurie"),(5,32,"moichasthai"),(5,34,"mete"),(7,12,"o nomos kai oi prophetai")]
for c,v,k in Q:
    q=g(c,v,k,RP); r,s=sweep(q); print("%d:%d %s [%s] RP n=%d: %s%s"%(c,v,k,q,len(r.split()),r," | SBL same" if r==s else " | SBL n=%d: %s"%(len(s.split()),s)))
