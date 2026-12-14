from common import *
a,b=int(sys.argv[1]),int(sys.argv[2])
lo=vs(rows[a-1]['span'])[0]-3; hi=vs(rows[b-1]['span'])[1]+3
lo=max(lo,0); hi=min(hi,len(VL)-1)
bounds={}
for i in range(a-1,b):
    s,e=vs(rows[i]['span']); bounds[s]=i+1

for i in range(lo,hi+1):
    v=VL[i]
    print('--- ROW %03d STARTS ---'%bounds[i] if i in bounds else '', end='')
    if i in bounds: print()
    print(v[4:],RP[v]); print('   WEB:',WEB.get(v))
