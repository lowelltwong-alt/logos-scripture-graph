# LXC (rom_lexical_confirm_lxc_a1#e1, claude-opus-5-5, grader_fallback OW-25) - verdict: NOT_CONFIRMED (1 blocking, 2 minor)
Inputs: 18/18 pinned digests MATCH (ledger exact, no prefix case). Brief be6715fae103 MATCH. OW-36 read at ledger 3412-3434.
1 HELD: v2's L2/PB inserts = LX2's patched copy (rebuilt here from v1 by its three edits: sha df6922379b03 exact) + rule 10.
  LX2 D1/D3/D4/D5 are byte-exact in L2 and PB. In PBB, D3-D5 are exact and D1's sentence gives way to the PBB variant.
  LX1-D2's other_letter sentence equals LX2-D4's apart from the line wrap. Its ambiguous_by_letter rule is rule 10, reworded
  in the ruling's words. Dropped: LX1-D1's L2/PB wording, which LX2-D1 supersedes, plus LX2-D2 and LX2-D6, which gave no text.
  ADDED BEYOND (LXC-D2, minor): PBB rule 1 now ends 'never the extract's wrapper fields'. The status does not disclose it.
2 BLOCKING LXC-D1: rule 1 'Every field carries its own tier, src and key' is false on the products, in all 3 inserts.
  twin/aligned 14265 each carry no src or key; parse_code 14265 and edition_word 14265 carry no key; sbl lemma 7055 no key.
  67 strongs and 7 parse_decoded fields carry no src or key. lexeme_keys and contested_keys are bare lists with no tier.
  Every field object does carry a tier. The same text was in v1, and both checkers held rule 1.
  MINOR LXC-D3: the L2/PB preface gives lemma MEASURED alignment/twin fields; it has none (sbl Strong's INFERRED 6988).
  The other statements I could measure hold: ASSUMED 18 sbl, HEB 7, other_letter 29, contested 61 in no concordance row,
  3 orphan keys only under see_also, ambiguous_by_letter 430 items, lexicon text whole by its own sha, 0 row-level tiers.
3 HELD: PBB's table (builder 918-927) has no tier column; v2's PBB claims none (row-level tiers 0; 'table above' 0 times).
4 HELD: lexical_pins v1 == v2 (deep and byte segment); the 3 digests equal the products on disk.
5 HELD (reasoned, NO git): '*' + '!.gitignore' ignores lex_<scope>.jsonl, keeps .gitignore (not: tracked, -f, ignored parent).
Exact corrections for D1-D3: 4 anchored edits, patched copy 20143662b62c (in OUT).
E-19: I ran no listing, no glob, no recursive search and no existence check. No git, receipt, registry or SP/M8 write.
