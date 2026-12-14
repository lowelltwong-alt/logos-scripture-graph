# Zephaniah writer (zeph_writer_a1): row content loader. Mini-language (expanded and verified by build.py):
#   {w C.V|text}        exact WEB substring of that Zephaniah verse, rendered with its web: cite
#   {h C.V|a:b}         Hebrew tokens a..b-1 (0-based slice) of that verse's MT line in Zeph_work.txt, with its oshb: cite
#   {hw C.V|a:b|text}   both
#   {xw Book.C.V|text}  exact WEB substring of a verse of another book (raw WEB zip), with its web: cite
#   {xh Book.C.V|a:b}   Hebrew tokens of a verse of another book rebuilt from the pinned OSHB XML (MT numbering)
#   {q C.V}             the qere (read form) of the one ketiv/qere site of that verse, from the OSHB note
#   {r C.V} / {r C.V-C.V}  plain reference
#   @@STATS@@           book-level layer statistics computed by build.py
# WEB and MT verse numbers are identical in Zephaniah. No Hebrew and no curly double quotation mark is typed in the row files.
import os
HERE=os.path.dirname(os.path.abspath(__file__))
PARTS=('rows_p1.py','rows_p2.py','rows_p3.py')
PARENTS={
 'PA':"PA (Title and the day of Yahweh against Judah and Jerusalem: the sweeping away, the day of the sacrifice, the search of the city, the great day of wrath, 1:1-1:18)",
 'PB':"PB (The summons to seek Yahweh before the day, and the sayings against the nations: Philistia, Moab and Ammon, Cush, Assyria with Nineveh, 2:1-2:15)",
 'PC':"PC (Jerusalem: the woe on the city with its sentence, the purified peoples and the humble remnant, the call to rejoice, and the promise of gathering, 3:1-3:20)",
}
ROWS=[]
def row(**kw): ROWS.append(kw)
SRC_TEXT=''
for _p in PARTS:
    _t=open(os.path.join(HERE,_p),encoding='utf-8').read()
    SRC_TEXT+=_t
    exec(compile(_t,_p,'exec'))
