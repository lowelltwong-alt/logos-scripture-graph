# W5-007, 9:13-9:21: what the first judge decided on this row

finding: L1-W5-010
by: L1
kind: CONCERN
field: boundary_rationale
objection:
  - W5-007 calls the slice μετενόησαν (rp:Rev.9.20) 'their refusal', but the negation stands outside the slice: Rev_rp.txt 9:20 reads οὐ μετενόησαν (rp:Rev.9.20), and Rev_sbl.txt 9:20 reads ⸀οὐδὲ μετενόησαν (sbl:Rev.9.20) at a sign (pmarks_Rev.json sbl_variant_sites Rev.9.20; 9:20 is in rp_sbl_differences).
  - s05_verify.py: the negated slice is byte in RP and collates 'none' in SBLGNT, so a quotation that carries the negation discloses the SBLGNT wording under book_strategy_Rev.md section 8 rule 10.
disposition: fixup_order
reason: Upheld. The quoted word alone means the opposite of the gloss set on it (extract: G3340, TBESG gloss column "to repent", REPORTED); the negative before it is the refusal and the witness difference.

finding: L1F-W5-007
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - W5-007 strongest_rejected_alternative, rival one: the sentence ends ", so it stays under the sixth sounding, and rev_device_inventory.json lists no family at 9:20 (EXTRACTED)." The conclusion 'so it stays under the sixth sounding' is the row's inference and the reason the cut 9:19/9:20 is refused; it stands under EXTRACTED (s03_flags_tiers.py).
  - The denial holds: no *_PAIRS family of rev_device_inventory.json holds 9:20 (s02_checks.py: families in span = 9:13 only).
disposition: fixup_order
reason: Upheld. The row's conclusion stands under EXTRACTED beside an inventory denial.

finding: L2-W5-005
by: L2
kind: CONCERN
field: boundary_rationale
objection:
  - W5_rows.jsonl line 7, boundary_rationale: "their refusal μετενόησαν (rp:Rev.9.20)" glosses the bare verb as the refusal
  - layer: rp:Rev.9.20:13 lexeme key G3340 (strongs REPORTED, A:REV.csv), TBESG gloss column 'to repent' (REPORTED, C:TBESG); the layer's sense of the quoted word is the opposite of a refusal
  - Rev_rp.txt Rev.9.20 word 12 is the negative that makes the refusal and word 13 is the quoted verb; Rev_sbl.txt Rev.9.20 word 12 carries a critical sign and differs from RP's word after the skeleton (pmarks_Rev.json sbl_variant_sites Rev.9.20; s02_dossier.py diff table)
  - the row quotes around the variant word and so states the refusal on a word that does not carry it; the correction quotes RP's two words and discloses SBLGNT's
disposition: fixup_order
reason: Upheld; see L1-W5-010.

finding: L2O-W5-007
by: L2O
kind: DEFECT
field: boundary_rationale
objection:
  - Rev_rp.txt Rev.9.20: οὐ μετενόησαν ; Rev_sbl.txt Rev.9.20: ⸀οὐδὲ μετενόησαν
  - The row offers the verb alone as 'their refusal'. The verb alone says the opposite: extract row rp:Rev.9.20:13 is lexeme G3340, and Abbott-Smith (K_AS_STRONG, REPORTED) glosses it to repent; the refusal is in the negative before it
  - The dropped word is also the witness difference: RP has the simple negative and SBLGNT, under a sign, another form. Nothing in the row discloses it beyond the bare sign list, so section 8 rule 10 is missed by the clipping
disposition: fixup_order
reason: Upheld; see L1-W5-010.
