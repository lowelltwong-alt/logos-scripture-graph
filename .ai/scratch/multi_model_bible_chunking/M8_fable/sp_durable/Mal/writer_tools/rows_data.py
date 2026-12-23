# Malachi writer (mal_writer_a1, claude-opus-5-5): row content loader. Adapted from sp_durable/Zech/writer_tools/rows_data.py.
# Mini-language (expanded and verified by build.py):
#   {w C.V|text}        exact WEB substring of that Malachi verse (WEB numbering), rendered with its web: cite
#   {h C.V|a:b}         Hebrew tokens a..b-1 (0-based slice) of that verse's MT line in Mal_work.txt, with its oshb: cite (MT numbering)
#   {hw C.V|a:b|text}   both
#   {xw Book.C.V|text}  exact WEB substring of a verse of another book (raw WEB zip), with its web: cite
#   {xh Book.C.V|a:b}   Hebrew tokens of a verse of another book rebuilt from the pinned OSHB XML
#   {r C.V} / {r C.V-C.V}  plain reference in WEB numbering; inside the zone (WEB 4:1-6) the generator adds the MT number
#   @@STATS@@           book-level layer statistics computed by build.py
# All C.V keys are WEB numbering. No Hebrew and no curly double quotation mark is typed in the row files.
import os
HERE=os.path.dirname(os.path.abspath(__file__))
PARTS=[p for p in ('rows_p1.py','rows_p2.py','rows_p3.py') if os.path.exists(os.path.join(HERE,p))]
PARENTS={
 'PA':"PA (The heading of the book: a burden, the word of Yahweh to Israel by Malachi, {r 1.1})",
 'PB':"PB (The six disputations: Yahweh's love for Jacob, the priests who despise his name and the covenant of Levi, faithlessness among Judah, the God of justice and his messenger, return and the robbing of God, and the harsh words answered by the book of remembrance and the coming day, {r 1.2-4.3})",
 'PC':"PC (The closing charge: the law of Moses to be kept in mind, and Elijah sent before the day, {r 4.4-4.6})",
}
ROWS=[]
def row(**kw): ROWS.append(kw)
SRC_TEXT=''
for _p in PARTS:
    _t=open(os.path.join(HERE,_p),encoding='utf-8').read()
    SRC_TEXT+=_t
    exec(compile(_t,_p,'exec'))
