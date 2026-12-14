# Jonah writer (jonah_writer_opus_a1): row content loader. Mini-language (expanded and verified by build.py):
#   {w C.V|text}        exact WEB substring of that Jonah verse (WEB numbering), rendered with its web: cite
#   {h C.V|a:b}         Hebrew tokens a..b-1 of that verse's MT line in Jonah_work.txt, rendered with its
#                       oshb: cite in MT numbering (zone verses also carry the WEB number)
#   {hw C.V|a:b|text}   both
#   {xw Joel C.V|text}  exact WEB substring of a Joel verse (raw WEB zip)
#   {xh Joel C.V|a:b}   Hebrew tokens of a Joel verse rebuilt from the pinned OSHB Joel.xml
#   {r C.V} / {r C.V-C.V}  plain reference in WEB numbering; zone references gain "(MT ...)"
#   @@STATS@@           book-level layer statistics computed by build.py
# No Hebrew and no curly double quotation mark is typed in the row files.
import os
HERE=os.path.dirname(os.path.abspath(__file__))
PARTS=('rows_p1.py',)
PARENTS={
 'PA':"PA (The first commission: Jonah's flight, the storm, and the fish, {r 1.1-2.10})",
 'PB':"PB (The second commission: Nineveh spared, and Yahweh's question to Jonah, {r 3.1-4.11})",
}
ROWS=[]
def row(**kw): ROWS.append(kw)
SRC_TEXT=''
for _p in PARTS:
    _t=open(os.path.join(HERE,_p),encoding='utf-8').read()
    SRC_TEXT+=_t
    exec(compile(_t,_p,'exec'))
