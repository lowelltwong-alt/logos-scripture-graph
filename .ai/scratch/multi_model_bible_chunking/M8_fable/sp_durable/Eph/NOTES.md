# Ephesians (lane A, book 4) — lean process notes

Task T738. Process LEAN_BOOK_PROCESS.v1. Closed 2026-12-09, 20 chunks over 155 WEB keys, chunks sha256 `83e5826a7bef3eebb699c1866556bdeaf05b7b420e717633685854cef097b71b`.

**First lane A book not written by Fable.** Fable hit its usage limit (resets 2026-12-14 14:00 UTC); the owner chose Opus to write and Sonnet to review and confirm (decision card, 2026-12-09 18:58 UTC). Rows carry `writer_model: claude-opus-5-5`.

| Step | Who | Result |
|---|---|---|
| 1 Raw-source check + strategy | orchestrator (claude-opus-5-5) | scan + coverage OK; `book_strategy/Eph.md`; staging `stage_eph.py`; no numbering zone; no `\wj` |
| 2 Writer | claude-opus-5-5, 2 parts (W1 1:1-3:21, W2 4:1-6:24) | 9+11 = 20 rows; builders in `writer/` |
| 3 Checks | `check_eph_rows.py`, `lean_quality_check` | coverage exact; 0 open sentence ends; 673 Greek quotes collate |
| 4 Independent full read | claude-sonnet-5-5 | 14 keep, 6 change: no boundary moved; 6 confidence ratings lowered (5 to medium_low, 1 high to medium); person-change overclaims at 3:19/20 and the SBLGNT verbless 5:22 disclosure |
| 5 Fix + confirm | Opus writer fix (sweep also corrected 014 and 020); Sonnet confirm | pass in one round (686 quotes collate) |
| 6 Close | `lean_close_book.py --lane A --next-book Phil --close` | 17/17 gates MET |

Batch audit 1 watch list (AUDIT_REPORT.md §4), checked at this close:
1. Size: median 160.5 WEB words, 7.75 verses per chunk (Fable lane A 130-136 words, ~6 verses). Inside the 100-170 band but at its top; Ephesians' long single Greek sentences (1:3-14, 1:15-23, 2:1-10, 3:1-13, 4:11-16, 6:14-20) drive it. Watch in Philippians.
2. Long Greek sentences: none cut; no continuation needed.
3. First word of each next row: every onset reviewed by the Sonnet reader; none opens with a dependent clause.
4. Confidence: after review 5 high (25%), 10 medium, 5 medium_low (25%), 0 low.
5. Fields: lane A fields plus `writer_model`, restored `observed_substrate_signals` (generated: RP close punctuation, WEB paragraph mark at onset), `strong_or_hebrew_tags_used` ([]), `candidate_hold_*` (null). `review_status` uses lane A's wording.
6. Evidence tags kept; 686 Greek quotes collate.
7. Reviewer independence: Opus wrote, Sonnet reviewed and confirmed.
8. Review change rate: no boundary moved (first Opus book). If Philippians also moves none, sample 10 rows of each before the next close.
