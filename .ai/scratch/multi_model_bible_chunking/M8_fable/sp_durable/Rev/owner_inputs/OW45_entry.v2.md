## OWNER DIRECTIVE OW-45 (2026-12-09) - THE ORIGINAL-LANGUAGE LAYER (GREEK AND HEBREW), AND PERSISTENCE OF THE METHOD, ITS ITERATIONS AND THEIR REASONS, AND THE LESSONS

**Version 2 (2026-12-09).** Corrects the scope in time to W1-W10 (Fable audit finding F-03: all ten writer parts were written before the layer was installed) and the install state. Version 1 is kept at `sp_durable/Rev/owner_inputs/OW45_entry.md` (sha256 b6758808ea5859f105803b8d470d835bd7376f8b0be1cdce0017a89e304b36c4). In the ledger this entry follows OW-48: the Acts session appended OW-48 first, in a shared write window, and OW-45 to OW-47 kept the numbers Revelation's briefs already cited.

**Owner's words (TRANSCRIBED; copied by script from `sp_durable/Rev/owner_inputs/owner_words_2026-12-09.md`, sha256
7f8f4faae4f24a05c966d88bcb8d95552b61b909f5bba1762a87426ef73f48c1; spelling untouched; the bracketed context inside the file is the orchestrator's and is marked so there,
outside the owner's words).**

