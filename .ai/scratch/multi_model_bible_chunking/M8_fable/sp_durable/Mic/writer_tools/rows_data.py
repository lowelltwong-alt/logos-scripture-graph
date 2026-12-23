# Micah writer (mic_writer_a1): row content loader. Mini-language (expanded and verified by build.py):
#   {w C.V|text}        exact WEB substring of that Micah verse (WEB numbering), rendered with its web: cite
#   {h C.V|a:b}         Hebrew tokens a..b-1 (0-based slice) of that verse's MT line in Mic_work.txt, with its oshb: cite (MT numbering)
#   {hw C.V|a:b|text}   both
#   {xw Book.C.V|text}  exact WEB substring of a verse of another book (raw WEB zip), with its web: cite
#   {xh Book.C.V|a:b}   Hebrew tokens of a verse of another book rebuilt from the pinned OSHB XML
#   {q C.V}             the qere form at that verse, sliced from the pinned OSHB Mic.xml
#   {r C.V} / {r C.V-C.V}  plain reference in WEB numbering; inside the zone the generator adds the MT number
#   @@STATS@@           book-level layer statistics computed by build.py
# All C.V keys are WEB numbering. No Hebrew and no curly double quotation mark is typed in the row files.
import os
HERE=os.path.dirname(os.path.abspath(__file__))
PARTS=('rows_p1.py','rows_p2.py','rows_p3.py')
PARENTS={
 'PA':"PA (Title; Yahweh's descent in judgment on Samaria and Judah, the lament over the towns, the woe, the dispute and the remnant gathered, 1:1-2:13)",
 'PB':"PB (The heads and the prophets indicted, and Zion ploughed, 3:1-3:12)",
 'PC':"PC (Zion in the latter days: the nations at the mountain, the remnant, the three 'now' sayings, the ruler from Bethlehem and the purge, {r 4.1-5.15})",
 'PD':"PD (Yahweh's case against his people, the sentence on the city and the lament over a faithless society, 6:1-7:7)",
 'PE':"PE (The closing liturgy: Zion's trust, the promise of the day, the prayer and the hymn, 7:8-7:20)",
}
ROWS=[]
def row(**kw): ROWS.append(kw)
SRC_TEXT=''
for _p in PARTS:
    _t=open(os.path.join(HERE,_p),encoding='utf-8').read()
    SRC_TEXT+=_t
    exec(compile(_t,_p,'exec'))
