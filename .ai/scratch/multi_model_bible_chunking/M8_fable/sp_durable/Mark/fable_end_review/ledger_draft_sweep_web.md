## E-?? (2026-12-09) - CAMPAIGN TOOLS: sweep.py --web COMPARED A NORMALISED QUERY WITH UNNORMALISED WEB TEXT

(Draft by the Mark orchestrator for the next ledger window. Number assigned at append time, after a fresh scan; never typed in advance.)

- WHAT: tools/sweep.py --web builds its needle with norm_english but tests `needle in d["clean"].lower()`, so a query with an apostrophe, a curly quote or a dash can match nothing. MEASURED: Rom/tools/sweep.py --web "God's" gives 0; Rom_web_clean.txt has 110 lines with a curly apostrophe.
- WHERE: the same line in 14 installed sweep.py files (1Cor, Acts, Dan, Eccl, Ezek, Heb, Isa, Jer, John, Lam, Matt, Prov, Rom, Song).
- FOUND BY: Mark lane T2 (port of the Romans toolkit), measured by the Mark orchestrator; routed by the M8 orchestrator to the live books.
- BLAST RADIUS (MEASURED, read-only, 10 closed books): 688 sweep citations in the shipped chunk files; 13 WEB-phrase candidates; 0 with a trigger character in the query; 0 counts changed by the fix. Candidate file: sp_durable/Mark/fable_end_review/sweep_web_defect_closed_books.v1.json sha256 6a4350c4041df74afbeb35bdd71d956c39a7d79a9a12fe642e3609ab3e14e079.
- ROOT CAUSE: the normaliser was applied on one side of a comparison only; no self-test exercised a punctuated WEB query. Inherited through every port since the tool's origin.
- CONTROL: compare like with like (normalise both sides); every --web self-test includes a punctuated query that must match; Mark's port carries both.
- LIMITS: the rows do not record their queries (heuristic classing); only the shipped chunk files were read.
