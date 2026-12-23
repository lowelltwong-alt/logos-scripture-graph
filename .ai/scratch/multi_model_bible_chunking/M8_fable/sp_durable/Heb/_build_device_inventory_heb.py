#!/usr/bin/env python3
"""HEBREWS device inventory - the letter's own structural signals, counted from Greek witness bytes. Ported in form
(not content) from Romans' _build_device_inventory_rom.py (sha256 d829b6e5...); every difference beyond book tokens is
listed in LOGIC_CHANGES.

Built by lane heb_p0_device_inventory_a1#e1 on claude-opus-5-5 (grader_fallback, OW-25): a recorded downgrade, not an
equivalence.

WHAT THIS IS. It COUNTS recurring forms of Hebrews (citation formulae and their named speakers, first person plural
hortatory subjunctives, inferential and transition markers, vocatives, the pistei anaphora, warning markers, the
epistolary close) and lexical recurrences that are NOT onset candidates, and records where they stand. It decides no
boundary and rules on nothing. The campaign rules stand: a refrain CLOSES a unit, and a seam is assessed from BOTH
sides. Pronoun shifts are not pattern families and are not counted.

EVERY COUNT IS A SKELETON MATCH. greek_lib.skeleton (through heb_lib): NFD, combining marks removed, casefold, final
sigma -> σ, elision deleted; punctuation, symbols and the SBLGNT critical signs U+2E00-U+2E03 become separators. A
pattern is a list of alternative skeleton word sequences, matched by token equality and re-checked with
greek_lib.bounded_find; an alternative may carry ' ... ', a gap of 0 to GAP words inside the verse. Counts are of
VERSES containing a form, per witness.

TWO WITNESSES, ONE LANGUAGE. Robinson-Pierpont (RP, primary) and SBLGNT (secondary), OW-31. SBLGNT prints every verse.

REFS. IDENTITY: WEB, RP and SBLGNT print the same 303 verses in 13 chapters; web_greek_offset_map.json declares
identity_throughout and ref_offset_zero_throughout true, with 0 zones. The refs agree at every seam, but at an
ALLOCATION SEAM (gap G3, measured exhaustively here over all 302 seams) the two witnesses put different Greek words on
each side; a hit that differs between the witnesses only because of such a seam is a seam case, never a disagreement.

USAGE. Installed at SP/Heb it reads its sibling inputs, imports tools/heb_lib.py beside them (by exact path; sys.path
is never changed), and writes heb_device_inventory.json beside itself.
  --root DIR --out FILE   redirect the inputs (and the heb_lib import) and the output
  --selftest              run the synthetic self-test only (writes nothing)
It exits non-zero, and writes nothing, unless every self-assertion holds.
"""
import argparse
import collections
import difflib
import hashlib
import importlib.util
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = "Heb"
INPUTS = ["Heb_rp.txt", "Heb_sbl.txt", "Heb_web_clean.txt", "pmarks_Heb.json", "web_greek_offset_map.json",
          "verse_inventory.json", "web_greek_verse_check.json", "tools/heb_lib.py",
          "../../greek_substrate/tools/greek_lib.py"]
PRODUCED_BY = {"attempt_id": "heb_p0_device_inventory_a1", "execution_id": "heb_p0_device_inventory_a1#e1",
               "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25)",
               "statement": "a recorded downgrade, not an equivalence: this lane ran on claude-opus-5-5 under OW-25"}
STOPS = {".": "full_stop", ";": "question", ";": "question", "·": "ano_teleia", "·": "ano_teleia",
         "!": "exclamation"}
SIGLA = "⸀⸁⸂⸃⸄⸅"
BRACKETS = "⟦⟧"
NONTEXT = SIGLA + BRACKETS
GAP = 4
FOLLOW = 8
VERSE_START = ["sentence_start", "verse_initial_mid_sentence"]
GOVERNORS = ("ινα", "εαν", "εανπερ", "καν", "μηποτε", "οπωσ", "οταν")
ROM_INVENTORY_SHA = "ef8e4df71166858fa7c27a32c0f9df62a99557932bc6adeaf6706a9cc5c4efea"
ROM_BUILDER_SHA = "d829b6e501e8617aa69d302742f82c590c934e449ad3197244090d9bfd9f24be"
ROM_SWEEP_SHA = "4d8efe39850b9c6579c5a7b6526de64965f006bcb7f16391c6cc26a9a1c550e9"
EXPECT = {"chapters": 13, "verses": 303, "rp_pilcrow": 23, "web_start": 83,
          "web_mid": ["Heb.1.5", "Heb.2.8", "Heb.10.16"], "sign_sites": 115, "rp_sbl_diff": 119, "web_fn": 11}
G = None  # heb_lib, bound by bind()

LOGIC_CHANGES = [
    {"change": "heb_lib is bound in place of rom_lib (by exact path, importlib); greek_lib is checked to be the one at "
               "root/../../greek_substrate/tools, and heb_lib is checked to read its data from root",
     "reason": "book library; same no-sys.path rule; heb_lib loads its own sibling files at import"},
    {"change": "the doxology zone and sbl_absent handling are removed (no DOXOLOGY verses, no in_doxology, no "
               "sbl_absent_hits, no doxology_hits constants key, no 16:25 marker assertion)",
     "reason": "Hebrews numbering is identity with 0 zones: SBLGNT prints all 303 verses and the WEB has no empty marker"},
    {"change": "an exhaustive verse-seam allocation measure (gap G3) is added: at each of the 302 seams the RP and "
               "SBLGNT skeleton words of the two verses are compared by exact LCS (crossing allowed vs not) and aligned "
               "(difflib, autojunk off); a seam is an allocation seam only when crossing matches strictly more words, "
               "and every aligned word that one witness puts left of the seam and the other right is a moved word",
     "reason": "Hebrews' witnesses allocate words across 1:1|1:2 differently; the heuristic staging scan was not "
               "exhaustive"},
    {"change": "witness disagreements exclude seam cases: a hit in one witness at one side of an allocation seam and in "
               "the other witness at the other side is reported under seam_cases",
     "reason": "the brief: a hit that differs only because the witnesses allocate the same words differently is a seam "
               "case, never a disagreement"},
    {"change": "citation-family formulae record the witness text that follows each hit (up to FOLLOW=8 words, and the "
               "next verse's opening when the verse ends first), byte-sliced and asserted at collate tier byte",
     "reason": "Hebrews introduces most quotations with a verb of speaking; the inventory records what follows and never "
               "decides where a quotation ends"},
    {"change": "match() gains three constraints: ungoverned / governed (a governing conjunction from GOVERNORS before the "
               "hit in its sentence within the verse) and oun (οὖν adjacent before or after the hit, required or "
               "excluded); hortatory hits record their governor",
     "reason": "the first person plural subjunctive is hortatory only when it is not governed by ἵνα, ἐάν, μήποτε and "
               "kin; Romans had no such family"},
    {"change": "census assertions: every skeleton token ending -ωμεν/-ωμεθα in either witness is one of SUBJ1PL, and every "
               "token carrying a lexical family's prefix is one of that family's alternatives",
     "reason": "the formula forms are written by hand; the census proves no form in the bytes was missed"},
    {"change": "the lexical recurrence family (onset_candidate false) is added and kept out of citation_sweep_constants; "
               "every formula entry carries onset_candidate and const_family",
     "reason": "the brief: lexical recurrences are counted for inclusio tests and are not onset candidates"},
    {"change": "paragraph_overlay counts hits against the 83 bare WEB paragraph starts and against those plus the 3 "
               "mid-verse starts (1:5, 2:8, 10:16), for RP and SBLGNT; gap G1 reports every formula whose overlap "
               "changes",
     "reason": "pmarks_Heb.json lists the three WEB mid-verse breaks inside quotations apart from the 83 starts"},
    {"change": "G4 is a census of every non-letter, non-mark character of both Greek witnesses by class, with a check "
               "that deleting the SBLGNT signs changes no verse's skeleton",
     "reason": "the brief asks whether either witness carries an editorial bracket or sign outside U+2E00-U+2E03 and "
               "that the signs cannot break a skeleton match"},
    {"change": "the Romans formula set is not run as Hebrews families; a rom_control set measures Romans' families on "
               "Hebrews for rom_key_crosswalk, and a family maps to null only when its control measures 0 in both "
               "witnesses",
     "reason": "the brief asks for the measurement that shows a Romans family has no Hebrews counterpart"},
    {"change": "reading candidates add the class at_seam and present_sbl_only, and every hit of every constant and "
               "lexical family is classified (families the orchestrator named no verse for are classified off-list)",
     "reason": "the brief: a verse the patterns hit that is not on the list is classified too"},
    {"change": "a global assertion that every Heb.C.V and C:V ref written anywhere in the output names a verse of the book",
     "reason": "replaces Romans' 16:25 absence assertion with a whole-output ref check"},
]