> These are Lowell's messages, copied exactly, spelling included. Nothing is corrected or paraphrased. Context in
> brackets is the orchestrator's, and is marked as such.
>
> [Context, orchestrator: the owner asked whether the campaign understands the Greek original words. The orchestrator
> answered that the models read the Greek, and that the Fable L2 lens on every part is the original-language lens. It
> also said that the staged Greek texts carry no lemma or parsing data, so grammatical claims rest on the models'
> knowledge at tier INFERRED. It recommended adding a parsed text as a method change at the book's close.]
>
> 1. "does this understand the greek origional words? or a sub agnet that does and shoudl it?"
>
> 2. "lets make those changes. you will have to find the files to down load and maesure they are safe."
>
> 3. "greek and hebrew grammare is veru importnat, and i undersstnad greek words can have meaning paragraph long in
>    english"
>
> 4. "plus how it was used back then"
>
> 5. "and how it is used in the bible. so the word of God shoudl interpertate the word of God. and be faifthfuk
>    that is incredavbly importnat"
>
> 6. "this all needs to be saved for later attemps and check on the bibl when we finish and maybe do this process agin.
>    easy to find hwo we did this our method and how our method improved over time during this run. this is mostly
>    about great quality work but geting the method of how to do thi and remember ing hwo we improved this and iderated
>    this and why for all that  becasue th chunkingprocess is the most improtnat thos e4lessons and to keep them
>    persistant"
>
> 7. "use some fable to look at that lat text block i sent to see of it woudl exicute all that. epecually the lesson
>    stuff."
>
> [Context, orchestrator: message 7 orders this check. "That last text block" is message 6. The checker judges whether
> the campaign's records, together with the orchestrator's draft plan, would execute everything message 6 asks,
> "especially the lesson stuff". Messages 1-5 are the order whose method and lessons message 6 says must be kept.]

**The owner's later choices of the same day (TRANSCRIBED).** They are in `sp_durable/Rev/owner_inputs/owner_decisions_2026-12-09.md`,
sha256 cf034f1abc7741ec513405f7c7574de955ddccda281f1f1ddbff84ca16c17f95, copied by script from CYCLE_STATE: the Greek file sets A to D and the Hebrew set E, each file
approved by name; the strategy re-versioned at Revelation's close; and a local checkpoint commit.

**OPERATIONAL READING (the orchestrator's reading, not the owner's words; correctable by the owner; append-only).**
1. Scope: Greek AND Hebrew; grammar as word-by-word parsing; the full range of a word's meaning; how the word was used
   in its own time; and how the Bible itself uses it, so that Scripture interprets Scripture.
2. Where this reading goes beyond the owner's words, it says so. Three points do:
   - (a) period literature and papyri as the source for use "back then": the owner named the use, not the sources;
   - (b) tying a Greek word to the Hebrew behind it;
   - (c) the order of weight between usage in the Bible, period usage and lexicon entries. The owner's words put
     Scripture interpreting Scripture first. That is the orchestrator's reading (INFERRED). The order between period
     usage and lexicon entries cannot be derived from his words: it is an OPEN QUESTION for the owner.
3. Faithfulness in tier terms, bound to OW-18:
   - a counted occurrence is MEASURED;
   - a lexicon entry is REPORTED;
   - a link made by a declared key is INFERRED, and so is any reading drawn from usage or grammar;
   - the layer never promotes a reading to a higher tier.

**Why now (REPORTED by the LPB ruling).** The staged witness texts carry no lemma or parsing data, so grammatical
claims rested at INFERRED. Method v9 line 987 records a book run with no morphology layer.

**Download and safety rule (binding).**
- Each file needs the owner's yes, given with its file name, source and size, and its licence.
- The upstream blob sha1 and size are copied from tool output (OW-43 a).
- UTF-8 text only, compared with the staged witness text.
- Each file gets a receipt with the fields of LPB-R05.
- This data is never pushed, so its receipt is the way back to it.

The instance behind the copy rule (REPORTED by LPB): the blob value first written for the parsed Revelation file
belonged to another file (CYCLE_STATE lines 1077-1081).

**Persistence rule (binding), element by element from the owner's message 6.**
- Four things are kept: the method; how it improved during this run; each iteration and why; the lessons.
- They serve three uses: later attempts; the check of the Bible at the end; doing the process again.
- They must be easy to find.

Controls (LPB):
- A lesson is logged at its landing, never deferred to the close.
- Each lesson-shaped CYCLE_STATE section ends with an L id, an E id or "no lesson, because".
- An OWED RECORDS list is kept.
- `M8_fable/START_HERE.md` is the front door, written by its generator with a staleness check.
- Private memory holds pointers only, never a carrier.
- The DAD owed range is counted from the ledger headings. REPORTED by LPB: 39 entries under 41 headings, with the
  cursor marked REPORTED.

**Scope in time.**
- The layer applies to Revelation's parts launched after it is installed, and to the L2 lens on every part.
- W1 to W10 (every writer part of Revelation), and every book closed earlier, ran without it. They go to the end-of-Bible queue, the Old Testament books
  under the Hebrew layer.
- Install state at version 2: installed at `sp_durable/Rev/lexical/` on 2026-12-09, after the Fable boss X1R2B ruled
  INSTALL_WITH_BYTE_FIXES and the blind Opus lane X1R2C CONFIRMED the two byte fixes. Install receipt sha256
  b0dec9dbb80ea959b06701f237aa2b68cdd52ac0800354c91376da01f9547ad9. MEASURED from the Phase 0 receipts and the install receipt.

**How the owner's message 7 (a Fable check of the plan) was carried out (MEASURED from the receipts and landed files).**
- `rev_persistence_check_lp1_a1` (claude-fable-5-2 (Agent model 'fable')): `Rev/phase0_landed/LP1/check_lp1.json` sha256 4f99b3d4074518927f8a365c0ebdf02d3cb4eaac84da9190d2fefe832c65e3ae; `Rev/phase0_landed/LP1/final_message.md` sha256 a65fdffff697c54dbe332ecd0e7746126569bcc082f26354c2b12d4d2d50b00b.
- `rev_persistence_check_lp2_a1` (claude-opus-5-5 (Agent model 'opus')): `Rev/phase0_landed/LP2/check_lp2.json` sha256 39f29dca1e0b3099e1613f07871895b84198e068f03f90140386a1f8a6d19075; `Rev/phase0_landed/LP2/final_message.md` sha256 3ed770cf65fd4f39b691de480c133927b7a323afa72ccea5c343a961caf5cf55.
- `rev_persistence_boss_lpb_a1` (claude-fable-5-2 (Agent model 'fable')): `Rev/phase0_landed/LPB/ruling_lpb.json` sha256 c65e0577d161507417757e195577e3292f3709ed136948d560785748fcd48669; `Rev/phase0_landed/LPB/final_message.md` sha256 a2d9e3f028962d7a9a4cdd378cd1a8d4403d1af3577d94e012bd4fdf8ba431e3.

**Waits for the owner's yes (LPB remedy ids).** LPB-R09, LPB-R12, LPB-R18, LPB-R19, LPB-R20, LPB-R21, LPB-R22, LPB-R23,
LPB-R24.

**LEAVES STANDING.** OW-14, OW-17 with its amendments, OW-18, OW-19, OW-31, OW-35, OW-36, OW-40, OW-42 to OW-44, and
every permanent safeguard. **SUPERSEDES.** Nothing. It adds a project-side carrier to OW-14 (c)'s findability without
removing one.

**FORWARD APPLICATION.** Binding on Revelation now and on every later book, under the ledger's forward-application law.

**Carriers written in the same step.**
- This entry's draft digest is recorded in `sp_durable/Rev/freeze/CYCLE_STATE.md`.
- The resume prompt's state input.
- The learning-log lesson for this order, at its next free L id by scan.
- The private memory pointer.
- The close-gate item and checker clause, once the owner grants them (LPB-R18 to R24).
