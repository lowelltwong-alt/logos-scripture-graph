# Amos writer a1: row content loader. Mini-language (expanded and verified by build.py):
#   {w C.V|text}        exact WEB substring of that verse, rendered with its web: cite
#   {h C.V|a:b}         Hebrew tokens a..b-1 of that verse's MT line, rendered with its oshb: cite
#   {hw C.V|a:b|text}   both
# No Hebrew and no curly double quotation mark is typed in the row files.
import os
HERE=os.path.dirname(os.path.abspath(__file__))
PARTS=('rows_p1.py','rows_p2.py','rows_p3.py','rows_p4.py')
PARENTS={
 'PA':"PA (Title, motto and the eight oracles on the nations, 1:1-2:16)",
 'PB':"PB (Words against Israel and Samaria, 3:1-4:13)",
 'PC':"PC (Dirge, calls to seek, and woes, 5:1-6:14)",
 'PD':"PD (Vision reports, the Bethel narrative and oracles of the end, 7:1-9:10)",
 'PE':"PE (Restoration, 9:11-9:15)",
}
ROWS=[]
def row(**kw): ROWS.append(kw)
SER=("Series census (MEASURED, writer_tools/check_claims.py over the Hebrew consonants): the numbered charge 'for three ... for four' stands in eight verses (1:3, 1:6, 1:9, 1:11, 1:13, 2:1, 2:4, 2:6), each time directly after the messenger formula. "
 "The fire sentence with the verb 'send' stands in six (1:4, 1:7, 1:10, 1:12, 2:2, 2:5) and with another verb in one (1:14); the Israel strophe has no fire sentence. "
 "A closing 'says Yahweh' with the verb of the opening formula ends four strophes (1:5, 1:8, 1:15, 2:3). Tyre, Edom and Judah have no closing formula. The Israel strophe ends on the other formula, the utterance formula (2:16).")
SRC_TEXT=''
for _p in PARTS:
    _t=open(os.path.join(HERE,_p),encoding='utf-8').read()
    SRC_TEXT+=_t
    exec(compile(_t,_p,'exec'))
