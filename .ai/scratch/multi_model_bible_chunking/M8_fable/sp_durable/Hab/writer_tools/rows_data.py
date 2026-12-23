# Habakkuk writer (hab_writer_a1): row content loader. Mini-language (expanded and verified by build.py):
#   {w C.V|text}        exact WEB substring of that Habakkuk verse, rendered with its web: cite
#   {h C.V|a:b}         Hebrew tokens a..b-1 (0-based slice) of that verse's MT line in Hab_work.txt, with its oshb: cite
#   {hw C.V|a:b|text}   both
#   {xw Book.C.V|text}  exact WEB substring of a verse of another book (raw WEB zip), with its web: cite
#   {xh Book.C.V|a:b}   Hebrew tokens of a verse of another book rebuilt from the pinned OSHB XML (MT numbering)
#   {q C.V}             the qere (read form) of the one ketiv/qere site of that verse, from the OSHB note
#   {r C.V} / {r C.V-C.V}  plain reference
#   @@STATS@@           book-level layer statistics computed by build.py
# WEB and MT verse numbers are identical in Habakkuk. No Hebrew and no curly double quotation mark is typed in the row files.
import os
HERE=os.path.dirname(os.path.abspath(__file__))
PARTS=('rows_p1.py','rows_p2.py','rows_p3.py')
PARENTS={
 'PA':"PA (The oracle that Habakkuk saw, first part: title, first complaint, Yahweh's reply about the Chaldeans, second complaint, the watch and the answer about the vision, 1:1-2:5)",
 'PB':"PB (The five woe sayings against the plunderer, 2:6-2:20; in WEB's punctuation they stand inside the speech of Yahweh that opens at 2:2 in PA and closes at 2:20)",
 'PC':"PC (The prayer of Habakkuk: title and petition, the coming of God from the south, the address to Yahweh the warrior, the response of fear and trust with the closing musical note, 3:1-3:19)",
}
ROWS=[]
def row(**kw): ROWS.append(kw)
SRC_TEXT=''
for _p in PARTS:
    _t=open(os.path.join(HERE,_p),encoding='utf-8').read()
    SRC_TEXT+=_t
    exec(compile(_t,_p,'exec'))