def bind(root):
    global G
    path = (root / "tools" / "heb_lib.py").resolve()
    have = sys.modules.get("heb_lib")
    if have is not None and Path(have.__file__).resolve() != path:
        raise SystemExit("heb_lib already bound to %s, not %s" % (have.__file__, path))
    if have is None:
        spec = importlib.util.spec_from_file_location("heb_lib", path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["heb_lib"] = mod
        spec.loader.exec_module(mod)
        have = mod
    want_g = (root / ".." / ".." / "greek_substrate" / "tools" / "greek_lib.py").resolve()
    if Path(have.g.__file__).resolve() != want_g:
        raise SystemExit("greek_lib bound to %s, not %s" % (have.g.__file__, want_g))
    if Path(have.SPBOOK).resolve() != root.resolve():
        raise SystemExit("heb_lib reads %s, not the root %s" % (have.SPBOOK, root))
    G = have
    return have


def F(name, family, alts, gloss, **opt):
    return {"name": name, "family": family, "alts": alts, "gloss": gloss, **opt}


# ---------------------------------------------------------------- formulae (skeleton words; alternatives listed)
SUBJ1PL = ["αναφερωμεν", "εξερχωμεθα", "ευρωμεν", "εχωμεν", "κατανοωμεν", "κατασχωμεν", "κατεχωμεν", "κρατωμεν",
           "λαβωμεν", "λατρευωμεν", "ορωμεν", "παραρρυωμεν", "παραρυωμεν", "ποιησωμεν", "προσερχωμεθα",
           "σπουδασωμεν", "τρεχωμεν", "φερωμεθα", "φοβηθωμεν"]
SUBJ1PL_AMBIGUOUS = {"ορωμεν": "ὁρῶμεν: the present indicative and present subjunctive of ὁράω are one form, so the "
                               "form alone does not show a subjunctive; it is kept out of the hortatory formulae and "
                               "measured in subj1pl_all_forms"}
HORT_FORMS = [f for f in SUBJ1PL if f not in SUBJ1PL_AMBIGUOUS]
LEX_ALTS = {
    "lex_semeron": ["σημερον"],
    "lex_katapausis": ["καταπαυσιν", "καταπαυσισ", "καταπαυσεωσ", "καταπαυσει", "κατεπαυσεν", "κατεπαυσε",
                       "καταπαυσασ", "καταπαυσαι"],
    "lex_melchisedek": ["μελχισεδεκ"],
    "lex_diatheke": ["διαθηκη", "διαθηκην", "διαθηκησ", "διαθηκαι", "διαθηκων", "διαθηκαισ", "διαθηκασ"],
    "lex_kreitton": ["κρειττων", "κρειττον", "κρειττονα", "κρειττονοσ", "κρειττονι", "κρειττονεσ", "κρειττονων",
                     "κρειττοσι", "κρειττοσιν", "κρεισσων", "κρεισσον", "κρεισσονα", "κρεισσονοσ", "κρεισσονι",
                     "κρεισσοσι", "κρεισσοσιν"],
    "lex_hapax": ["απαξ", "εφαπαξ"],
    "lex_archiereus": ["αρχιερευσ", "αρχιερεα", "αρχιερεωσ", "αρχιερει", "αρχιερεισ", "αρχιερεων", "αρχιερευσιν",
                       "αρχιερευσι", "αρχιερεασ"],
}
LEX_PREFIX = {"lex_semeron": ("σημερον",), "lex_katapausis": ("καταπαυ", "κατεπαυ"), "lex_melchisedek": ("μελχισεδεκ",),
              "lex_diatheke": ("διαθηκ",), "lex_kreitton": ("κρειττ", "κρεισσ"), "lex_hapax": ("απαξ", "εφαπαξ"),
              "lex_archiereus": ("αρχιερε",)}
LEX_GLOSS = {"lex_semeron": "σήμερον 'today'", "lex_katapausis": "κατάπαυσις / καταπαύω 'rest'",
             "lex_melchisedek": "Μελχισέδεκ", "lex_diatheke": "διαθήκη 'covenant'",
             "lex_kreitton": "κρείττων / κρείσσων 'better'", "lex_hapax": "ἅπαξ / ἐφάπαξ 'once (for all)'",
             "lex_archiereus": "ἀρχιερεύς 'high priest'"}

FORMULAE = [
    # citation formulae: verbs of speaking that introduce a quotation, and the speaker named with them
    F("cit_legei", "citation", ["λεγει"], "λέγει 'he says'"),
    F("cit_kathos_legei", "citation", ["καθωσ ... λεγει"], "καθὼς (καὶ ἐν ἑτέρῳ) λέγει 'as he says'"),
    F("cit_eireken", "citation", ["ειρηκεν"], "εἴρηκεν 'he has said'"),
    F("cit_eirekenai", "citation", ["ειρηκεναι", "προειρηκεναι"], "(προ)ειρηκέναι 'to have (fore)said'"),
    F("cit_eiretai", "citation", ["ειρηται", "προειρηται"], "(προ)είρηται 'it has been (fore)said'"),
    F("cit_martyrei", "citation", ["μαρτυρει"], "μαρτυρεῖ 'he testifies'"),
    F("cit_martyreitai", "citation", ["μαρτυρειται"], "μαρτυρεῖται 'it is testified'"),
    F("cit_diemartyrato", "citation", ["διεμαρτυρατο"], "διεμαρτύρατο 'he solemnly testified'"),
    F("cit_legon", "citation", ["λεγων"], "λέγων 'saying'"),
    F("cit_legontos", "citation", ["λεγοντοσ"], "(διὰ τοῦ) λέγοντος '(through the one) saying'"),
    F("cit_en_to_legesthai", "citation", ["εν τω λεγεσθαι"], "ἐν τῷ λέγεσθαι 'while it is said'"),
    F("cit_eipen", "citation", ["ειπεν"], "εἶπεν 'he said'"),
    F("cit_ho_lalesas", "citation", ["ο λαλησασ προσ αυτον"], "ὁ λαλήσας πρὸς αὐτόν 'the one who said to him'"),
    F("cit_legei_pneuma_hagion", "citation_speaker", ["λεγει το πνευμα το αγιον"],
      "λέγει τὸ πνεῦμα τὸ ἅγιον 'the Holy Spirit says'"),
    F("cit_speaker_pneuma_hagion", "citation_speaker", ["το πνευμα το αγιον"], "τὸ πνεῦμα τὸ ἅγιον named (any)"),
    F("cit_speaker_theos", "citation_speaker",
      ["ο θεοσ ... λεγει", "λεγει ... ο θεοσ", "ο θεοσ ... ειπεν", "ειπεν ... ο θεοσ", "ο θεοσ ... λαλησασ",
       "ο θεοσ ... ειρηκεν", "ειρηκεν ... ο θεοσ", "ο θεοσ ... λεγων", "λεγων ... ο θεοσ"],
      "ὁ θεός within GAP words of a verb of speaking"),
    F("cit_legei_kyrios", "citation_speaker", ["λεγει κυριοσ"], "λέγει κύριος 'says the Lord'"),
    F("cit_eipon_control", "citation_control", ["ειπον"], "εἶπον 'I said' (control)"),
    F("cit_gegraptai_control", "citation_control", ["γεγραπται"], "γέγραπται, Romans' main formula (control)"),
    # first person plural hortatory subjunctive
    F("hort_subj1pl", "hortatory", HORT_FORMS,
      "first person plural subjunctive not governed in its sentence by ἵνα/ἐάν/ἐάνπερ/κἄν/μήποτε/ὅπως/ὅταν",
      ungoverned=True),
    F("hort_subj1pl_with_oun", "hortatory", HORT_FORMS, "hort_subj1pl with οὖν adjacent (before or after)",
      ungoverned=True, oun=True),
    F("hort_subj1pl_without_oun", "hortatory", HORT_FORMS, "hort_subj1pl with no adjacent οὖν", ungoverned=True,
      oun=False),
    F("subj1pl_governed", "hortatory_control", SUBJ1PL, "first person plural subjunctive form governed by a GOVERNOR",
      governed=True),
    F("subj1pl_all_forms", "hortatory_control", SUBJ1PL, "every first person plural subjunctive-shaped form (census)"),
    F("echontes_oun", "echontes_oun", ["εχοντεσ ουν"], "ἔχοντες οὖν 'having therefore'"),
    # inferential and transition markers
    F("inf_dio", "inferential", ["διο"], "διό 'therefore'"),
    F("inf_hothen", "inferential", ["οθεν"], "ὅθεν 'hence'"),
    F("inf_dia_touto", "inferential", ["δια τουτο"], "διὰ τοῦτο 'for this reason'"),
    F("inf_toigaroun", "inferential", ["τοιγαρουν"], "τοιγαροῦν 'so then'"),
    F("inf_kephalaion_de", "inferential", ["κεφαλαιον δε"], "κεφάλαιον δέ 'now the main point'"),
    F("inf_toinyn", "inferential", ["τοινυν"], "τοίνυν 'so then'"),
    F("inf_ara_oun", "inferential_control", ["αρα ουν"], "ἄρα οὖν, Romans' inferential (control)"),
    F("inf_ara_any", "inferential_control", ["αρα"], "ἄρα (control)"),
    F("nyni_de", "transition", ["νυνι δε"], "νυνὶ δέ 'but now'"),
    F("ou_monon_de", "transition", ["ου μονον δε"], "οὐ μόνον δέ 'not only'"),
    F("nyn_de", "transition_control", ["νυν δε"], "νῦν δέ (control)"),
    # vocatives
    F("voc_adelphoi_any", "vocative", ["αδελφοι"], "ἀδελφοί 'brothers'"),
    F("voc_adelphoi_hagioi", "vocative", ["αδελφοι αγιοι"], "ἀδελφοὶ ἅγιοι 'holy brothers'"),
    F("voc_agapetoi", "vocative", ["αγαπητοι"], "ἀγαπητοί 'beloved'"),
    # the pistei anaphora
    F("pistei_anaphora", "pistei", ["πιστει"], "πίστει opening a sentence or a verse 'by faith'",
      positions=VERSE_START),
    F("pistei_any", "pistei_control", ["πιστει"], "πίστει anywhere (control)"),
    # warning markers
    F("warn_blepete", "warning", ["βλεπετε"], "βλέπετε 'see / beware'"),
    F("warn_pos_hemeis", "warning", ["πωσ ημεισ εκφευξομεθα"], "πῶς ἡμεῖς ἐκφευξόμεθα 'how shall we escape'"),
    F("warn_adynaton_gar", "warning", ["αδυνατον γαρ"], "ἀδύνατον γάρ 'for it is impossible'"),
    F("warn_adynaton_any", "warning_control", ["αδυνατον"], "ἀδύνατον (control)"),
] + [F(n, "lexical", LEX_ALTS[n], LEX_GLOSS[n]) for n in LEX_ALTS] + [
    # the epistolary close
    F("close_parakalo_any", "appeal_control", ["παρακαλω"], "παρακαλῶ 'I exhort' (any)"),
    F("close_parakalo_de_hymas", "appeal", ["παρακαλω δε υμασ", "παρακαλω ουν υμασ"], "παρακαλῶ δὲ ὑμᾶς"),
    F("close_aspasasthe", "greeting", ["ασπασασθε"], "ἀσπάσασθε 'greet'"),
    F("close_aspazontai", "greeting", ["ασπαζονται"], "ἀσπάζονται 'they greet'"),
    F("close_grace", "benediction", ["η χαρισ μετα παντων υμων"], "ἡ χάρις μετὰ πάντων ὑμῶν"),
    F("close_peace", "benediction", ["ο δε θεοσ τησ ειρηνησ"], "ὁ δὲ θεὸς τῆς εἰρήνης"),
    F("close_theos_tes_eirenes", "benediction_control", ["θεοσ τησ ειρηνησ"], "θεὸς τῆς εἰρήνης (control)"),
    F("close_ho_he_doxa", "doxology", ["ω η δοξα"], "ᾧ ἡ δόξα 'to whom be the glory'"),
    F("close_eis_tous_aionas", "doxology_control", ["εισ τουσ αιωνασ"], "εἰς τοὺς αἰῶνας (control)"),
    F("close_amen", "doxology_amen", ["αμην"], "ἀμήν"),
    F("travel_opsomai_hymas", "travel_notice", ["οψομαι υμασ"], "ὄψομαι ὑμᾶς 'I will see you'"),
    F("travel_apokatastatho", "travel_notice", ["αποκατασταθω υμιν"], "ἀποκατασταθῶ ὑμῖν 'I may be restored to you'"),
    F("question_ti_eti_lego", "rhetorical_question", ["τι ετι λεγω"], "τί ἔτι λέγω 'what more shall I say'"),
    # Romans' families measured on Hebrews (rom_key_crosswalk)
    F("rom_ti_oun_eroumen", "rom_control", ["τι ουν ερουμεν"], "Romans diatribe question"),
    F("rom_ti_oun", "rom_control", ["τι ουν"], "Romans diatribe question (any)"),
    F("rom_ouk_oidate", "rom_control", ["ουκ οιδατε"], "Romans diatribe question control"),
    F("rom_ereis_oun", "rom_control", ["ερεισ ουν"], "Romans diatribe objector"),
    F("rom_me_genoito", "rom_control", ["μη γενοιτο"], "Romans diatribe answer"),
    F("rom_o_anthrope", "rom_control", ["ω ανθρωπε"], "Romans apostrophe"),
    F("rom_paulos", "rom_control", ["παυλοσ"], "Romans prescript name"),
    F("rom_charis_hymin", "rom_control", ["χαρισ υμιν και ειρηνη"], "Romans salutation"),
    F("rom_eucharisto", "rom_control", ["ευχαριστω"], "Romans thanksgiving"),
    F("rom_charis_to_theo", "rom_control", ["χαρισ τω θεω", "χαρισ δε τω θεω"], "Romans frame control"),
    F("rom_ou_thelo_agnoein", "rom_control", ["ου θελω ... υμασ αγνοειν", "ου γαρ θελω υμασ αγνοειν"],
      "Romans disclosure"),
    F("rom_synistemi", "rom_control", ["συνιστημι"], "Romans commendation"),
    F("rom_elthein_pros_hymas", "rom_control", ["ελθειν προσ υμασ"], "Romans travel notice"),
    F("rom_spania", "rom_control", ["σπανιαν"], "Romans travel notice"),
    F("rom_grace_tou_kyriou", "rom_control", ["η χαρισ του κυριου"], "Romans grace benediction"),
    F("rom_kathos_gegraptai", "rom_control", ["καθωσ γεγραπται", "καθαπερ γεγραπται", "γεγραπται γαρ"],
      "Romans citation formulae"),
    F("rom_adelphoi_mou", "rom_control", ["αδελφοι μου"], "Romans vocative"),
    F("rom_auto_he_doxa", "rom_control", ["αυτω η δοξα"], "Romans doxology"),
    F("rom_jn_amen_amen", "rom_control", ["αμην αμην"], "John's double amen"),
    F("rom_cor_peri_de", "rom_control", ["περι δε"], "1 Corinthians' topic marker"),
]

CONST_FAMILIES = [
    ("CITATION", "onset_candidate", ["cit_legei", "cit_eireken", "cit_eirekenai", "cit_eiretai", "cit_martyrei",
                                     "cit_martyreitai", "cit_diemartyrato", "cit_legon", "cit_legontos",
                                     "cit_en_to_legesthai", "cit_eipen", "cit_ho_lalesas"]),
    ("HORTATORY", "onset_candidate", ["hort_subj1pl"]),
    ("ECHONTES_OUN", "onset_candidate", ["echontes_oun"]),
    ("INFERENTIAL", "onset_candidate", ["inf_dio", "inf_hothen", "inf_dia_touto", "inf_toigaroun",
                                        "inf_kephalaion_de", "inf_toinyn"]),
    ("NYNI_DE", "onset_candidate", ["nyni_de"]),
    ("VOCATIVE", "onset_candidate", ["voc_adelphoi_any", "voc_agapetoi"]),
    ("PISTEI", "onset_candidate", ["pistei_anaphora"]),
    ("WARNING", "evidence", ["warn_blepete", "warn_pos_hemeis", "warn_adynaton_gar"]),
    ("APPEAL", "onset_candidate", ["close_parakalo_de_hymas"]),
    ("TRAVEL", "evidence", ["travel_opsomai_hymas", "travel_apokatastatho"]),
    ("GREETING", "evidence", ["close_aspasasthe", "close_aspazontai"]),
    ("GRACE_BENEDICTION", "closing_candidate", ["close_grace"]),
    ("PEACE_BENEDICTION", "closing_candidate", ["close_peace"]),
    ("DOXOLOGY", "closing_candidate", ["close_ho_he_doxa"]),
    ("DOXOLOGY_AMEN", "closing_candidate", ["close_amen"]),
]
# English triggers in the WEB a claim arm would key on (measured, not ruled)
WEB_TRIGGERS = {"CITATION": ["says", "said", "testif"],
                "HORTATORY": ["let us", "Let us", "let’s", "Let’s"],
                "ECHONTES_OUN": ["Having then", "Having therefore"], "INFERENTIAL": ["Therefore", "therefore"],
                "NYNI_DE": ["But now"], "VOCATIVE": ["brothers", "beloved"], "PISTEI": ["By faith"],
                "WARNING": ["Beware", "escape", "impossible"], "APPEAL": ["I exhort", "I urge"],
                "TRAVEL": ["I will see you", "restored to you"], "GREETING": ["Greet", "greet"],
                "GRACE_BENEDICTION": ["Grace be with you all"], "PEACE_BENEDICTION": ["God of peace"],
                "DOXOLOGY": ["glory forever"], "DOXOLOGY_AMEN": ["Amen"]}

# the orchestrator's reading candidates (classified, not trusted): key, label, verses, member formulae, WEB keywords
_CIT = CONST_FAMILIES[0][2]
CANDIDATES = [
    ("pistei", "πίστει", "11.3 11.4 11.5 11.7 11.8 11.9 11.11 11.17 11.20 11.21 11.22 11.23 11.24 11.27 11.28 11.29 "
     "11.30 11.31".split(), ["pistei_any"], ["By faith", "faith"]),
    ("hortatory", "hortatory subjunctive", "4.1 4.11 4.14 4.16 6.1 10.22 10.23 10.24 12.1 12.28 13.13 13.15".split(),
     ["hort_subj1pl"], ["let us", "Let us"]),
    ("citation", "citation formula", "1.5 1.6 1.7 1.13 2.6 2.12 3.7 3.15 4.3 4.4 4.7 5.5 5.6 7.17 7.21 8.8 10.5 10.15 "
     "12.26 13.5".split(), _CIT, ["says", "said", "testif"]),
    ("dio", "διό", "3.7 3.10 6.1 10.5 11.12 12.12 12.28 13.12".split(), ["inf_dio"], ["Therefore", "therefore"]),
    ("hothen", "ὅθεν", "2.17 3.1 7.25 8.3 9.18 11.19".split(), ["inf_hothen"], ["Therefore", "therefore"]),
    ("dia_touto", "διὰ τοῦτο", "1.9 2.1 9.15".split(), ["inf_dia_touto"], ["Therefore", "therefore"]),
    ("toigaroun", "τοιγαροῦν", ["12.1"], ["inf_toigaroun"], ["Therefore", "therefore"]),
    ("echontes_oun", "ἔχοντες οὖν", ["4.14", "10.19"], ["echontes_oun"], ["Having"]),
    ("kephalaion_de", "κεφάλαιον δέ", ["8.1"], ["inf_kephalaion_de"], ["main point"]),
    ("adelphoi", "ἀδελφοί", "3.1 3.12 10.19 13.22".split(), ["voc_adelphoi_any"], ["brothers"]),
    ("agapetoi", "ἀγαπητοί", ["6.9"], ["voc_agapetoi"], ["beloved"]),
    ("semeron", "σήμερον", "1.5 3.7 3.13 3.15 4.7 5.5 13.8".split(), ["lex_semeron"], ["today", "Today"]),
    ("melchisedek", "Μελχισέδεκ", "5.6 5.10 6.20 7.1 7.10 7.11 7.15 7.17 7.21".split(), ["lex_melchisedek"],
     ["Melchizedek"]),
    ("kreitton", "κρείττων / κρείσσων", "1.4 6.9 7.7 7.19 7.22 8.6 9.23 10.34 11.16 11.35 11.40 12.24".split(),
     ["lex_kreitton"], ["better"]),
    ("hapax", "ἅπαξ / ἐφάπαξ", "6.4 7.27 9.7 9.12 9.26 9.27 9.28 10.2 10.10 12.26 12.27".split(), ["lex_hapax"],
     ["once"]),
    ("warning", "warning markers", "2.3 3.12 6.4 10.26 12.25".split(),
     ["warn_blepete", "warn_pos_hemeis", "warn_adynaton_gar"], ["Beware", "escape", "impossible"]),
    ("parakalo", "παρακαλῶ", ["13.19", "13.22"], ["close_parakalo_any"], ["exhort", "urge"]),
    ("aspasasthe", "ἀσπάσασθε / ἀσπάζονται", ["13.24"], ["close_aspasasthe", "close_aspazontai"], ["Greet", "greet"]),
    ("ho_he_doxa", "ᾧ ἡ δόξα", ["13.21"], ["close_ho_he_doxa"], ["glory"]),
    ("amen", "ἀμήν", ["13.21", "13.25"], ["close_amen"], ["Amen"]),
    # families the orchestrator named no verse for: every hit is classified, off-list
    ("katapausis", "κατάπαυσις / καταπαύω", [], ["lex_katapausis"], ["rest"]),
    ("diatheke", "διαθήκη", [], ["lex_diatheke"], ["covenant"]),
    ("archiereus", "ἀρχιερεύς", [], ["lex_archiereus"], ["high priest"]),
    ("toinyn", "τοίνυν", [], ["inf_toinyn"], ["therefore"]),
    ("nyni_de", "νυνὶ δέ", [], ["nyni_de"], ["But now", "now"]),
    ("appeal_hymas", "παρακαλῶ δὲ ὑμᾶς", [], ["close_parakalo_de_hymas"], ["exhort"]),
    ("grace", "ἡ χάρις μετὰ πάντων ὑμῶν", [], ["close_grace"], ["Grace"]),
    ("peace", "ὁ δὲ θεὸς τῆς εἰρήνης", [], ["close_peace"], ["God of peace"]),
    ("travel", "travel notice", [], ["travel_opsomai_hymas", "travel_apokatastatho"], ["see you", "restored"]),
]

# Romans' inventory, as read through the lane's own script (keys, families, constant keys): the crosswalk's source side
ROM_TOP_KEYS = ["book", "produced_by", "witness", "numbering", "numbering_face", "numbering_face_obligation_on_consumers",
                "method", "inputs", "web_format", "totals", "position_census", "formulae", "paragraph_marks",
                "citation_sweep_constants", "reading_candidates", "how_these_are_used", "john_key_crosswalk",
                "for_fable_end_review", "gaps", "logic_changes", "attribution", "self_assertions"]
ROM_CONST_FAMILIES = ["DIATRIBE_QUESTION", "DIATRIBE_OBJECTOR", "ME_GENOITO", "APOSTROPHE", "APPEAL", "DISCLOSURE",
                      "VOCATIVE", "CITATION", "INFERENTIAL", "NYNI_DE", "OU_MONON_DE", "PRESCRIPT", "THANKSGIVING",
                      "TRAVEL", "COMMENDATION", "GREETING", "GRACE_BENEDICTION", "PEACE_BENEDICTION", "DOXOLOGY",
                      "DOXOLOGY_AMEN"]
ROM_CSC_FIXED = ["face", "face_equals_rp", "face_equals_sbl", "face_basis", "pairs_taken_from",
                 "family_membership_notes", "family_members", "family_role", "family_role_statement", "doxology_hits",
                 "doxology_hits_statement", "DEVICE_NO_ONSET", "DEVICE_NO_ONSET_statement", "claim_arm_evidence",
                 "claim_arm_candidates_measured_clean", "claim_arm_statement", "consumer_keys_absent_in_rom"]
# Romans formula family -> (Hebrews family, or None when measured absent; the Hebrews formulae that measure it)
ROM_FAMILIES = {
    "diatribe_question": (None, ["rom_ti_oun_eroumen", "rom_ti_oun"]),
    "diatribe_question_control": (None, ["rom_ouk_oidate"]),
    "diatribe_objector": (None, ["rom_ereis_oun"]),
    "diatribe_answer": (None, ["rom_me_genoito"]),
    "apostrophe": (None, ["rom_o_anthrope"]),
    "apostrophe_control": (None, ["rom_o_anthrope"]),
    "epistolary_frame": (None, ["rom_paulos", "rom_charis_hymin", "rom_eucharisto"]),
    "epistolary_frame_control": (None, ["rom_charis_to_theo"]),
    "disclosure": (None, ["rom_ou_thelo_agnoein"]),
    "appeal": ("appeal", ["close_parakalo_de_hymas"]),
    "appeal_control": ("appeal_control", ["close_parakalo_any"]),
    "travel_notice": ("travel_notice", ["rom_elthein_pros_hymas", "rom_spania", "travel_opsomai_hymas",
                                        "travel_apokatastatho"]),
    "commendation": (None, ["rom_synistemi"]),
    "greeting": ("greeting", ["close_aspasasthe", "close_aspazontai"]),
    "benediction": ("benediction", ["rom_grace_tou_kyriou", "close_grace", "close_peace"]),
    "benediction_control": ("benediction_control", ["close_theos_tes_eirenes"]),
    "citation": ("citation", ["rom_kathos_gegraptai", "cit_legei"]),
    "citation_control": ("citation_control", ["cit_gegraptai_control"]),
    "inferential": ("inferential", ["inf_ara_oun", "inf_dia_touto"]),
    "transition": ("transition", ["nyni_de", "ou_monon_de"]),
    "transition_control": ("transition_control", ["nyn_de"]),
    "vocative": ("vocative", ["voc_adelphoi_any", "rom_adelphoi_mou"]),
    "doxology_amen": ("doxology_amen", ["close_amen"]),
    "doxology": ("doxology", ["close_ho_he_doxa", "rom_auto_he_doxa"]),
    "doxology_control": ("doxology_control", ["close_eis_tous_aionas"]),
    "john_control": (None, ["rom_jn_amen_amen"]),
    "cor_control": (None, ["rom_cor_peri_de"]),
}


# ---------------------------------------------------------------- the measuring core (used by selftest too)
def vk(s):
    c, v = s.split(".")[-2:]
    return (int(c), int(v))


def ref(k):
    return "%s.%d.%d" % (BOOK, k[0], k[1])


def cv(k):
    return "%d:%d" % k


def _is_word(ch):
    return unicodedata.category(ch)[0] in "LMN" or ch in G.g.ELISION


def tokenize(raw):
    """[{sk, s, e, sep}]: skeleton words with their raw span and the raw separator text before them."""
    ws, i, n, last = [], 0, len(raw), 0
    while i < n:
        if _is_word(raw[i]):
            j = i
            while j < n and _is_word(raw[j]):
                j += 1
            sk = G.skeleton(raw[i:j])
            if sk:
                for part in sk.split():
                    ws.append({"sk": part, "s": i, "e": j, "sep": raw[last:i]})
                last = j
            i = j
        else:
            i += 1
    return ws


def _punct(c):
    return unicodedata.category(c)[0] == "P" and c not in NONTEXT


def end_class(raw):
    t = raw.rstrip()
    while t and (t[-1] in NONTEXT or t[-1] in "”\"')]" or t[-1].isspace()):
        t = t[:-1]
    return "stop" if t and t[-1] in STOPS else "no_stop"


def position(ws, i, prev):
    if i == 0:
        return "sentence_start" if prev in ("book_start", "stop") else "verse_initial_mid_sentence"
    sep = ws[i]["sep"]
    if any(c in STOPS for c in sep):
        return "sentence_start"
    if "," in sep:
        return "after_comma"
    if any(_punct(c) for c in sep):
        return "after_other_punct"
    return "internal"


def prepare(texts):
    order = sorted(texts)
    prep, prev = {}, "book_start"
    for k in order:
        ws = tokenize(texts[k])
        prep[k] = {"ws": ws, "sk": G.skeleton(texts[k]), "prev": prev, "raw": texts[k],
                   "pos": [position(ws, i, prev) for i in range(len(ws))]}
        prev = end_class(texts[k])
    return order, prep


def segs(alt):
    return [s.split() for s in alt.split(" ... ")]


def match_alt(sks, i, sg):
    if sks[i:i + len(sg[0])] != sg[0]:
        return None
    cur = i + len(sg[0])
    for s in sg[1:]:
        for j in range(cur, min(cur + GAP, len(sks)) + 1):
            if sks[j:j + len(s)] == s:
                cur = j + len(s)
                break
        else:
            return None
    return cur


def governor(p, i):
    """the governing conjunction (GOVERNORS) before word i in its sentence, within the verse; None if there is none"""
    ws = p["ws"]
    for t in range(i - 1, -1, -1):
        if any(c in STOPS for c in ws[t + 1]["sep"]):
            return None
        if ws[t]["sk"] in GOVERNORS:
            return ws[t]["sk"]
    return None


def oun_adjacent(p, i, j):
    ws = p["ws"]
    return (j < len(ws) and ws[j]["sk"] == "ουν") or (i > 0 and ws[i - 1]["sk"] == "ουν")


def match(p, spec):
    sks = [w["sk"] for w in p["ws"]]
    out = []
    for i in range(len(sks)):
        for alt in spec["alts"]:
            j = match_alt(sks, i, segs(alt))
            if j is None:
                continue
            if spec.get("positions") and p["pos"][i] not in spec["positions"]:
                continue
            if spec.get("ungoverned") and governor(p, i) is not None:
                continue
            if spec.get("governed") and governor(p, i) is None:
                continue
            if "oun" in spec and oun_adjacent(p, i, j) != spec["oun"]:
                continue
            out.append((i, j, alt))
            break
    return out


def sign_glued(raw):
    """the skeleton with each critical sign deleted (glued to its neighbours): what a sign would break if it were not
    a separator"""
    return G.skeleton("".join("" if c in SIGLA else c for c in raw))


def substring_in(alt, sk):
    pos = 0
    for s in alt.split(" ... "):
        i = sk.find(s, pos)
        if i < 0:
            return False
        pos = i + len(s)
    return True


def bounded_in_alt(alt, sk):
    pos = 0
    for s in alt.split(" ... "):
        i = G.bounded_find(sk, s, pos, False)
        if i < 0:
            return False
        pos = i + len(s)
    return True


def following(order, idx, prep, texts, j):
    """the witness text after a hit: up to FOLLOW words in the verse, then the next verse's opening if the verse ends"""
    k = order[idx]
    ws = prep[k]["ws"]
    if j < len(ws):
        e = min(j + FOLLOW, len(ws))
        out = {"text": texts[k][ws[j]["s"]:ws[e - 1]["e"]], "words": e - j}
    else:
        out = {"text": "", "words": 0}
    out["verse_ends_within"] = out["words"] < FOLLOW
    if out["verse_ends_within"] and idx + 1 < len(order):
        nk = order[idx + 1]
        nws = prep[nk]["ws"]
        if nws:
            e2 = min(FOLLOW - out["words"], len(nws))
            out["next_verse"] = ref(nk)
            out["next_verse_opening"] = texts[nk][nws[0]["s"]:nws[e2 - 1]["e"]]
    return out


def run_formula(spec, texts, order, prep):
    verses, positions, quotes, matched, signed, follow, govs = [], {}, {}, {}, [], {}, {}
    for idx, k in enumerate(order):
        p = prep[k]
        h = match(p, spec)
        if not h:
            continue
        r = ref(k)
        verses.append(r)
        ws = p["ws"]
        positions[r] = [p["pos"][i] for i, _, _ in h]
        i, j, alt = h[0]
        q = texts[k][ws[i]["s"]:ws[j - 1]["e"]]
        quotes[r] = q
        matched[r] = sorted({a for _, _, a in h})
        if spec["family"].startswith("hortatory"):
            govs[r] = [governor(p, i2) for i2, _, _ in h]
        if spec["family"].startswith("citation"):
            follow[r] = [following(order, idx, prep, texts, j2) for _, j2, _ in h]
        if any(c in SIGLA for c in q):
            kept = bounded_in_alt(alt, sign_glued(texts[k]))
            signed.append({"verse": r, "quote": q, "found_if_signs_were_not_separators": kept})
    sub = [ref(k) for k in order if any(substring_in(a, prep[k]["sk"]) for a in spec["alts"])]
    bnd = [ref(k) for k in order if any(bounded_in_alt(a, prep[k]["sk"]) for a in spec["alts"])]
    return {"verses": verses, "positions": positions, "quotes": quotes, "matched": matched, "signed": signed,
            "follow": follow, "governors": govs, "substring": sub, "bounded_unconstrained": bnd}


def lcs(a, b):
    """exact longest-common-subsequence length of two word lists"""
    if not a or not b:
        return 0
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0]
        for j, y in enumerate(b, 1):
            cur.append(prev[j - 1] + 1 if x == y else max(prev[j], cur[j - 1]))
        prev = cur
    return prev[-1]


