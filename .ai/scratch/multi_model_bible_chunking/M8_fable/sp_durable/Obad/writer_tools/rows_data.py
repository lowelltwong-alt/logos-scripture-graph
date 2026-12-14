# Obadiah writer (obad_writer_opus_a1): row content loader. Mini-language (expanded and verified by build.py):
#   {w C.V|text}        exact WEB substring of that Obadiah verse, rendered with its web: cite
#   {h C.V|a:b}         Hebrew tokens a..b-1 of that verse's MT line in Obad_work.txt, rendered with its oshb: cite
#   {hw C.V|a:b|text}   both
#   {jw C.V|text}       exact WEB substring of a Jeremiah verse (raw WEB zip), rendered with its web:Jer cite
#   {jh C.V|a:b}        Hebrew tokens of a Jeremiah verse rebuilt from the pinned OSHB Jer.xml
#   {r C.V} / {r C.V-C.V}  plain reference
#   @@QERE@@            the qere form at 1:11, sliced from the pinned OSHB Obad.xml
#   @@STATS@@           book-level layer statistics computed by build.py
# No Hebrew and no curly double quotation mark is typed in the row files.
import os
HERE=os.path.dirname(os.path.abspath(__file__))
PARTS=('rows_p1.py',)
PARENTS={
 'PA':"PA (Edom brought down, and indicted for the day of Jerusalem's disaster, 1:1-1:14)",
 'PB':"PB (The day of Yahweh on all the nations, and the kingdom on Mount Zion, 1:15-1:21)",
}
ROWS=[]
def row(**kw): ROWS.append(kw)
SRC_TEXT=''
for _p in PARTS:
    _t=open(os.path.join(HERE,_p),encoding='utf-8').read()
    SRC_TEXT+=_t
    exec(compile(_t,_p,'exec'))
