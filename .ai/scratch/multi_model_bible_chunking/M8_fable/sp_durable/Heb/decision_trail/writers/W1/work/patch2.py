W=r"C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_w\lane_W1_e2\work\gen_rows.py"
s=open(W,encoding="utf-8").read()
a='return "“" + s + "”" +'; assert s.count(a)==1; s=s.replace(a,"return '\"' + s + '\"' +")
a='r"“([^”]*)” \\(((?:rp|sbl):Heb[^)]*)\\)"'; assert s.count(a)==1,s.count(a); s=s.replace(a,"""r'\\\\"([^"]*)\\\\" \\(((?:rp|sbl):Heb[^)]*)\\)'""")
open(W,"w",encoding="utf-8",newline="\n").write(s)