def compute_seams(wit, prepd):
    """every verse seam: do RP and SBLGNT put the same skeleton words on each side? (gap G3)"""
    order, pr = prepd["rp"]
    _, ps = prepd["sbl"]
    out = []
    for a, b in zip(order, order[1:]):
        Lr, Rr = [w["sk"] for w in pr[a]["ws"]], [w["sk"] for w in pr[b]["ws"]]
        Ls, Rs = [w["sk"] for w in ps[a]["ws"]], [w["sk"] for w in ps[b]["ws"]]
        e = {"seam": "%s|%s" % (cv(a), cv(b)), "left": ref(a), "right": ref(b)}
        if Lr == Ls and Rr == Rs:
            e["class"] = "identical"
            out.append(e)
            continue
        A, B = Lr + Rr, Ls + Rs
        sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
        moved = [(x + t, y + t) for x, y, n in sm.get_matching_blocks() for t in range(n)
                 if ((x + t) < len(Lr)) != ((y + t) < len(Ls))]
        inside = [list(op) for op in sm.get_opcodes()
                  if op[0] != "equal" and (op[1] < len(Lr) < op[2] or op[3] < len(Ls) < op[4])]
        # exact test: does letting words cross the seam match strictly more words than aligning each side apart?
        gain = lcs(A, B) - lcs(Lr, Ls) - lcs(Rr, Rs)
        e["lcs_gain_from_crossing"] = gain
        e["class"] = ("allocation_differs" if gain > 0 else
                      "crossing_is_an_alignment_tie" if moved else "same_allocation_wording_differs")
        if inside:
            e["boundary_inside_unaligned_region"] = inside
        unal = []
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "replace" and gain > 0:
                if i2 <= len(Lr) and j1 >= len(Ls):
                    unal.append({"direction": "rp_left_sbl_right", "rp_words": " ".join(A[i1:i2]),
                                 "sbl_words": " ".join(B[j1:j2])})
                elif i1 >= len(Lr) and j2 <= len(Ls):
                    unal.append({"direction": "rp_right_sbl_left", "rp_words": " ".join(A[i1:i2]),
                                 "sbl_words": " ".join(B[j1:j2])})
        if unal:
            e["moved_with_a_wording_difference"] = unal
        if moved and gain <= 0:
            e["tie_crossing_words"] = " ".join(A[i] for i, _ in moved)
        if moved and gain > 0:
            groups = {}
            for i, j in moved:
                groups.setdefault("rp_left_sbl_right" if i < len(Lr) else "rp_right_sbl_left", []).append((i, j))
            e["moved"] = []
            for direction, mv in sorted(groups.items()):
                ii, jj = [i for i, _ in mv], [j for _, j in mv]
                if direction == "rp_left_sbl_right":
                    rk, ri, sk_, sj = a, ii, b, [j - len(Ls) for j in jj]
                else:
                    rk, ri, sk_, sj = b, [i - len(Lr) for i in ii], a, jj
                rws, sws = pr[rk]["ws"], ps[sk_]["ws"]
                e["moved"].append({
                    "direction": direction, "count": len(mv), "words": " ".join(A[i] for i in ii),
                    "contiguous": max(ii) - min(ii) + 1 == len(ii),
                    "rp_verse": ref(rk), "rp_text": wit["rp"][rk][rws[min(ri)]["s"]:rws[max(ri)]["e"]],
                    "sbl_verse": ref(sk_), "sbl_text": wit["sbl"][sk_][sws[min(sj)]["s"]:sws[max(sj)]["e"]]})
        out.append(e)
    return out


