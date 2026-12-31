import json, sys
sys.dont_write_bytecode = True
from c1_common import *
finds = [
 "ἀριθμός (number): RP 4:4 5:36 6:7 11:21 (5:36 is inside Gamaliel's speech).",
 "first-person plural resumes here after none in RP from 20:16 to 20:38 (MEASURED, s03; narrator use INFERRED)",
 "28:16 arrival in Rome; the last first-person plural verb (MEASURED, s03)",
 "\"Judea and Samaria\" co-occur only at 1:8 and 8:1",
 "the stem διακονι- at 11:29 and 12:25 makes an inclusio with the famine mission (MEASURED)",
 "the same: RP 15:33 ends RP 15:33 «",
 "and RP 15:35 opens RP 15:35 «",
 "\"end of the earth\" occurs only at 1:8 and 13:47 (MEASURED)",
 "The two Greek witnesses divide eight adjacent pairs differently",
 "membership defect reported (13:36 in, 2:47 out; see phase0_defects)",
]
print(wjson("finds.json", finds))
