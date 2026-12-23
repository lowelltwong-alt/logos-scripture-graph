# Haggai writer (hag_writer_a1, claude-opus-5-5): row content loader. Mini-language (expanded and verified by build.py):
#   {w C.V|text}        exact WEB substring of that Haggai verse, rendered with its web: cite
#   {h C.V|a:b}         Hebrew tokens a..b-1 (0-based slice) of that verse's MT line in Hag_work.txt, with its oshb: cite
#   {hw C.V|a:b|text}   both
#   {xw Book.C.V|text}  exact WEB substring of a verse of another book (raw WEB zip), with its web: cite
#   {xh Book.C.V|a:b}   Hebrew tokens of a verse of another book rebuilt from the pinned OSHB XML (MT numbering)
#   {q C.V}             the qere (read form) of the one ketiv/qere site of that verse, from the OSHB note
#   {r C.V} / {r C.V-C.V}  plain reference
#   @@STATS@@           book-level layer statistics computed by build.py
# WEB and MT verse numbers are identical in Haggai. No Hebrew and no curly double quotation mark is typed in the row files.
import os
HERE=os.path.dirname(os.path.abspath(__file__))
PARTS=('rows_p1.py','rows_p2.py','rows_p3.py')
PARENTS={
 'PA':"PA (The first dated word, sixth month, day one: the people's saying about the time, the call to consider their ways and build the house, and the response of leaders and people with its closing date, 1:1-1:15)",
 'PB':"PB (The second dated word, seventh month, day twenty-one: be strong and work, and the promise of the shaking of the nations and the latter glory of the house, 2:1-2:9)",
 'PC':"PC (The third dated word, ninth month, day twenty-four: the priests' ruling on holy and unclean, its application to the people, and the blessing from this day, 2:10-2:19)",
 'PD':"PD (The fourth word, the same day, to Zerubbabel: the overthrow of kingdoms and the signet ring, 2:20-2:23)",
}
ROWS=[]
def row(**kw): ROWS.append(kw)
SRC_TEXT=''
for _p in PARTS:
    _t=open(os.path.join(HERE,_p),encoding='utf-8').read()
    SRC_TEXT+=_t
    exec(compile(_t,_p,'exec'))
