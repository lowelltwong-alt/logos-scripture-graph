p='c.py'; s=open(p,encoding='utf-8').read()
old = '''(\\d+) "([^"]+)"', blob):'''
new = '''(\\d+) \\\\"([^"\\\\]+)\\\\"', blob):'''
assert s.count(old)==1; s=s.replace(old,new)
open(p,'w',encoding='utf-8',newline='\n').write(s)
