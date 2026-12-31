# Luke: questions for the Fable end review that name no single passage

Added by the Luke orchestrator (claude-opus-5-5) on 2026-12-21. None of these holds up the close or moves a boundary. Not shown to either blind reader.
The questions about single passages are in `routed_items.v1.jsonl`.

## Wording

1. **The attribution sentence for the English text.** The device notes of all 149 rows end with "World English Bible (WEB); its attribution
   terms travel with any quotation" (counted by script on `close/rows_final.v6.jsonl`). The campaign's attribution file,
   `M8_fable/SOURCE_TEXT_ATTRIBUTION.md`, says at line 40 that the WEB is in the public domain. Lines 44-46 give a trademark notice: if the text
   is changed, it is not to be called the World English Bible. Lines 48-51 say that the cleaned views of the WEB used in this work are therefore
   not presented as "the World English Bible". So the WEB has no attribution terms of its own, and the cleaned text is not to carry its name
   unqualified. How should the rows word it? In 36 of the 149 rows the sentence also runs on from the sentence about the Greek witnesses
   with no full stop, as in M8-Luke-072; in 80 it stands on its own line and in 33 after a full stop.
   Found by the last confirm reader of 072 (L2), which could not tell from its papers whether the statement was true (its statement D6), and
   checked by script: `review/r1/confirm_last_2/L2/script_checks.v1.json`, D6_licence. The Greek editions' licences hold by their own files
   (RP: the Unlicense; SBLGNT: CC BY 4.0). The attribution file names neither Greek edition: across its lines there is no hit for Robinson,
   Pierpont, Byzantine, SBL, Unlicense or Greek. That file is the campaign's, not Luke's to change, and the gap was reported to the
   coordinating session.
