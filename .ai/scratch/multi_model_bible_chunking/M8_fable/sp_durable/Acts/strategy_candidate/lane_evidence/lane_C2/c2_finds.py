"""Lane C2: exact find/replace pairs for the md (book_strategy_Acts.a1.md). Imported by c2_stageB_measure.py and c2_gen_stageB.py."""
FINDS = {
 "D19_41": "  - The reaction or interruption opens the next row in the same parent.",
 "C5": "the retellings 11:4-17, 22:6-16 and 26:12-18 are speech rows of their own parents.",
 "XTRAD": "Without those pins it reaches rung 1 only. It is then recorded as one correlated voice with the floor lanes, and a 2-1 split is never reported as a majority.",
 "R2": "Every quotation carries its witness name, and each brief carries the attribution lines of §3.",
 "R3": "A required field with a factual sentence and no tier word is a defect, not a note (C10).",
 "R4": "A span never starts or ends on 8:37, 15:34 or 24:7, and token rules follow §3.",
 "R6": "A contested reading (§4) is reported neutrally and attributed to its tradition; a row never adjudicates one, and none moves a seam.",
 "R7": "   - every mark relevant to its span: the mark on its first verse, every interior mark, and the mark on the verse after its last (C13);\n   - every SBLGNT sign verse in its span;\n   - every zone verse and every verse-division shift it holds.",
 "R8": "8. **No placeholders.** No row field holds a placeholder (C11).",
 "R9": "9. **Unquoted runs.** No run of consecutive witness words stands unquoted (C12).",
 "REC": "Each is reported neutrally and attributed to its tradition, and none is adjudicated or allowed to move a seam:",
 "W08": "- **Larger parts for longer runs of narrative:** W02, W05 and W08 carry more verses but fewer cruxes.",
 "S7_72": "The 7:2 address is mid-verse (row opens at 7:2).",
 "C3P": "  - Pattern: 4:1, 10:44, 22:22 and 26:24 (the interruptions) are each the first verse of a row.",
}
REPLACES = {
 "D19_41": "  - The reaction or interruption opens the next row in the same parent. Exception: 19:40 and 19:41 always share one row, because SBLGNT prints 19:41's words at the end of its own 19:40, so a row seam between them would fall inside an SBLGNT verse.",
 "C5": "the retold portions of 11:4-17, 22:6-16 and 26:12-18 fall in speech rows of their own parents; where each retelling's rows begin and end is argued by the rows from the speech's own signals and is not fixed here.",
 "XTRAD": "Without those pins it reaches rung 1 only. It is then recorded as one correlated voice with the floor lanes, and a 2-1 split is never reported as a majority. With or without those pins, Luke's text and the Pauline letters stay metadata in prose: never boundary evidence or counterevidence for an Acts seam, and the 1:1-14 overlap with Luke is disclosed, never measured.",
 "R2": "Every quotation carries its witness name, and each brief carries these attribution lines: Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation. World English Bible (WEB); its attribution terms travel with any quotation.",
 "R3": "A required field with a factual sentence and no tier word is a defect, not a note. A negative claim (\"no mark here\") is MEASURED only when a named sweep checked the span, and INFERRED otherwise. The presence of a mark is EXTRACTED; what the mark shows is INFERRED. Acts has no language zone, so a language-zone claim is a defect.",
 "R4": "A span never starts or ends on 8:37, 15:34 or 24:7. A web: token never names 8:37, 15:34 or 24:7; an rp: token never names 8:37 or 15:34; an sbl: token never names 8:37, 15:34, 19:41, 24:7 or 28:29. No row seam falls between 19:40 and 19:41, because SBLGNT prints 19:41's words at the end of its own 19:40.",
 "R6": "A contested reading is reported neutrally and attributed to its tradition; a row never adjudicates one, and none moves a seam. The contested readings are those at 2:38-39 and the household baptisms (16:15, 16:33); 2:1-4, 8:14-17, 10:44-46 and 19:1-7; 1:15-26 and 14:23; 6:1-6; 15:1-29; 20:7; 20:17 and 20:28; 13:48; 2:42-47 and 4:32-35; 5:1-11; 3:21; and 17:22-31.",
 "R7": "   - every mark relevant to its span: the mark on its first verse, every interior mark, and the mark on the verse after its last;\n   - every SBLGNT sign verse in its span;\n   - every zone verse it holds (19:41, 24:6, 24:7, 24:8, 28:29) and every verse-division shift pair it holds (2:10/2:11, 2:47/3:1, 3:19/3:20, 5:39/5:40, 13:32/13:33, 13:38/13:39, 24:18/24:19, 25:7/25:8), disclosing both witnesses' division by slicing.",
 "R8": "8. **No placeholders.** No row field holds a placeholder: TBD, TODO, XXX, ???, an angle-bracket or brace placeholder, or a bare ellipsis standing for omitted evidence.",
 "R9": "9. **Unquoted runs.** No run of consecutive witness words stands unquoted: 4 consecutive Greek skeleton words, or 6 consecutive English words (lower-cased, punctuation stripped, a hyphenated word counted as one), compared with the row's own span and every verse the field cites; both lengths are ASSUMED until the tool's must-fail fixtures calibrate them.",
}
