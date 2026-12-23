# Zechariah writer (zech_writer_a1, claude-opus-5-5): row content loader. Mini-language (expanded and verified by build.py):
#   {w C.V|text}        exact WEB substring of that Zechariah verse (WEB numbering), rendered with its web: cite
#   {h C.V|a:b}         Hebrew tokens a..b-1 (0-based slice) of that verse's MT line in Zech_work.txt, with its oshb: cite (MT numbering)
#   {hw C.V|a:b|text}   both
#   {xw Book.C.V|text}  exact WEB substring of a verse of another book (raw WEB zip), with its web: cite
#   {xh Book.C.V|a:b}   Hebrew tokens of a verse of another book rebuilt from the pinned OSHB XML
#   {q C.V|i}           the i-th qere (read form) of that verse, from the OSHB note
#   {r C.V} / {r C.V-C.V}  plain reference in WEB numbering; inside the zone (WEB 1:18-21, 2:1-13) the generator adds the MT number
#   @@STATS@@           book-level layer statistics computed by build.py
# All C.V keys are WEB numbering. No Hebrew and no curly double quotation mark is typed in the row files.
import os
HERE=os.path.dirname(os.path.abspath(__file__))
PARTS=[p for p in ('rows_p1.py','rows_p2.py','rows_p3.py','rows_p4.py','rows_p5.py') if os.path.exists(os.path.join(HERE,p))]
PARENTS={
 'PA':"PA (The dated call to return, eighth month of Darius's second year, 1:1-1:6)",
 'PB':"PB (The night visions of 24 Shebat and the oracles set among them: horsemen, horns and craftsmen, measuring line, the summons to the exiles, Joshua, lampstand and olive trees, flying scroll, woman in the ephah, four chariots, and the crowning, 1:7-6:15)",
 'PC':"PC (The question about fasting, fourth year of Darius, and the answers: the former prophets, the call to justice, and the ten sayings of the restoration of Zion, 7:1-8:23)",
 'PD':"PD (The first burden: the nations from Hadrach to Philistia, the coming king, the restoration of Judah and Ephraim, the felled cedars, and the shepherd sign-acts, 9:1-11:17)",
 'PE':"PE (The second burden: Jerusalem and the nations, the mourning for the pierced one, the fountain and the end of false prophecy, the struck shepherd, and the day of Yahweh, 12:1-14:21)",
}
ROWS=[]
def row(**kw): ROWS.append(kw)
SRC_TEXT=''
for _p in PARTS:
    _t=open(os.path.join(HERE,_p),encoding='utf-8').read()
    SRC_TEXT+=_t
    exec(compile(_t,_p,'exec'))
