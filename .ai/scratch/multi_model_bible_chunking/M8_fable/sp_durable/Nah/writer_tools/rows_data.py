# Nahum writer (nah_writer_a1): row content loader. Mini-language (expanded and verified by build.py):
#   {w C.V|text}        exact WEB substring of that Nahum verse (WEB numbering), rendered with its web: cite
#   {h C.V|a:b}         Hebrew tokens a..b-1 (0-based slice) of that verse's MT line in Nah_work.txt, with its oshb: cite (MT numbering)
#   {hw C.V|a:b|text}   both
#   {xw Book.C.V|text}  exact WEB substring of a verse of another book (raw WEB zip), with its web: cite
#   {xh Book.C.V|a:b}   Hebrew tokens of a verse of another book rebuilt from the pinned OSHB XML
#   {r C.V} / {r C.V-C.V}  plain reference in WEB numbering; inside the zone the generator adds the MT number
#   @@STATS@@           book-level layer statistics computed by build.py
# All C.V keys are WEB numbering. No Hebrew and no curly double quotation mark is typed in the row files.
import os
HERE=os.path.dirname(os.path.abspath(__file__))
PARTS=('rows_p1.py','rows_p2.py')
PARENTS={
 'PA':"PA (Title; the hymn to the avenging God; the words about the plot, to the afflicted and to the oppressor; the herald of peace, {r 1.1-1.15})",
 'PB':"PB (The assault on Nineveh, the taunt over the lions' den and Yahweh's challenge, {r 2.1-2.13})",
 'PC':"PC (The woe on the city of blood, the precedent of No-Amon, the mock call to prepare for siege and the last word to the king of Assyria, 3:1-3:19)",
}
ROWS=[]
def row(**kw): ROWS.append(kw)
SRC_TEXT=''
for _p in PARTS:
    _t=open(os.path.join(HERE,_p),encoding='utf-8').read()
    SRC_TEXT+=_t
    exec(compile(_t,_p,'exec'))