def evaluate(formulae, wit, diff_verses, seams):
    """wit = {'rp': {k: raw}, 'sbl': {k: raw}} -> {name: entry}, {name: {w: run}}, prepared"""
    prepd = {w: prepare(t) for w, t in wit.items() if w in ("rp", "sbl")}
    alloc = [(s["left"], s["right"], s["seam"]) for s in seams if s["class"] == "allocation_differs"]
    runs, out = {}, {}
    for spec in formulae:
        rr = {w: run_formula(spec, wit[w], *prepd[w]) for w in ("rp", "sbl")}
        runs[spec["name"]] = rr
        a, b = set(rr["rp"]["verses"]), set(rr["sbl"]["verses"])
        sc, used = [], set()
        for rl, rrt, lab in alloc:
            for x, y in ((rl, rrt), (rrt, rl)):
                if x in a and x not in b and y in b and y not in a:
                    sc.append({"seam": lab, "rp_verse": x, "sbl_verse": y, "rp_quote": rr["rp"]["quotes"][x],
                               "sbl_quote": rr["sbl"]["quotes"][y]})
                    used |= {x, y}
        dis = []
        for r in sorted((a ^ b) - used, key=vk):
            dis.append({"verse": r, "rp": r in a, "sbl": r in b,
                        "rp_quote": rr["rp"]["quotes"].get(r), "sbl_quote": rr["sbl"]["quotes"].get(r),
                        "cause": ("wording (RP and SBLGNT skeletons differ in this verse)" if vk(r) in diff_verses else
                                  "position or constraint class only (same skeleton; the editions punctuate "
                                  "differently)")})
        cons = {k: spec[k] for k in ("positions", "ungoverned", "governed", "oun") if k in spec}
        e = {"family": spec["family"], "gloss": spec["gloss"], "pattern": spec["alts"],
             "constraints": cons or None,
             "count_rp": len(rr["rp"]["verses"]), "verses_rp": rr["rp"]["verses"],
             "count_sbl": len(rr["sbl"]["verses"]), "verses_sbl": rr["sbl"]["verses"],
             "witness_disagreements": dis, "seam_cases": sc,
             "positions_rp": rr["rp"]["positions"], "positions_sbl": rr["sbl"]["positions"],
             "quotes_rp": rr["rp"]["quotes"], "quotes_sbl": rr["sbl"]["quotes"],
             "matched_rp": rr["rp"]["matched"], "matched_sbl": rr["sbl"]["matched"]}
        if spec["family"].startswith("hortatory"):
            e["governors_rp"], e["governors_sbl"] = rr["rp"]["governors"], rr["sbl"]["governors"]
        if spec["family"].startswith("citation"):
            e["following_rp"], e["following_sbl"] = rr["rp"]["follow"], rr["sbl"]["follow"]
        srd = {}
        for w in ("rp", "sbl"):
            only = sorted(set(rr[w]["substring"]) - set(rr[w]["bounded_unconstrained"]), key=vk)
            srd[w] = {"substring_count": len(rr[w]["substring"]),
                      "word_bounded_unconstrained_count": len(rr[w]["bounded_unconstrained"]),
                      "substring_only_verses": only}
        e["substring_reading"] = srd
        if rr["sbl"]["signed"]:
            e["sbl_hits_with_a_critical_sign_inside"] = rr["sbl"]["signed"]
        out[spec["name"]] = e
    return out, runs, prepd


