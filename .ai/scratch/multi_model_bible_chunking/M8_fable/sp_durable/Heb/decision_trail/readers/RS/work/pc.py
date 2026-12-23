import subprocess,sys,re
from common import skel
L=r'C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\lexical\lexical_layer.py'
v=sys.argv[1]; forms=[skel(x) for x in sys.argv[2:]]
p=subprocess.run(['python','-B',L,'--book','Heb','verse',v],capture_output=True,text=True,encoding='utf-8')
sec=''
for l in p.stdout.split('\n'):
    if l.startswith('== '): sec=l[3:6].strip(': '); continue
    m=re.match(r'\[(\d+)\] (\S+) \| .*?\| ([^|]*?) = (.*?)\[',l)
    if m and skel(m.group(2)) in forms:
        print(v,sec,m.group(2),m.group(3),m.group(4)[:110])
