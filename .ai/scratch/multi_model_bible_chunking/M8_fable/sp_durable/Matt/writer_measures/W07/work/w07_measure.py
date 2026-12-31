# phrase sweep on skeleton tokens over both Greek witnesses: a contiguous token run taken from an RP verse by index words
from common import *
def toks(t): return m.skeleton(t).split()
RT={v:toks(t) for v,t in rp.items()}; ST={v:toks(t) for v,t in sbl.items()}
def find(q,T):
    n=len(q); return ["%d:%d"%v for v in order if v in T and any(T[v][i:i+n]==q for i in range(len(T[v])-n+1))]
def stem(q,T): return ["%d:%d"%v for v in order if v in T and any(t.startswith(q) for t in T[v])]
Q=["ωρας εκεινης","τη ωρα εκεινη","κατ ιδιαν","μικρων τουτων","των μικρων τουτων","μειζων","εν τη βασιλεια των ουρανων","εν μεσω αυτων","λεγω δε υμιν","απ αρχης","τας χειρας","ελυπηθησαν σφοδρα","εφοβηθησαν σφοδρα","τοτε συνηκαν","τοτε προσελθων","τοτε προσελθοντες","προσελθοντες οι μαθηται","οι μαθηται","μηδενι","πατρος μου του εν ουρανοις","του πατρος υμων του εν ουρανοις","τι υμιν δοκει","τι σοι δοκει","ορατε","ουτως και","ουτως","δια τουτο","δυο η τρεις","τους λογους τουτους","μετηρεν","παλιν","ο δυναμενος χωρειν χωρειτω","ουκ ηδυνηθησαν","ηδυνηθημεν","ανηρ","και ιδου","ετι αυτου λαλουντος","αναστρεφομενων","ελθοντων","δε αυτων","του ορους","εις ορος","αφησω","αφητε","τω αδελφω","τουτο δε","πειραζοντες","εξελθων","και προσηλθον","μεθ ημερας εξ","ος εαν","ος αν","ος δ αν","οστις"]
for q in (sys.argv[1:] or Q):
    a,b=find(toks(q),RT),find(toks(q),ST)
    f=lambda l:" ".join(l) if len(l)<26 else "%d verses"%len(l)
    print(q,"| RP",len(a),f(a),"| SBL","same" if a==b else "%d %s"%(len(b),f(b)))