# ---------------------------------------------------------------- selftest over synthetic lines
def selftest():
    rp = {(1, 1): "Πίστει νοοῦμεν κατηρτίσθαι τοὺς αἰῶνας.",
          (1, 2): "Φοβηθῶμεν οὖν μήποτε καταλειπομένης ἐπαγγελίας.",
          (1, 3): "διό, καθὼς λέγει τὸ πνεῦμα τὸ ἅγιον, Σήμερον ἐὰν τῆς φωνῆς αὐτοῦ ἀκούσητε.",
          (1, 4): "Ὅθεν, ἀδελφοὶ ἅγιοι, κατανοήσατε τὸν ἀπόστολον.",
          (1, 5): "ἵνα λάβωμεν ἔλεος, ἀμήν.",
          (1, 6): "πολυτρόπως τοῖς προφήταις ἐλάλησεν ἡμῖν ἐν υἱῷ,",
          (1, 7): "ὃν ἔθηκεν κληρονόμον.",
          (1, 8): "διότι οὐκ ἀπιστίᾳ.",
          (1, 9): "εἰς τὸν αἰῶνα κατὰ τὴν τάξιν Μελχισεδέκ.",
          (1, 10): "κατὰ τοσοῦτον κρείττονος."}
    sbl = dict(rp)
    sbl[(1, 9)] = "εἰς τὸν αἰῶνα."
    sbl[(1, 10)] = "κατὰ τοσοῦτο καὶ κρείττονος."
    sbl[(1, 3)] = "διό, καθὼς ⸀λέγει τὸ πνεῦμα τὸ ἅγιον, Σήμερον ἐὰν τῆς φωνῆς αὐτοῦ ἀκούσητε."
    sbl[(1, 5)] = "ἵνα λάβωμεν ἔλεος."
    sbl[(1, 6)] = "πολυτρόπως τοῖς προφήταις"
    sbl[(1, 7)] = "ἐλάλησεν ἡμῖν ἐν υἱῷ, ὃν ἔθηκεν κληρονόμον."
    names = ["pistei_anaphora", "pistei_any", "hort_subj1pl", "hort_subj1pl_with_oun", "subj1pl_governed",
             "cit_kathos_legei", "cit_legei", "cit_legei_pneuma_hagion", "voc_adelphoi_hagioi", "inf_hothen",
             "inf_dio", "close_amen"]
    specs = [s for s in FORMULAE if s["name"] in names] + [F("st_seam", "selftest", ["ελαλησεν ημιν"], "seam probe")]
    wit = {"rp": rp, "sbl": sbl}
    diff = {k for k in rp if G.skeleton(rp[k]) != G.skeleton(sbl[k])}
    seams = compute_seams(wit, {w: prepare(t) for w, t in wit.items()})
    E, _, _ = evaluate(specs, wit, diff, seams)
    alloc = [s for s in seams if s["class"] == "allocation_differs"]
    fol = E["cit_legei_pneuma_hagion"]["following_rp"].get("Heb.1.3", [{}])[0]
    sg = E["cit_kathos_legei"].get("sbl_hits_with_a_critical_sign_inside", [])
    am = E["close_amen"]["witness_disagreements"]
    return [
        ("selftest: the pistei anaphora line hits at a sentence start, in both witnesses",
         E["pistei_anaphora"]["verses_rp"] == ["Heb.1.1"] == E["pistei_anaphora"]["verses_sbl"]
         and E["pistei_anaphora"]["positions_rp"]["Heb.1.1"] == ["sentence_start"]),
        ("selftest: φοβηθῶμεν οὖν is hortatory with οὖν; ἵνα λάβωμεν is governed, not hortatory",
         E["hort_subj1pl"]["verses_rp"] == ["Heb.1.2"] and E["hort_subj1pl_with_oun"]["verses_rp"] == ["Heb.1.2"]
         and E["subj1pl_governed"]["verses_rp"] == ["Heb.1.5"]
         and E["subj1pl_governed"]["governors_rp"]["Heb.1.5"] == ["ινα"]),
        ("selftest: καθὼς λέγει τὸ πνεῦμα τὸ ἅγιον hits in both witnesses and records the following words, which "
         "collate at tier byte",
         E["cit_kathos_legei"]["verses_rp"] == ["Heb.1.3"] == E["cit_kathos_legei"]["verses_sbl"]
         and fol.get("text") == "Σήμερον ἐὰν τῆς φωνῆς αὐτοῦ ἀκούσητε"
         and G.collate(fol["text"], rp[(1, 3)]) == "byte"),
        ("selftest: the vocative ἀδελφοὶ ἅγιοι hits; ὅθεν opens its sentence",
         E["voc_adelphoi_hagioi"]["verses_rp"] == ["Heb.1.4"]
         and E["inf_hothen"]["positions_rp"]["Heb.1.4"] == ["sentence_start"]),
        ("selftest: an SBLGNT critical sign inside the pattern span does not break the match, and the signed quote "
         "collates at tier byte against SBLGNT",
         len(sg) == 1 and sg[0]["found_if_signs_were_not_separators"] is True
         and G.collate(sg[0]["quote"], sbl[(1, 3)]) == "byte"),
        ("selftest: an RP/SBLGNT pair where only RP hits (ἀμήν) is a wording disagreement",
         E["close_amen"]["verses_rp"] == ["Heb.1.5"] and E["close_amen"]["verses_sbl"] == []
         and len(am) == 1 and am[0]["verse"] == "Heb.1.5" and am[0]["cause"].startswith("wording")),
        ("selftest: the seam pair is found as an allocation seam with its moved words, and the hit across it is a "
         "seam case, not a disagreement",
         [s["seam"] for s in alloc] == ["1:6|1:7"]
         and alloc[0]["moved"][0]["words"] == "ελαλησεν ημιν εν υιω"
         and alloc[0]["moved"][0]["direction"] == "rp_left_sbl_right"
         and E["st_seam"]["witness_disagreements"] == []
         and [(c["rp_verse"], c["sbl_verse"]) for c in E["st_seam"]["seam_cases"]] == [("Heb.1.6", "Heb.1.7")]),
        ("selftest: a seam where one witness omits words and a shared word can align on either side (κατά) is an "
         "alignment tie, not an allocation seam",
         [s["class"] for s in seams if s["seam"] == "1:9|1:10"] in (["crossing_is_an_alignment_tie"],
                                                                     ["same_allocation_wording_differs"])),
        ("selftest: a substring reading (διό inside διότι) and the word-bounded reading are counted apart",
         E["inf_dio"]["substring_reading"]["rp"]["substring_count"] == 2
         and E["inf_dio"]["substring_reading"]["rp"]["word_bounded_unconstrained_count"] == 1),
    ]


# ---------------------------------------------------------------- the WEB face
def parse_web(raw):
    """verse -> raw segments (the [v] line's text, then continuation lines without their markers), plus the bare ¶
    starts and the mid-verse lines, read straight from Heb_web_clean.txt"""
    segs_, starts, mid, lines = {}, [], {}, raw.split("\n")
    ch, last, pending = None, None, False
    counts = collections.Counter()
    for n, line in enumerate(lines, 1):
        if line.startswith("===== HEBREWS "):
            ch = int(line.split()[2])
        elif line.startswith("[v] "):
            num, _, text = line[4:].partition(" ")
            last = (ch, int(num))
            segs_[last] = [text.strip()]
            counts["verse_lines"] += 1
            if pending:
                starts.append(last)
                pending = False
        elif line == "¶":
            pending = True
            counts["bare_pilcrow_lines"] += 1
        elif line.strip():
            t = line.strip()
            kind = None
            for mark in ("|q1", "|q2", "|nb", "|m", "¶"):
                if t.startswith(mark):
                    kind = mark
                    t = t[len(mark):].strip()
            counts["continuation_" + (kind or "plain")] += 1
            if t:
                segs_[last].append(t)
                if kind in ("|m", "¶", "|nb"):
                    mid[last] = {"line_number": n, "line": line, "previous_line": lines[n - 2],
                                 "kind": {"|m": "`|m` continuation line with text",
                                          "¶": "`¶` paragraph line with text",
                                          "|nb": "`|nb` line with text"}[kind]}
    return segs_, starts, mid, dict(sorted(counts.items()))


def web_slice(segments, kws, pad=25):
    for s in segments:
        for kw in kws:
            i = s.find(kw)
            if i >= 0:
                return s[max(0, i - pad):i + len(kw) + pad]
    return segments[0][:60]


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ---------------------------------------------------------------- the build
def build(root, st):
    A = [(n, ok) for n, ok in st]
    inputs = {name: sha256_file(root / name) for name in INPUTS}
    W = G.load_witnesses()
    wit = {"rp": W["rp"], "sbl": W["sbl"]}
    web = W["web"]
    pm = G.load_pmarks()
    om = json.loads((root / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    vi = json.loads((root / "verse_inventory.json").read_text(encoding="utf-8"))
    chk = json.loads((root / "web_greek_verse_check.json").read_text(encoding="utf-8"))
    web_raw = (root / "Heb_web_clean.txt").read_text(encoding="utf-8")
    VERSES = set(wit["rp"])
    chapters = sorted({c for c, _ in VERSES})

    # numbering
    A.append(("13 chapters; 303 verses in RP, in SBLGNT and in the WEB, the same refs in all three",
              len(chapters) == EXPECT["chapters"] and chapters == list(range(1, 14))
              and len(wit["rp"]) == len(wit["sbl"]) == len(web) == EXPECT["verses"]
              and set(wit["rp"]) == set(wit["sbl"]) == set(web)
              and all(len([1 for c, _ in VERSES if c == ch]) == G.LAST_VERSE[ch] for ch in chapters)))
    A.append(("identity numbering: web_greek_offset_map.json identity_throughout and ref_offset_zero_throughout true, "
              "0 zones; verse_inventory numbering_face WEB; heb_lib SBL_ABSENT and WEB_EMPTY empty; web_to_greek is "
              "identity and sbl_prints true on every verse, None outside the book",
              om.get("identity_throughout") is True and om.get("ref_offset_zero_throughout") is True
              and om.get("zones") == [] and vi.get("numbering_face") == "WEB" and not G.SBL_ABSENT and not G.WEB_EMPTY
              and all(G.web_to_greek(*k) == k and G.greek_to_web(*k) == k and G.sbl_prints(*k) for k in VERSES)
              and G.web_to_greek(13, 26) is None and G.web_to_greek(14, 1) is None))
    A.append(("web_greek_verse_check.json per chapter: WEB = RP = SBLGNT = the measured count",
              all(p.get("rp") == p.get("sbl") == p.get("web") == G.LAST_VERSE[int(c)]
                  for c, p in chk["per_chapter"].items())
              and len(chk["per_chapter"]) == 13))

    # pmarks facts stated in the brief
    rpp = list(pm["rp_paragraph_starts"])
    wpp = list(pm["web_paragraph_starts"])
    wmid = list(pm["web_paragraph_midverse"])
    sites = pm["sbl_variant_sites"]
    diffs_pm = list(pm["rp_sbl_differences"])
    A.append(("pmarks_Heb.json: 23 RP pilcrow verses (0 mid-verse), 83 WEB paragraph starts plus 3 mid-verse starts "
              "(1:5, 2:8, 10:16), 115 SBLGNT sign-site verses, 119 RP/SBLGNT differing verses, 11 WEB footnote verses; "
              "every RP pilcrow verse is a WEB paragraph start",
              len(rpp) == EXPECT["rp_pilcrow"] and not pm["rp_paragraph_midverse"] and len(wpp) == EXPECT["web_start"]
              and sorted(wmid, key=vk) == EXPECT["web_mid"] and len(sites) == EXPECT["sign_sites"]
              and len(diffs_pm) == EXPECT["rp_sbl_diff"] and len(pm["web_footnote_verses"]) == EXPECT["web_fn"]
              and set(rpp) <= set(wpp)))
    diff_verses = {k for k in VERSES if G.skeleton(wit["rp"][k]) != G.skeleton(wit["sbl"][k])}
    A.append(("RP/SBLGNT differing verses measured here (skeleton inequality) equal pmarks_Heb.json rp_sbl_differences",
              {ref(k) for k in diff_verses} == set(diffs_pm)))
    sign_verses = {k for k in VERSES if any(c in SIGLA for c in wit["sbl"][k])}
    A.append(("SBLGNT verses carrying a critical sign equal pmarks_Heb.json sbl_variant_sites",
              {ref(k) for k in sign_verses} == set(sites)))

    # the WEB face, read from the clean file
    wsegs, wstarts, wmidl, wcounts = parse_web(web_raw)
    A.append(("the WEB clean file: 303 verse lines; the verse after each bare ¶ line equals pmarks web_paragraph_starts; "
              "the verses of the mid-verse lines with text equal pmarks web_paragraph_midverse",
              len(wsegs) == 303 and {ref(k) for k in wstarts} == set(wpp) and len(wstarts) == len(wpp)
              and {ref(k) for k in wmidl} == set(wmid)))
    fn_verses = {ref(k) for k, s in wsegs.items() if "[fn" in " ".join(s)}
    A.append(("WEB footnote verses in the clean file equal pmarks_Heb.json web_footnote_verses",
              fn_verses == set(pm["web_footnote_verses"])))
    WQ = []  # WEB quotations: each must be byte-exact in Heb_web_clean.txt
    GQ = []  # Greek quotations: (text, witness, key); each must collate at tier byte

    # G4: character census of both Greek witnesses
    g4 = {}
    for w in ("rp", "sbl"):
        cnt = collections.Counter(ch for t in wit[w].values() for ch in t if unicodedata.category(ch)[0] not in "LM")
        census = {"U+%04X %s" % (ord(ch), unicodedata.name(ch, "?")): n for ch, n in sorted(cnt.items())}
        editorial = {ch: n for ch, n in cnt.items()
                     if unicodedata.category(ch) in ("Ps", "Pe", "Pd", "Pi", "Pf", "Sm", "So", "Sk", "Sc")
                     and ch not in "’" and ch not in NONTEXT}
        sites_ed = {}
        in_word = 0
        for k in sorted(wit[w]):
            t = wit[w][k]
            for i, ch in enumerate(t):
                if ch in editorial:
                    sites_ed.setdefault("U+%04X" % ord(ch), []).append(ref(k))
                    if 0 < i < len(t) - 1 and unicodedata.category(t[i - 1])[0] == "L" \
                            and unicodedata.category(t[i + 1])[0] == "L":
                        in_word += 1
        g4[w] = {"census": census,
                 "u2e00_block_signs": {"U+%04X" % ord(c): cnt.get(c, 0) for c in SIGLA},
                 "double_brackets_u27e6_u27e7": sum(cnt.get(c, 0) for c in BRACKETS),
                 "signs_in_u2e00_u2e7f_outside_u2e00_u2e03": sum(n for c, n in cnt.items()
                                                                  if "⸄" <= c <= "⹿"),
                 "editorial_brackets_and_dashes": {"U+%04X %s" % (ord(c), unicodedata.name(c, "?")): n
                                                   for c, n in sorted(editorial.items())},
                 "editorial_sites": {k2: sorted(set(v), key=vk) for k2, v in sorted(sites_ed.items())},
                 "editorial_chars_inside_a_word": in_word}
    sign_change = [ref(k) for k in sorted(sign_verses) if G.skeleton(wit["sbl"][k]) != sign_glued(wit["sbl"][k])]
    g4_other = sum(sum(g4[w]["editorial_brackets_and_dashes"].values()) for w in g4)
    gap_g4 = {"measured": g4,
              "sbl_verses_whose_skeleton_changes_if_signs_are_deleted": sign_change,
              "other_editorial_bracket_or_sign_count": g4_other,
              "statement": ("greek_lib's sigla scan covers U+2E00-U+2E05. Neither witness carries a double bracket "
                            "(U+27E6/7) or any sign in U+2E04-U+2E7F; RP carries no U+2E00-block sign; SBLGNT carries "
                            "U+2E00, U+2E02 and U+2E03 only. Outside that block the census finds %d editorial "
                            "bracket or dash characters (counted, not ruled): RP's hyphen-minus used as a dash and "
                            "SBLGNT's parentheses; none stands inside a word, and skeleton() turns each into a "
                            "separator. Deleting every SBLGNT sign changes the skeleton of %d of the %d signed verses, "
                            "so no sign sits inside a word and no sign can break a word-bounded skeleton match."
                            % (g4_other, len(sign_change), len(sign_verses)))}
    A.append(("G4: no double bracket and no sign outside U+2E00-U+2E03 in either Greek witness; no editorial bracket or "
              "dash inside a word; deleting the SBLGNT signs changes no verse's skeleton",
              all(g4[w]["double_brackets_u27e6_u27e7"] == 0 and g4[w]["signs_in_u2e00_u2e7f_outside_u2e00_u2e03"] == 0
                  and g4[w]["editorial_chars_inside_a_word"] == 0 for w in g4)
              and g4["rp"]["u2e00_block_signs"] == {"U+%04X" % ord(c): 0 for c in SIGLA} and not sign_change))

    # G3: the verse seams, measured exhaustively
    prepd0 = {w: prepare(t) for w, t in wit.items()}
    seams = compute_seams(wit, prepd0)
    alloc = [s for s in seams if s["class"] == "allocation_differs"]
    unaligned = [s["seam"] for s in seams if "boundary_inside_unaligned_region" in s]
    for s in alloc:
        for m in s["moved"]:
            GQ.append((m["rp_text"], "rp", vk(m["rp_verse"])))
            GQ.append((m["sbl_text"], "sbl", vk(m["sbl_verse"])))
    seam_classes = collections.Counter(s["class"] for s in seams)
    A.append(("G3: 302 seams measured; the allocation seam list contains 1:1|1:2",
              len(seams) == 302 and "1:1|1:2" in [s["seam"] for s in alloc]))

    # formulae
    formulae, runs, prepd = evaluate(FORMULAE, wit, diff_verses, seams)
    member_of = {m: (f, role) for f, role, ms in CONST_FAMILIES for m in ms}
    for n, e in formulae.items():
        f_role = member_of.get(n)
        e["const_family"] = f_role[0] if f_role else None
        e["onset_candidate"] = bool(f_role and f_role[1] == "onset_candidate")
    pos_census = {w: dict(sorted(collections.Counter(p for k in prepd[w][0] for p in prepd[w][1][k]["pos"]).items()))
                  for w in prepd}

    # census coverage of the hand-written forms
    toks = {w: {t for k in VERSES for t in (x["sk"] for x in prepd[w][1][k]["ws"])} for w in prepd}
    alltok = toks["rp"] | toks["sbl"]
    subj_found = sorted(t for t in alltok if t.endswith(("ωμεν", "ωμεθα")))
    A.append(("census: every skeleton token ending -ωμεν/-ωμεθα in either witness is a SUBJ1PL form",
              set(subj_found) <= set(SUBJ1PL)))
    lex_cov = {n: sorted(t for t in alltok if t.startswith(LEX_PREFIX[n])) for n in LEX_ALTS}
    A.append(("census: every token carrying a lexical family's prefix is one of that family's alternatives",
              all(set(v) <= set(LEX_ALTS[n]) for n, v in lex_cov.items())))

    # paragraph marks and overlays
    rps, wps, wms = set(rpp), set(wpp), set(wmid)
    wpm = wps | wms
    for n, e in formulae.items():
        ov = {}
        for w in ("rp", "sbl"):
            vs = e["verses_" + w]
            ov[w + "_hits_on_rp_pilcrow"] = sum(1 for r in vs if r in rps)
            ov[w + "_hits_on_web_paragraph_start"] = sum(1 for r in vs if r in wps)
            ov[w + "_hits_on_web_paragraph_start_or_midverse"] = sum(1 for r in vs if r in wpm)
        ov["hits_on_web_midverse_verses"] = sorted(set(e["verses_rp"] + e["verses_sbl"]) & wms, key=vk)
        e["paragraph_overlay"] = ov
    for k, m in wmidl.items():
        WQ.append(m["line"].strip())
    g1_changes = {n: {"rp_on_web_start": e["paragraph_overlay"]["rp_hits_on_web_paragraph_start"],
                      "rp_on_web_start_or_midverse": e["paragraph_overlay"]["rp_hits_on_web_paragraph_start_or_midverse"],
                      "sbl_on_web_start": e["paragraph_overlay"]["sbl_hits_on_web_paragraph_start"],
                      "sbl_on_web_start_or_midverse":
                          e["paragraph_overlay"]["sbl_hits_on_web_paragraph_start_or_midverse"],
                      "midverse_verses_hit": e["paragraph_overlay"]["hits_on_web_midverse_verses"]}
                  for n, e in formulae.items() if e["paragraph_overlay"]["hits_on_web_midverse_verses"]}
    gap_g1 = {"measured": {ref(k): m for k, m in sorted(wmidl.items())},
              "web_paragraph_starts_bare": len(wps), "web_paragraph_starts_with_midverse": len(wpm),
              "formulae_whose_overlap_changes": g1_changes,
              "formulae_unchanged": len(formulae) - len(g1_changes),
              "statement": ("pmarks_Heb.json lists 1:5, 2:8 and 10:16 as WEB mid-verse paragraph starts, apart from its "
                            "83 bare starts. The clean WEB carries a `|m` continuation line with the text 'and again,' "
                            "in 1:5 and a `¶` line with text in 2:8 and in 10:16 (each line is quoted with its "
                            "predecessor). For each formula, paragraph_overlay counts its hits against the 83 bare "
                            "starts and against those plus the three; formulae_whose_overlap_changes lists every "
                            "formula with a hit in one of the three verses, so a consumer sees the count both ways. "
                            "Whether the three are paragraph starts is not ruled here (for_fable_end_review).")}
    paragraph_marks = {
        "gloss": ("edition paragraphing from pmarks_Heb.json: RP pilcrows (removed from Heb_rp.txt) and WEB `\\p`/`\\m` "
                  "starts. Evidence, never a driver (E-23)."),
        "rp_pilcrow": {"count": len(rpp), "verses": sorted(rpp, key=vk)},
        "rp_pilcrow_midverse": {"count": 0, "verses": []},
        "web_paragraph_start": {"count": len(wpp), "verses": sorted(wpp, key=vk)},
        "web_paragraph_midverse": {"count": len(wmid), "verses": sorted(wmid, key=vk)},
        "web_paragraph_start_or_midverse": {"count": len(wpm), "verses": sorted(wpm, key=vk)},
        "overlap": {"count": len(rps & wps), "verses": sorted(rps & wps, key=vk)},
        "rp_only": {"count": len(rps - wps), "verses": sorted(rps - wps, key=vk)},
        "web_only": {"count": len(wps - rps), "verses": sorted(wps - rps, key=vk)},
        "g1": gap_g1["statement"]}

    # Greek quotations from formulae
    for n, e in formulae.items():
        for w in ("rp", "sbl"):
            for r, q in e["quotes_" + w].items():
                GQ.append((q, w, vk(r)))
            for r, fl in e.get("following_" + w, {}).items():
                for f in fl:
                    if f["text"]:
                        GQ.append((f["text"], w, vk(r)))
                    if f.get("next_verse_opening"):
                        GQ.append((f["next_verse_opening"], w, vk(f["next_verse"])))
        for s in e.get("sbl_hits_with_a_critical_sign_inside", []):
            GQ.append((s["quote"], "sbl", vk(s["verse"])))

    # constants
    csc = {"face": "WEB",
           "face_equals_rp": True,
           "face_equals_sbl": True,
           "identity_statement": ("Hebrews numbering is identity: web_greek_offset_map.json identity_throughout true, "
                                  "ref_offset_zero_throughout true, 0 zones. The WEB, RP and SBLGNT faces are equal in "
                                  "every verse (303), so each pair below is at once a WEB, an RP and an SBLGNT verse. "
                                  "Refs agree at every seam; at an allocation seam (totals.allocation_seams) the Greek "
                                  "words on each side differ between the witnesses."),
           "face_basis": ("Romans' citation_sweep.py reads every *_PAIRS key and DEVICE_NO_ONSET from the inventory's "
                          "citation_sweep_constants at run time (lines 322-350), states the face as WEB, equal to RP "
                          "verse for verse, so that one set serves web:, rp: and sbl: (lines 49-50, 322-324), and in "
                          "the onset arm converts a row's opening ref with web_to_greek before the membership test "
                          "(lines 573-575). So the DEVICE arm compares on the Greek face reached from the WEB face. In "
                          "Hebrews heb_lib.web_to_greek is the identity on all 303 verses (None outside the book) and "
                          "sbl_prints is true on every verse, so these pairs are on the WEB face and equal the RP and "
                          "the SBLGNT face verse for verse. A consumer still converts through the range-guarded "
                          "function and asserts identity_throughout before relying on it."),
           "pairs_taken_from": "the RP (primary) verse lists; any SBLGNT-only hit is listed separately",
           "family_membership_notes": {
               "CITATION": ("verbs of speaking that introduce a quotation (λέγει, εἴρηκεν, (προ)ειρηκέναι, "
                            "(προ)είρηται, μαρτυρεῖ, μαρτυρεῖται, διεμαρτύρατο, λέγων, λέγοντος, ἐν τῷ λέγεσθαι, "
                            "εἶπεν, ὁ λαλήσας πρὸς αὐτόν). The verb is counted wherever it stands, including inside "
                            "a quotation (cit_legei_kyrios lists the quoted 'says the Lord' verses); the inventory "
                            "records the following words and never decides where a quotation ends. εἶπον (1st sg) "
                            "and γέγραπται are measured as controls, not members."),
               "HORTATORY": ("hort_subj1pl: the first person plural subjunctive forms of SUBJ1PL except ὁρῶμεν "
                             "(indicative and subjunctive coincide), not governed by a GOVERNOR in its sentence within "
                             "the verse. The governor test is a heuristic: subj1pl_governed lists what it excludes, "
                             "with each governor."),
               "ECHONTES_OUN": "ἔχοντες οὖν, kept apart from HORTATORY: a participle, not a subjunctive",
               "INFERENTIAL": "διό, ὅθεν, διὰ τοῦτο, τοιγαροῦν, κεφάλαιον δέ, τοίνυν",
               "VOCATIVE": "ἀδελφοί (with or without ἅγιοι) and ἀγαπητοί",
               "PISTEI": "πίστει opening a sentence or a verse; pistei_any counts every πίστει",
               "WARNING": ("βλέπετε, πῶς ἡμεῖς ἐκφευξόμεθα, ἀδύνατον γάρ; role evidence: whether each hit is a "
                           "warning is not ruled here")},
           "family_members": {f: m for f, _, m in CONST_FAMILIES},
           "family_role": {f: r for f, r, _ in CONST_FAMILIES},
           "family_role_statement": ("onset_candidate / closing_candidate / evidence is this lane's label for the "
                                     "writer's hypotheses (a refrain CLOSES a unit), not a ruling. Romans' "
                                     "DEVICE_FAMILIES rule (citation_sweep lines 335-340) makes every *_PAIRS key that "
                                     "is not an _SBL_ONLY_PAIRS or _PA_PAIRS companion a family; the lexical "
                                     "recurrences are therefore kept out of this block.")}
    for fam, _, members in CONST_FAMILIES:
        a = sorted({r for m in members for r in formulae[m]["verses_rp"]}, key=vk)
        b = sorted({r for m in members for r in formulae[m]["verses_sbl"]} - set(a), key=vk)
        csc[fam + "_PAIRS"] = [list(vk(r)) for r in a]
        csc[fam + "_SBL_ONLY_PAIRS"] = [list(vk(r)) for r in b]
    csc["DEVICE_NO_ONSET"] = []
    csc["DEVICE_NO_ONSET_statement"] = (
        "empty: no Hebrews ruling restricts onsets at any device. Romans', John's and 1 Corinthians' DEVICE_NO_ONSET "
        "were also empty and Ezekiel's came from that book's own ruling; none carries over. These constants record "
        "facts only (which verses carry which form), never an onset rule.")
    seam_verse_refs = {s[x] for s in alloc for x in ("left", "right")}
    cae = {}
    for fam, _, members in CONST_FAMILIES:
        rp_set = {tuple(p) for p in csc[fam + "_PAIRS"]}
        trig = WEB_TRIGGERS.get(fam, [])
        wv = sorted({k for k, t in web.items() for kw in trig if kw in t})
        fa = {r for m in members for r in formulae[m]["verses_rp"]}
        fb = {r for m in members for r in formulae[m]["verses_sbl"]}
        fsc = {v for m in members for c in formulae[m]["seam_cases"] for v in (c["rp_verse"], c["sbl_verse"])}
        cae[fam] = {"rp_pairs": len(rp_set), "sbl_only_pairs": len(csc[fam + "_SBL_ONLY_PAIRS"]),
                    "rp_sbl_disagreements": sorted((fa ^ fb) - fsc, key=vk),
                    "member_formula_disagreements": sorted({d["verse"] for m in members
                                                            for d in formulae[m]["witness_disagreements"]}, key=vk),
                    "seam_cases": sorted({c["seam"] for m in members for c in formulae[m]["seam_cases"]}),
                    "pairs_at_an_allocation_seam_verse": sorted({ref(k) for k in rp_set} & seam_verse_refs, key=vk),
                    "web_triggers": trig, "web_trigger_verses": len(wv),
                    "web_trigger_verses_not_in_pairs": [ref(k) for k in wv if k not in rp_set],
                    "pairs_without_web_trigger": [ref(k) for k in sorted(rp_set) if trig and k not in set(wv)]}
        cae[fam]["closed_formula_clean"] = (not cae[fam]["rp_sbl_disagreements"] and not cae[fam]["sbl_only_pairs"]
                                            and not cae[fam]["seam_cases"]
                                            and not cae[fam]["pairs_at_an_allocation_seam_verse"] and bool(rp_set)
                                            and bool(trig) and not cae[fam]["web_trigger_verses_not_in_pairs"]
                                            and not cae[fam]["pairs_without_web_trigger"])
    csc["claim_arm_evidence"] = cae
    clean = [f for f, v in cae.items() if v["closed_formula_clean"]]
    csc["claim_arm_candidates_measured_clean"] = clean
    csc["claim_arm_statement"] = (
        "Romans' citation_sweep arms eight families (DEVICE_CLAIM_RX, lines 388-416), each keyed on a closed Greek "
        "formula whose RP and SBLGNT verses equal its _PAIRS, never on an English word. closed_formula_clean applies "
        "Romans' tests here, per family (no RP/SBLGNT disagreement, no SBLGNT-only pair, WEB trigger verses equal to "
        "the pairs), plus two Hebrews tests (no seam case, no pair at an allocation-seam verse). The families that pass "
        "are listed in claim_arm_candidates_measured_clean. A family whose closed Greek formula is clean while its "
        "English triggers are not may still carry a Greek-only arm; the port lane decides; this lane measures.")
    csc["consumer_keys_absent_in_heb"] = {
        "<FAMILY>_PA_PAIRS": "absent: Hebrews has no PA; Romans' reader tolerates the absence (lines 346-349)",
        "doxology_hits": "absent: Hebrews has no doxology zone (SBLGNT prints all 303 verses); no key replaces it",
        "romans_claim_families": {
            f: ("present in Hebrews as %s (%d RP pairs)" % (f, len(csc[f + "_PAIRS"])) if f + "_PAIRS" in csc
                else "absent: no Hebrews family; see rom_key_crosswalk.citation_sweep_constants")
            for f in ("ME_GENOITO", "APOSTROPHE", "APPEAL", "OU_MONON_DE", "PRESCRIPT", "COMMENDATION",
                      "GRACE_BENEDICTION", "PEACE_BENEDICTION")},
        "note": ("Romans' DEVICE_CLAIM_RX keys GRACE_BENEDICTION on 'η χαρισ του κυριου ημων' and APPEAL on "
                 "'παρακαλω (ουν|δε) υμασ'; Hebrews' grace formula is 'η χαρισ μετα παντων υμων' (rom_grace_tou_kyriou "
                 "measures Romans' form on Hebrews). A port re-keys any arm it keeps on the Hebrews formula in "
                 "family_members, never on Romans'.")}
    A.append(("citation_sweep constants equal the union of their families' RP verse lists; SBL-only lists are disjoint "
              "from them and hold only verses SBLGNT prints; DEVICE_NO_ONSET is empty",
              all(csc[f + "_PAIRS"] == [list(vk(r)) for r in sorted({r for m in ms for r in formulae[m]["verses_rp"]},
                                                                     key=vk)]
                  and not ({tuple(p) for p in csc[f + "_PAIRS"]} & {tuple(p) for p in csc[f + "_SBL_ONLY_PAIRS"]})
                  and all(tuple(p) in wit["sbl"] for p in csc[f + "_SBL_ONLY_PAIRS"])
                  for f, _, ms in CONST_FAMILIES) and csc["DEVICE_NO_ONSET"] == []))
    A.append(("the lexical recurrences carry onset_candidate false and stand in no citation_sweep constant",
              all(formulae[n]["onset_candidate"] is False and formulae[n]["const_family"] is None for n in LEX_ALTS)))

    # reading candidates
    cands = []
    for key, label, vs, members, kws in CANDIDATES:
        listed = ["Heb." + v for v in vs]
        hit_union = sorted({r for m in members for w in ("rp", "sbl") for r in formulae[m]["verses_" + w]}, key=vk)
        for r, off in [(x, False) for x in listed] + [(x, True) for x in hit_union if x not in listed]:
            k = vk(r)
            hr = [m for m in members if r in formulae[m]["verses_rp"]]
            hs = [m for m in members if r in formulae[m]["verses_sbl"]]
            sc = [c for m in members for c in formulae[m]["seam_cases"] if r in (c["rp_verse"], c["sbl_verse"])]
            cls = ("present_both_witnesses" if hr and hs else "at_seam" if sc else "present_rp_only" if hr else
                   "present_sbl_only" if hs else "absent_both_witnesses")
            ws = web_slice(wsegs[k], kws)
            WQ.append(ws)
            c = {"family": key, "candidate": label, "verse": r, "on_orchestrator_list": not off, "class": cls,
                 "formulae_hit_rp": hr, "formulae_hit_sbl": hs,
                 "positions_rp": formulae[hr[0]]["positions_rp"][r] if hr else None,
                 "quote_rp": formulae[hr[0]]["quotes_rp"][r] if hr else None,
                 "quote_sbl": formulae[hs[0]]["quotes_sbl"][r] if hs else None,
                 "seam_cases": sc, "rp_pilcrow": r in rps, "web_paragraph_start": r in wps,
                 "web_midverse_start": r in wms, "sbl_sign_site": r in sites, "rp_sbl_wording_differs": k in diff_verses,
                 "web": ws}
            cands.append(c)
    cand_classes = collections.Counter(c["class"] for c in cands)

    # crosswalk
    def mc(n):
        return "%s %d RP / %d SBLGNT" % (n, formulae[n]["count_rp"], formulae[n]["count_sbl"])

    fam_x = {}
    for rf, (hf, meas) in ROM_FAMILIES.items():
        total = sum(formulae[n]["count_rp"] + formulae[n]["count_sbl"] for n in meas)
        if hf is None and total:
            hf_out = "measured_present_not_a_family: " + ", ".join(n for n in meas if formulae[n]["count_rp"]
                                                                    + formulae[n]["count_sbl"])
            why = "Romans' form stands in Hebrews but is no Hebrews device family here; the counts are recorded"
        elif hf is None:
            hf_out, why = None, "no Hebrews counterpart: Romans' form measures 0 in both witnesses of Hebrews"
        else:
            hf_out, why = hf, "Hebrews family of the same function; its own forms are written from Hebrews bytes"
        fam_x[rf] = {"heb_family": hf_out, "reason": why, "measurement": [mc(n) for n in meas]}
    heb_only = sorted({spec["family"] for spec in FORMULAE} - {v[0] for v in ROM_FAMILIES.values() if v[0]})
    top_x = {k: {"heb_key": k, "reason": "same role"} for k in ROM_TOP_KEYS}
    top_x["john_key_crosswalk"] = {"heb_key": "rom_key_crosswalk", "reason": "the predecessor crosswalk, re-pointed to "
                                                                             "Romans (this file's predecessor)"}
    top_x["numbering"]["reason"] = "identity, 0 zones (Romans: offset zero, 4 zones)"
    top_x["totals"]["reason"] = ("same role; Romans' sbl_absent and web_empty_marker have no Hebrews instance (0 and "
                                 "none) and are dropped; allocation_seams is added (G3)")
    top_x["paragraph_marks"]["reason"] = ("same role; Romans' *_without_m_8_37 and g5 are replaced by "
                                          "web_paragraph_start_or_midverse and g1")
    top_x["gaps"]["reason"] = ("Hebrews' gaps are G1 (WEB mid-verse breaks; Romans G5 analogue), G3 (seam allocation; "
                               "new) and G4 (character census; Romans G3 analogue); Romans' G4 (16:25 marker) and G6 "
                               "(doxology) have no Hebrews instance")
    csc_x = {k: k for k in ROM_CSC_FIXED}
    csc_x["doxology_hits"] = None
    csc_x["doxology_hits_statement"] = None
    csc_x["consumer_keys_absent_in_rom"] = "consumer_keys_absent_in_heb"
    for f in ROM_CONST_FAMILIES:
        for suf in ("_PAIRS", "_SBL_ONLY_PAIRS"):
            csc_x[f + suf] = (f + suf) if (f + suf) in csc else None
    rom_x = {"source": "Rom/rom_device_inventory.json sha256 " + ROM_INVENTORY_SHA,
             "top_level": top_x, "formula_families": fam_x,
             "heb_families_without_a_romans_counterpart": heb_only,
             "citation_sweep_constants": csc_x,
             "citation_sweep_constants_null_reason": (
                 "a null Romans constant has no Hebrews family: its formula measures 0 in Hebrews or stands in Hebrews "
                 "outside any device family (formula_families gives the counts); doxology_hits is null because "
                 "Hebrews has no doxology zone"),
             "formula_entry_fields": {"in_doxology": None, "sbl_absent_hits": None,
                                      "sbl_hits_with_a_critical_sign_inside": "sbl_hits_with_a_critical_sign_inside",
                                      "added": ["seam_cases", "matched_rp", "matched_sbl", "following_rp",
                                                "following_sbl", "governors_rp", "governors_sbl", "onset_candidate",
                                                "const_family"]}}

    # gaps
    gap_g3 = {"seams_measured": len(seams), "classes": dict(sorted(seam_classes.items())),
              "allocation_seams": [{k: s[k] for k in ("seam", "left", "right", "lcs_gain_from_crossing", "moved",
                                                       "moved_with_a_wording_difference") if k in s} for s in alloc],
              "alignment_ties_not_counted": [{k: s[k] for k in ("seam", "tie_crossing_words",
                                                                "boundary_inside_unaligned_region") if k in s}
                                             for s in seams if s["class"] == "crossing_is_an_alignment_tie"],
              "seams_with_a_boundary_inside_an_unaligned_region": unaligned,
              "per_seam": {s["seam"]: s["class"] for s in seams},
              "method": ("at each of the 302 seams (every consecutive verse pair, chapter crossings included) the RP "
                         "skeleton words of the two verses and the SBLGNT skeleton words of the same two verses are "
                         "compared. identical: both sides equal word for word. Otherwise the exact LCS of the joined "
                         "pair (words free to cross the seam) is compared with the LCS of the left verses plus the LCS "
                         "of the right verses (no word crosses): allocation_differs when crossing matches strictly "
                         "more words (lcs_gain_from_crossing > 0); crossing_is_an_alignment_tie when difflib's "
                         "alignment crosses but crossing gains nothing (a shared word could align on either side, so "
                         "the crossing is not evidence of a move); same_allocation_wording_differs otherwise. For an "
                         "allocation seam the moved words are difflib.SequenceMatcher's (autojunk off) aligned words "
                         "that change side, and moved_with_a_wording_difference lists replaced words that sit on "
                         "opposite sides in the two witnesses (a spelling variant that moves with the seam)."),
              "statement": ("%d allocation seam(s): %s. The staging heuristic found 1:1|1:2 only; this measure is "
                            "exhaustive over the 302 seams." % (len(alloc), ", ".join(s["seam"] for s in alloc)))}
    totals = {"verses": {"rp": len(wit["rp"]), "sbl": len(wit["sbl"]), "web": len(web)}, "chapters": len(chapters),
              "verses_per_chapter": {str(c): G.LAST_VERSE[c] for c in chapters},
              "rp_sbl_differing_verses": len(diff_verses),
              "allocation_seams": [s["seam"] for s in alloc],
              "sbl_critical_signs": {"U+%04X" % ord(c): n for c, n in
                                     sorted(collections.Counter(ch for t in wit["sbl"].values() for ch in t
                                                                if ch in SIGLA).items())},
              "sbl_sign_site_verses": len(sign_verses),
              "sbl_hits_with_a_sign_inside_the_span": sum(len(e.get("sbl_hits_with_a_critical_sign_inside", []))
                                                          for e in formulae.values()),
              "subj1pl_tokens_found": subj_found, "lexical_prefix_tokens_found": lex_cov}

    fable = fable_items(formulae, csc, gap_g1, gap_g3, gap_g4)
    attribution = {"greek": ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT "
                             "(CC BY 4.0), secondary; their attribution terms travel with any quotation"),
                   "english": "World English Bible (WEB); its attribution terms travel with any quotation"}
    inv = {"book": BOOK, "produced_by": PRODUCED_BY,
           "witness": {"primary": "rp (Robinson-Pierpont Byzantine Textform, Heb_rp.txt)",
                       "secondary": "sbl (SBLGNT, Heb_sbl.txt, critical signs kept inline)",
                       "english_face": "web (World English Bible, Heb_web_clean.txt)", "ruling": "OW-31"},
           "numbering": {"statement": ("identity: WEB, RP and SBLGNT print the same 303 verses in 13 chapters "
                                       "(web_greek_offset_map.json identity_throughout true, ref_offset_zero_throughout "
                                       "true, 0 zones). A WEB ref is the RP ref and the SBLGNT ref; no dual is "
                                       "written. The refs agree at every seam; the words do not at "
                                       + ", ".join(s["seam"] for s in alloc) + " (gaps.G3)."),
                         "zones": [], "identity_throughout": True, "ref_offset_zero_throughout": True},
           "numbering_face": "WEB",
           "numbering_face_obligation_on_consumers": (
               "every ref here is on the WEB face, declared as in verse_inventory.json (numbering_face WEB). In Hebrews "
               "the WEB face and both Greek faces coincide in every verse (303). A consumer converts through "
               "heb_lib.web_to_greek (range-guarded), asserts identity_throughout true before relying on identity, "
               "never carries identity to another book, and treats an allocation seam (totals.allocation_seams) as a "
               "place where the same ref holds different Greek in RP and SBLGNT."),
           "method": ("skeleton match (greek_lib.skeleton through heb_lib) of skeleton-Greek word sequences on word "
                      "tokens, re-checked word-bounded with greek_lib.bounded_find; ' ... ' is a gap of 0-%d words; "
                      "counts are of VERSES containing a form, per witness; positions from edition punctuation; "
                      "hortatory forms tested for a governing conjunction in their sentence; citation hits record "
                      "the %d following words; seams aligned with difflib" % (GAP, FOLLOW)),
           "inputs": inputs,
           "web_format": {"line_counts": wcounts, "verses": len(wsegs),
                          "midverse_lines": {ref(k): m["line"] for k, m in sorted(wmidl.items())},
                          "note": ("Heb_web_clean.txt: chapter banners, `[v] N` verse lines, bare `¶` paragraph "
                                   "lines, poetry continuations (`|q1`, `|q2`), one `|m` line with text and two "
                                   "`¶` lines with text; no empty marker")},
           "totals": totals, "position_census": pos_census, "formulae": formulae,
           "paragraph_marks": paragraph_marks, "citation_sweep_constants": csc, "reading_candidates": cands,
           "reading_candidate_classes": dict(sorted(cand_classes.items())),
           "how_these_are_used": HOW, "rom_key_crosswalk": rom_x, "for_fable_end_review": fable,
           "gaps": {"G1": gap_g1, "G3": gap_g3, "G4": gap_g4}, "logic_changes": LOGIC_CHANGES,
           "attribution": attribution}

    # global assertions
    def lists_ok():
        for n, e in formulae.items():
            for w in ("rp", "sbl"):
                if any(vk(r) not in wit[w] for r in e["verses_" + w]):
                    return False
        for f, _, _ in CONST_FAMILIES:
            if any(tuple(p) not in wit["rp"] for p in csc[f + "_PAIRS"]):
                return False
            if any(tuple(p) not in wit["sbl"] for p in csc[f + "_SBL_ONLY_PAIRS"]):
                return False
        return all(vk(c["verse"]) in VERSES for c in cands)

    A.append(("every verse listed exists in the witness it is listed for", lists_ok()))
    A.append(("every count equals the length of its verse list",
              all(e["count_rp"] == len(e["verses_rp"]) and e["count_sbl"] == len(e["verses_sbl"])
                  for e in formulae.values())
              and all(v["count"] == len(v["verses"]) for v in paragraph_marks.values()
                      if isinstance(v, dict) and "count" in v)))
    A.append(("every hit of every pattern is found word-bounded (greek_lib.bounded_find) in its witness's skeleton",
              all(any(bounded_in_alt(a, prepd[w][1][vk(r)]["sk"]) for a in FMAP[n]["alts"])
                  for n, e in formulae.items() for w in ("rp", "sbl") for r in e["verses_" + w])))
    bad_g = [(q[:30], w, k) for q, w, k in GQ if G.collate(q, wit[w][k]) != "byte"]
    A.append(("every Greek quotation (%d) is found by heb_lib.collate at tier byte in its witness" % len(GQ),
              not bad_g and len(GQ) > 0))
    bad_w = [q for q in WQ if q not in web_raw]
    A.append(("every WEB quotation (%d) is found byte-exact in Heb_web_clean.txt" % len(WQ), not bad_w and len(WQ) > 0))
    A.append(("the seam list (G3) contains 1:1|1:2", "1:1|1:2" in totals["allocation_seams"]))
    dumped = json.dumps(inv, ensure_ascii=False)
    bad_refs = sorted({m.group(0) for m in re.finditer(r"Heb\.(\d+)\.(\d+)", dumped)
                       if (int(m.group(1)), int(m.group(2))) not in VERSES and not m.group(0).startswith("Heb.1.")}
                      | {m.group(0) for m in re.finditer(r"Heb\.1\.(\d+)", dumped) if (1, int(m.group(1))) not in VERSES})
    A.append(("every Heb.C.V ref written anywhere in the output names a verse of the book", not bad_refs))
    A.append(("every C:V|C:V seam label names two consecutive verses of the book",
              all(vk(s["left"]) in VERSES and vk(s["right"]) in VERSES for s in seams)))
    inv["self_assertions"] = [{"assertion": n, "result": bool(ok)} for n, ok in A]
    diag = {"bad_greek_quotes": bad_g[:5], "bad_web_quotes": bad_w[:5], "bad_refs": bad_refs[:5],
            "subj1pl_not_covered": sorted(set(subj_found) - set(SUBJ1PL)),
            "lex_not_covered": {n: sorted(set(v) - set(LEX_ALTS[n])) for n, v in lex_cov.items()
                                if set(v) - set(LEX_ALTS[n])}}
    return inv, A, diag


FMAP = {s["name"]: s for s in FORMULAE}

HOW = [
    "Every list is a fact (which verses carry which form, per witness). No list is a boundary, and none is a ruling.",
    "The campaign rules stand: a refrain CLOSES a unit, and a seam is assessed from BOTH sides.",
    "An onset_candidate family names verses at which the writer may TEST an onset hypothesis; a hit is never a verdict, "
    "and the absence of a hit rules nothing out.",
    "A citation verb is counted wherever it stands, including inside a quotation (a quoted 'says the Lord', a quoted "
    "διό). following_rp / following_sbl give the words after each hit so the writer can see what the formula "
    "introduces; the inventory never decides where a quotation ends.",
    "HORTATORY rests on a governor heuristic (ἵνα, ἐάν, ἐάνπερ, κἄν, μήποτε, ὅπως, ὅταν before the form in its sentence "
    "within the verse) and leaves out ὁρῶμεν; subj1pl_governed and subj1pl_all_forms show what that excludes. Test "
    "the class before relying on it.",
    "Lexical recurrences (onset_candidate false) are counted so the strategy can test inclusio claims; they are not "
    "devices and stand in no citation_sweep constant.",
    "RP is primary: every _PAIRS list comes from RP; an SBLGNT-only hit is listed in _SBL_ONLY_PAIRS and never widens "
    "a claim arm; where RP and SBLGNT differ both are reported and neither is preferred.",
    "At an allocation seam (totals.allocation_seams) a boundary cuts different Greek in RP and SBLGNT: quote RP, and "
    "disclose the SBLGNT allocation; a hit that differs only across such a seam is a seam case.",
    "Paragraph marks are evidence, never drivers. The three WEB mid-verse starts (1:5, 2:8, 10:16; gap G1) are tier-4 "
    "translation formatting inside or after quotations; each formula's overlap is given both ways.",
    "Positions (sentence_start, after_comma, ...) come from edition punctuation, which RP and SBLGNT supply "
    "differently; a position difference is not a wording difference.",
    "Counts are of verses, not of occurrences; a verse with two hits counts once.",
    "Numbering is identity: a pair is a WEB, RP and SBLGNT verse at once. Assert identity_throughout before relying on "
    "it, and never carry it to another book.",
]


def fable_items(f, csc, g1, g3, g4):
    hort_dis = f["hort_subj1pl"]["witness_disagreements"]
    fam_dis = {fam: v["rp_sbl_disagreements"] for fam, v in csc["claim_arm_evidence"].items()
               if v["rp_sbl_disagreements"] or v["sbl_only_pairs"]}
    return [
        {"item": "G1: are the WEB mid-verse breaks in 1:5 (`|m` 'and again,'), 2:8 and 10:16 (`¶` lines with "
                 "text) paragraph starts?",
         "measurement": "%d formulae have a hit in one of the three verses; their overlap counts both ways are in "
                        "gaps.G1.formulae_whose_overlap_changes" % len(g1["formulae_whose_overlap_changes"])},
        {"item": "G3: at an allocation seam, which witness's allocation does a row boundary follow, and is a boundary "
                 "there admissible at all?",
         "measurement": "; ".join("%s: %s%s" % (s["seam"], "; ".join("%d words %s ('%s')" % (m["count"],
                                                                                           m["direction"], m["words"])
                                                                     for m in s["moved"]),
                                                 "".join(" + replaced '%s'/'%s'" % (u["rp_words"], u["sbl_words"])
                                                         for u in s.get("moved_with_a_wording_difference", [])))
                                  for s in g3["allocation_seams"])
                        + "; alignment ties not counted: %s" % (", ".join(t["seam"] for t in
                                                                          g3["alignment_ties_not_counted"]) or "none")},
        {"item": "claim arm: which family, if any, may carry a claim arm (closed_formula_clean is this lane's "
                 "measurement, not a decision)",
         "measurement": "clean: %s" % (", ".join(csc["claim_arm_candidates_measured_clean"]) or "none")},
        {"item": "HORTATORY class: the governor heuristic and the exclusion of ὁρῶμεν decide membership; are the "
                 "witness-specific forms hortatory?",
         "measurement": "; ".join("%s RP %s / SBLGNT %s (rp '%s', sbl '%s')" % (d["verse"], d["rp"], d["sbl"],
                                                                                d["rp_quote"], d["sbl_quote"])
                                  for d in hort_dis) or "no RP/SBLGNT disagreement"},
        {"item": "citation verbs inside quotations: does a family pair that stands inside a quoted text count as a "
                 "device verse?",
         "measurement": "cit_legei_kyrios (λέγει κύριος) stands in RP %s; following words are recorded per hit"
                        % ", ".join(f["cit_legei_kyrios"]["verses_rp"])},
        {"item": "families with an RP/SBLGNT disagreement or an SBLGNT-only pair: is the RP-only pair a device verse "
                 "in a row that quotes RP and discloses SBLGNT?",
         "measurement": "; ".join("%s: %s" % (k, ", ".join(v) or "SBLGNT-only pairs only") for k, v in fam_dis.items())
                        or "none"},
        {"item": "G4: SBLGNT's parentheses and RP's dashes are edition punctuation outside greek_lib's sigla scan; "
                 "should the substrate scan name them?",
         "measurement": "%d characters; none inside a word" % g4["other_editorial_bracket_or_sign_count"]},
    ]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(HERE))
    ap.add_argument("--out", default=None)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    bind(root)
    st = selftest()
    if a.selftest:
        for n, ok in st:
            print(("PASS " if ok else "FAIL ") + n)
        print("selftest %d/%d" % (sum(ok for _, ok in st), len(st)))
        return 0 if all(ok for _, ok in st) else 1
    inv, A, diag = build(root, st)
    bad = [n for n, ok in A if not ok]
    if bad:
        for n in bad:
            print("FAIL " + n)
        print("DIAG " + json.dumps(diag, ensure_ascii=False)[:1500])
        print("NOT WRITTEN: %d of %d assertions failed" % (len(bad), len(A)))
        return 1
    out = Path(a.out) if a.out else root / "heb_device_inventory.json"
    text = json.dumps(inv, ensure_ascii=False, indent=1) + "\n"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("WROTE %s sha256 %s; %d/%d assertions hold" % (out, hashlib.sha256(text.encode("utf-8")).hexdigest(),
                                                         len(A), len(A)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
