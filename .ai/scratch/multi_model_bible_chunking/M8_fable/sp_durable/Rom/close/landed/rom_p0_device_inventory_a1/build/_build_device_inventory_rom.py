#!/usr/bin/env python3
"""ROMANS device inventory - the letter's own structural signals, counted from Greek witness bytes. Ported in form
(not content) from John's _build_device_inventory_john.py (sha256 4fb9ae3d...); every difference beyond book tokens is
listed in LOGIC_CHANGES.

Built by lane rom_p0_device_inventory_a1#e1 on claude-opus-5-5 (grader_fallback, OW-25): a recorded downgrade, not an
equivalence.

WHAT THIS IS. It COUNTS recurring forms of Romans (the diatribe question and answer, the apostrophe, the epistolary
frame, citation formulae, inferential and transition markers, the vocative, doxologies and amen) and records where
they stand. It decides no boundary and rules on nothing. The campaign rules stand: a refrain CLOSES a unit, and a seam
is assessed from BOTH sides. Pronoun shifts (the "I" of 7:7-25, the "we" shifts) are not pattern families and are not
counted.

EVERY COUNT IS A SKELETON MATCH. greek_lib.skeleton (through rom_lib): NFD, combining marks removed, casefold, final
sigma -> σ, elision deleted; punctuation, symbols and the SBLGNT critical signs U+2E00-U+2E03 become separators. A
pattern is a list of alternative skeleton word sequences, matched by token equality and re-checked with
greek_lib.bounded_find; an alternative may carry ' ... ', a gap of 0 to GAP words inside the verse. Counts are of
VERSES containing a form, per witness.

TWO WITNESSES, ONE LANGUAGE. Robinson-Pierpont (RP, primary) and SBLGNT (secondary), OW-31. A verse SBLGNT does not
print (14:24-26) is sbl_absent: never a disagreement and never a zero.

REFS. Offset zero, NOT identity: WEB and RP print the same 433 verses; SBLGNT prints 430 (no 14:24-26). 4 zones in
web_greek_offset_map.json: 14:24, 14:25, 14:26 absent_in_sbl; 16:25 web_empty_marker (a WEB marker carrying only a
footnote; not a verse of any witness, never listed here, and no pattern can hit it).

USAGE. Installed at SP/Rom it reads its sibling inputs, imports tools/rom_lib.py beside them (by exact path; sys.path
is never changed), and writes rom_device_inventory.json beside itself.
  --root DIR --out FILE   redirect the inputs (and the rom_lib import) and the output
  --selftest              run the synthetic self-test only (writes nothing)
It exits non-zero, and writes nothing, unless every self-assertion holds.
"""
import argparse
import hashlib
import importlib.util
import json
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = "Rom"
INPUTS = ["Rom_rp.txt", "Rom_sbl.txt", "Rom_web_clean.txt", "pmarks_Rom.json", "web_greek_offset_map.json",
          "verse_inventory.json", "web_greek_verse_check.json", "tools/rom_lib.py",
          "../../greek_substrate/tools/greek_lib.py"]
PRODUCED_BY = {"attempt_id": "rom_p0_device_inventory_a1", "execution_id": "rom_p0_device_inventory_a1#e1",
               "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25)",
               "statement": "a recorded downgrade, not an equivalence: this lane ran on claude-opus-5-5 under OW-25"}
STOPS = {".": "full_stop", ";": "question", ";": "question", "·": "ano_teleia", "·": "ano_teleia",
         "!": "exclamation"}
SIGLA = "⸀⸁⸂⸃⸄⸅"
BRACKETS = "⟦⟧"
NONTEXT = SIGLA + BRACKETS
GAP = 4
SENT = ["sentence_start"]
DOXOLOGY = [(14, 24), (14, 25), (14, 26)]
WEB_EMPTY_REF = (16, 25)
G = None  # rom_lib, bound by bind()
JOHN_INVENTORY_SHA = "e87fa3e45efe73937d7fd6774a7c27a45ae827b61d2fa2a7ca4e2957c3ecfb4e"

LOGIC_CHANGES = [
    {"change": "rom_lib is bound in place of john_lib (by exact path, importlib), and greek_lib is checked to be the "
               "one at root/../../greek_substrate/tools",
     "reason": "book library; same no-sys.path rule"},
    {"change": "PA handling removed: no PA_VERSES, no in_pa, no *_PA_PAIRS, no PA zone assertions; in_doxology per "
               "formula and witness (hits inside 14:24-26) takes in_pa's place",
     "reason": "Romans has no PA; its contested passage is the closing doxology, which RP and WEB print at 14:24-26 and "
               "SBLGNT prints nowhere"},
    {"change": "the WEB parser skips the empty 16:25 marker (it opens no verse) and G4 measures what a naive parse "
               "would have done",
     "reason": "Romans' WEB carries an empty verse marker (`[v] 25 [fn]`); John had none"},
    {"change": "numbering assertions replaced: 4 zones (3 absent_in_sbl at 14:24-26, 1 web_empty_marker at 16:25), "
               "SBLGNT 430 of 433, chapter 14 the only divergent chapter",
     "reason": "Romans' offset map; John's had 12 zones (5:4 and 11 PA.csv verses)"},
    {"change": "found_if_signs_kept is measured on a skeleton in which each critical sign is glued (replaced by a "
               "non-separator private-use character) rather than John's sign_blind text, which also kept punctuation",
     "reason": "John's sign_blind reading confounds signs with commas; the Romans measure isolates the sign"},
    {"change": "G3 is a full character census of both Greek witnesses (every non-letter, non-mark character, by "
               "class), replacing John's G1 (the 2 PA double brackets)",
     "reason": "the brief asks whether either Romans witness carries any editorial sign outside U+2E00-U+2E03, "
               "U+27E6/7 included; a census answers zero-or-not without assuming the set"},
    {"change": "G5 is the WEB `|m` line with no text before 8:37 (John's G5 was the `\\nb` at 8:1); paragraph_marks and "
               "paragraph_overlay carry the without-8:37 counts",
     "reason": "pmarks_Rom.json counts that `\\m` as a WEB paragraph start"},
    {"change": "John's G2 (repeated WEB mid-verse refs) is not a Romans gap: one mid-verse entry over one verse is "
               "measured and asserted in paragraph_marks",
     "reason": "pmarks_Rom.json web_paragraph_midverse has one entry"},
    {"change": "citation_sweep_constants carry no *_PA_PAIRS; the doxology hits of each family are a non-_PAIRS key "
               "(doxology_hits) so that John's DEVICE_FAMILIES suffix filter (citation_sweep lines 95-96) does not "
               "read them as a family; consumer_keys_absent_in_rom names the John keys a port must not read",
     "reason": "no PA; a *_DOXOLOGY_PAIRS key would be taken as a family by the inherited filter"},
    {"change": "the John formula set is not run; a small john_control set (jn_*) and a cor_control set measure John's "
               "and 1 Corinthians' families on Romans for the crosswalk",
     "reason": "the brief asks for the measurement that shows a John family has no Romans counterpart"},
    {"change": "the reading candidates add the class absent_rp_sbl_absent (a listed verse in 14:24-26 that RP does "
               "not hit and SBLGNT does not print)",
     "reason": "the amen candidate names 'the doxology', and the brief lists its verses for classification"},
    {"change": "a global assertion that 16:25 appears in no verse list of the output (formulae, constants, paragraph "
               "marks, candidates)",
     "reason": "gap G4"},
]


def bind(root):
    global G
    path = (root / "tools" / "rom_lib.py").resolve()
    have = sys.modules.get("rom_lib")
    if have is not None and Path(have.__file__).resolve() != path:
        raise SystemExit("rom_lib already bound to %s, not %s" % (have.__file__, path))
    if have is None:
        spec = importlib.util.spec_from_file_location("rom_lib", path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["rom_lib"] = mod
        spec.loader.exec_module(mod)
        have = mod
    want_g = (root / ".." / ".." / "greek_substrate" / "tools" / "greek_lib.py").resolve()
    if Path(have.g.__file__).resolve() != want_g:
        raise SystemExit("greek_lib bound to %s, not %s" % (have.g.__file__, want_g))
    G = have
    return have


def F(name, family, alts, gloss, **opt):
    return {"name": name, "family": family, "alts": alts, "gloss": gloss, **opt}


# ---------------------------------------------------------------- formulae (skeleton words; alternatives listed)
FORMULAE = [
    # the diatribe question and answer
    F("ti_oun_eroumen", "diatribe_question", ["τι ουν ερουμεν"], "τί οὖν ἐροῦμεν; 'what then shall we say?'"),
    F("ti_eroumen_bare", "diatribe_question", ["τι ερουμεν"], "τί ἐροῦμεν without οὖν"),
    F("ti_oun_any", "diatribe_question", ["τι ουν"], "τί οὖν, any continuation (includes τί οὖν ἐροῦμεν)"),
    F("ti_oun_bare", "diatribe_question", ["τι ουν"], "τί οὖν; standing alone (the next word is behind edition "
      "punctuation, or the verse ends)", followed_by_punct=True),
    F("ti_gar", "diatribe_question", ["τι γαρ"], "τί γάρ 'what then? / for what?'"),
    F("e_agnoeite", "diatribe_question", ["η αγνοειτε"], "ἢ ἀγνοεῖτε 'or do you not know?'"),
    F("e_ouk_oidate", "diatribe_question", ["η ουκ οιδατε"], "ἢ οὐκ οἴδατε 'or do you not know?'"),
    F("ouk_oidate_any", "diatribe_question_control", ["ουκ οιδατε"], "οὐκ οἴδατε, any (control)"),
    F("ereis_oun", "diatribe_objector", ["ερεισ ουν"], "ἐρεῖς οὖν 'you will say then' (the objector)"),
    F("lego_oun", "diatribe_question", ["λεγω ουν"], "λέγω οὖν 'I say then'"),
    F("alla_lego", "diatribe_question", ["αλλα λεγω"], "ἀλλὰ λέγω 'but I say'"),
    F("me_genoito", "diatribe_answer", ["μη γενοιτο"], "μὴ γένοιτο 'by no means'"),
    F("o_anthrope", "apostrophe", ["ω ανθρωπε"], "ὦ ἄνθρωπε 'O man' (the apostrophe)"),
    F("anthrope_any", "apostrophe_control", ["ανθρωπε"], "the vocative ἄνθρωπε, with or without ὦ (control)"),
    # the epistolary frame
    F("prescript_paulos_doulos", "epistolary_frame", ["παυλοσ δουλοσ"], "Παῦλος δοῦλος (the prescript)"),
    F("salutation_charis_hymin", "epistolary_frame", ["χαρισ υμιν και ειρηνη"], "χάρις ὑμῖν καὶ εἰρήνη"),
    F("thanksgiving_eucharisto", "epistolary_frame", ["ευχαριστω"], "εὐχαριστῶ, any position"),
    F("proton_men_eucharisto", "epistolary_frame", ["πρωτον μεν ευχαριστω"], "πρῶτον μὲν εὐχαριστῶ (thanksgiving)"),
    F("charis_to_theo", "epistolary_frame_control", ["χαρισ τω θεω", "χαρισ δε τω θεω"], "χάρις (δὲ) τῷ θεῷ"),
    F("disclosure_ou_thelo_agnoein", "disclosure", ["ου θελω ... υμασ αγνοειν", "ου γαρ θελω υμασ αγνοειν"],
      "οὐ θέλω ... ὑμᾶς ἀγνοεῖν (0-4 words after θέλω) or οὐ γὰρ θέλω ὑμᾶς ἀγνοεῖν: the disclosure formula, umbrella"),
    F("disclosure_ou_thelo_de", "disclosure", ["ου θελω δε υμασ αγνοειν"], "οὐ θέλω δὲ ὑμᾶς ἀγνοεῖν"),
    F("disclosure_ou_gar_thelo", "disclosure", ["ου γαρ θελω υμασ αγνοειν"], "οὐ γὰρ θέλω ὑμᾶς ἀγνοεῖν"),
    F("appeal_parakalo_oun_hymas", "appeal", ["παρακαλω ουν υμασ"], "παρακαλῶ οὖν ὑμᾶς (the appeal)"),
    F("appeal_parakalo_de_hymas", "appeal", ["παρακαλω δε υμασ"], "παρακαλῶ δὲ ὑμᾶς (the appeal)"),
    F("parakalo_any", "appeal_control", ["παρακαλω"], "παρακαλῶ, the first-person form only (control)"),
    F("travel_elthein_pros_hymas", "travel_notice", ["ελθειν προσ υμασ"], "ἐλθεῖν πρὸς ὑμᾶς"),
    F("travel_eleusomai", "travel_notice", ["ελευσομαι"], "ἐλεύσομαι 'I will come'"),
    F("travel_spania", "travel_notice", ["σπανιαν"], "Σπανίαν 'Spain'"),
    F("travel_poreuomai", "travel_notice", ["πορευομαι"], "πορεύομαι 'I am going'"),
    F("commendation_synistemi", "commendation", ["συνιστημι"], "συνίστημι 'I commend' (first person only)"),
    F("greeting_aspasasthe", "greeting", ["ασπασασθε"], "ἀσπάσασθε 'greet' (imperative)"),
    F("greeting_aspazontai", "greeting", ["ασπαζονται"], "ἀσπάζονται 'they greet'"),
    F("greeting_aspazetai", "greeting", ["ασπαζεται"], "ἀσπάζεται 'he greets'"),
    F("greeting_aspazomai", "greeting", ["ασπαζομαι"], "ἀσπάζομαι 'I greet'"),
    F("philema_hagion", "greeting", ["φιληματι αγιω"], "ἐν φιλήματι ἁγίῳ"),
    F("grace_benediction", "benediction", ["η χαρισ του κυριου"], "ἡ χάρις τοῦ κυρίου (the grace benediction)"),
    F("peace_benediction", "benediction", ["ο δε θεοσ τησ ειρηνησ"], "ὁ δὲ θεὸς τῆς εἰρήνης"),
    F("theos_tes_eirenes", "benediction_control", ["θεοσ τησ ειρηνησ"], "θεὸς τῆς εἰρήνης, any (control)"),
    # citation formulae
    F("kathos_gegraptai", "citation", ["καθωσ γεγραπται"], "καθὼς γέγραπται 'as it is written'"),
    F("kathaper_gegraptai", "citation", ["καθαπερ γεγραπται"], "καθάπερ γέγραπται 'just as it is written'"),
    F("gegraptai_gar", "citation", ["γεγραπται γαρ"], "γέγραπται γάρ 'for it is written'"),
    F("gegraptai_any", "citation_control", ["γεγραπται"], "γέγραπται, any (control)"),
    F("legei_he_graphe", "citation", ["λεγει η γραφη", "λεγει γαρ η γραφη", "η γραφη λεγει"],
      "λέγει (γὰρ) ἡ γραφή / ἡ γραφὴ λέγει"),
    F("esaias_legei_krazei", "citation", ["ησαιασ ... λεγει", "ησαιασ ... κραζει"],
      "Ἠσαΐας ... λέγει / κράζει (gapped)"),
    F("esaias_any", "citation_control", ["ησαιασ"], "Ἠσαΐας, any (control)"),
    F("david_legei", "citation", ["δαβιδ λεγει", "δαυιδ λεγει"], "Δαβὶδ (RP) / Δαυὶδ (SBLGNT) λέγει"),
    F("ho_nomos_legei", "citation", ["ο νομοσ λεγει", "ο νομοσ ελεγεν"], "ὁ νόμος λέγει / ἔλεγεν"),
    F("moses_graphei", "citation", ["μωσησ ... γραφει", "μωυσησ ... γραφει"],
      "Μωσῆς (RP) / Μωϋσῆς (SBLGNT) ... γράφει (gapped)"),
    F("moses_legei", "citation", ["μωσησ ... λεγει", "μωυσησ ... λεγει", "μωση ... λεγει", "μωυση ... λεγει", "μωσει ... λεγει", "μωυσει ... λεγει"],
      "Μωϋσῆς / Μωϋσῇ (RP), Μωϋσῆς / Μωϋσεῖ (SBLGNT) ... λέγει (gapped; the Μωσ- spellings are kept, 0 hits)"),
    F("legei_kyrios", "citation", ["λεγει κυριοσ"], "λέγει κύριος"),
    F("kathos_proeireken", "citation", ["καθωσ προειρηκεν"], "καθὼς προείρηκεν"),
    # inferential and transition markers
    F("ara_oun", "inferential", ["αρα ουν"], "ἄρα οὖν 'so then'"),
    F("dia_touto", "inferential", ["δια τουτο"], "διὰ τοῦτο 'therefore'"),
    F("nyni_de", "transition", ["νυνι δε"], "νυνὶ δέ 'but now'"),
    F("nyn_de", "transition_control", ["νυν δε"], "νῦν δέ (control)"),
    F("ou_monon_de", "transition", ["ου μονον δε"], "οὐ μόνον δέ 'not only so'"),
    # the vocative
    F("adelphoi_any", "vocative", ["αδελφοι"], "ἀδελφοί, with or without μου"),
    F("adelphoi_mou", "vocative", ["αδελφοι μου"], "ἀδελφοί μου"),
    # doxologies and amen
    F("amen", "doxology_amen", ["αμην"], "ἀμήν"),
    F("ho_he_doxa", "doxology", ["ω η δοξα"], "ᾧ ἡ δόξα"),
    F("auto_he_doxa", "doxology", ["αυτω η δοξα"], "αὐτῷ ἡ δόξα"),
    F("eulogetos_eis_tous_aionas", "doxology", ["ευλογητοσ εισ τουσ αιωνασ"], "εὐλογητὸς εἰς τοὺς αἰῶνας"),
    F("eis_tous_aionas", "doxology_control", ["εισ τουσ αιωνασ"], "εἰς τοὺς αἰῶνας, any (control)"),
    F("to_de_dynameno", "doxology", ["τω δε δυναμενω"], "τῷ δὲ δυναμένῳ (doxology onset)"),
    F("mono_sopho_theo", "doxology", ["μονω σοφω θεω"], "μόνῳ σοφῷ θεῷ"),
    # John families measured on Romans (crosswalk controls)
    F("jn_amen_amen", "john_control", ["αμην αμην"], "John DOUBLE_AMEN"),
    F("jn_ego_eimi", "john_control", ["εγω ειμι"], "John ego eimi families"),
    F("jn_meta_tauta", "john_control", ["μετα ταυτα", "μετα τουτο"], "John TRANSITION"),
    F("jn_heorte", "john_control", ["εορτη", "εορτην", "εορτησ", "πασχα"], "John FESTIVAL"),
    F("jn_semeion", "john_control", ["σημειον", "σημεια", "σημειων", "σημειοισ"], "John SIGN_COUNT"),
    F("jn_te_epaurion", "john_control", ["τη επαυριον", "τη ημερα τη τριτη"], "John DAY_SEQUENCE"),
    F("jn_hina_plerothe", "john_control", ["ινα πληρωθη", "ινα τελειωθη"], "John FULFILMENT"),
    F("jn_he_hora", "john_control", ["η ωρα", "ερχεται ωρα"], "John hour"),
    F("jn_hon_egapa", "john_control", ["ον ηγαπα", "ον εφιλει"], "John BELOVED_DISCIPLE"),
    F("jn_tauta_eipon", "john_control", ["ταυτα ειπων", "ταυτα λελαληκα", "ταυτα ελαλησεν"], "John SPEECH_CLOSING"),
    F("jn_touto_de_eipen", "john_control", ["τουτο δε ειπεν", "τουτο δε ελεγεν"], "John narrator aside"),
    F("jn_polla_men_oun", "john_control", ["πολλα μεν ουν", "ταυτα δε γεγραπται"], "John CLOSING_STATEMENT"),
    F("jn_place_closing", "john_control", ["ταυτα ... εγενετο", "ταυτα ειπεν εν"], "John PLACE_CLOSING"),
    # 1 Corinthians topic marker (John's consumer_keys_absent named it)
    F("cor_peri_de", "cor_control", ["περι δε"], "1Cor TOPIC_MARKER form περὶ δέ, any position"),
    F("cor_peri_de_sentence_start", "cor_control", ["περι δε"], "περὶ δέ at a sentence start", positions=SENT),
]

# citation_sweep families: (FAMILY, role, members); pairs = union of RP verse lists
CONST_FAMILIES = [
    ("DIATRIBE_QUESTION", "onset_candidate", ["ti_oun_any", "ti_eroumen_bare", "e_agnoeite", "e_ouk_oidate"]),
    ("DIATRIBE_OBJECTOR", "onset_candidate", ["ereis_oun"]),
    ("ME_GENOITO", "evidence", ["me_genoito"]),
    ("APOSTROPHE", "onset_candidate", ["o_anthrope"]),
    ("APPEAL", "onset_candidate", ["appeal_parakalo_oun_hymas", "appeal_parakalo_de_hymas"]),
    ("DISCLOSURE", "onset_candidate", ["disclosure_ou_thelo_agnoein"]),
    ("VOCATIVE", "onset_candidate", ["adelphoi_any"]),
    ("CITATION", "onset_candidate", ["kathos_gegraptai", "kathaper_gegraptai", "gegraptai_gar", "legei_he_graphe",
                                     "esaias_legei_krazei", "david_legei", "moses_graphei", "moses_legei",
                                     "kathos_proeireken"]),
    ("INFERENTIAL", "onset_candidate", ["ara_oun", "dia_touto"]),
    ("NYNI_DE", "onset_candidate", ["nyni_de"]),
    ("OU_MONON_DE", "evidence", ["ou_monon_de"]),
    ("PRESCRIPT", "onset_candidate", ["prescript_paulos_doulos"]),
    ("THANKSGIVING", "onset_candidate", ["proton_men_eucharisto"]),
    ("TRAVEL", "evidence", ["travel_elthein_pros_hymas", "travel_spania", "travel_poreuomai"]),
    ("COMMENDATION", "onset_candidate", ["commendation_synistemi"]),
    ("GREETING", "evidence", ["greeting_aspasasthe", "greeting_aspazontai", "greeting_aspazetai",
                              "greeting_aspazomai"]),
    ("GRACE_BENEDICTION", "closing_candidate", ["grace_benediction"]),
    ("PEACE_BENEDICTION", "closing_candidate", ["peace_benediction"]),
    ("DOXOLOGY", "closing_candidate", ["ho_he_doxa", "auto_he_doxa", "eulogetos_eis_tous_aionas"]),
    ("DOXOLOGY_AMEN", "closing_candidate", ["amen"]),
]
# English triggers in the WEB a claim arm would key on (measured, not ruled)
WEB_TRIGGERS = {"DIATRIBE_QUESTION": ["What then", "What shall we say"], "DIATRIBE_OBJECTOR": ["You will say"],
                "ME_GENOITO": ["May it never be"], "APOSTROPHE": ["O man"], "APPEAL": ["I urge", "I beg"],
                "DISCLOSURE": ["unaware", "ignorant"], "VOCATIVE": ["brothers"], "CITATION": ["written"],
                "INFERENTIAL": ["So then", "Therefore", "therefore"], "NYNI_DE": ["But now"],
                "OU_MONON_DE": ["Not only"], "PRESCRIPT": ["Paul, a servant"], "THANKSGIVING": ["I thank"],
                "TRAVEL": ["Spain"], "COMMENDATION": ["I commend"], "GREETING": ["Greet", "greet"],
                "GRACE_BENEDICTION": ["grace of our Lord"], "PEACE_BENEDICTION": ["God of peace"],
                "DOXOLOGY": ["glory forever", "blessed forever"], "DOXOLOGY_AMEN": ["Amen"]}

# the orchestrator's reading candidates (classified, not trusted): family, label, verses, member formulae, WEB keywords
CANDIDATES = [
    ("ti_oun_eroumen", "τί οὖν ἐροῦμεν", ["3.5", "4.1", "6.1", "7.7", "8.31", "9.14", "9.30"],
     ["ti_oun_eroumen", "ti_eroumen_bare"], ["What shall we say", "What then"]),
    ("me_genoito", "μὴ γένοιτο", ["3.4", "3.6", "3.31", "6.2", "6.15", "7.7", "7.13", "9.14", "11.1", "11.11"],
     ["me_genoito"], ["May it never be"]),
    ("kathos_gegraptai", "καθὼς γέγραπται",
     ["1.17", "2.24", "3.4", "3.10", "4.17", "8.36", "9.13", "9.33", "10.15", "11.26", "15.3", "15.9", "15.21"],
     ["kathos_gegraptai", "kathaper_gegraptai"], ["written"]),
    ("appeal", "παρακαλῶ (appeal)", ["12.1", "15.30", "16.17"],
     ["appeal_parakalo_oun_hymas", "appeal_parakalo_de_hymas"], ["I urge", "I beg"]),
    ("disclosure", "οὐ θέλω ὑμᾶς ἀγνοεῖν", ["1.13", "11.25"], ["disclosure_ou_thelo_agnoein"],
     ["unaware", "ignorant"]),
    ("adelphoi", "ἀδελφοί", ["1.13", "7.1", "7.4", "8.12", "10.1", "11.25", "12.1", "15.14", "15.30", "16.17"],
     ["adelphoi_any"], ["brothers"]),
    ("ara_oun", "ἄρα οὖν", ["5.18", "7.3", "7.25", "8.12", "9.16", "9.18", "14.12", "14.19"], ["ara_oun"],
     ["So then", "therefore", "Therefore"]),
    ("nyni_de", "νυνὶ δέ", ["3.21", "6.22", "7.6", "7.17", "15.23", "15.25"], ["nyni_de"], ["But now", "now"]),
    ("o_anthrope", "ὦ ἄνθρωπε", ["2.1", "2.3", "9.20"], ["o_anthrope"], ["O man", "man"]),
    ("amen", "ἀμήν (and the doxology 14:24-26)",
     ["1.25", "9.5", "11.36", "15.33", "16.24", "14.24", "14.25", "14.26"], ["amen"], ["Amen"]),
    ("aspasasthe", "ἀσπάσασθε", ["16.%d" % v for v in range(3, 17)], ["greeting_aspasasthe"], ["Greet"]),
]


# ---------------------------------------------------------------- the measuring core (used by selftest too)
def vk(s):
    c, v = s.split(".")[-2:]
    return (int(c), int(v))


def ref(k):
    return "%s.%d.%d" % (BOOK, k[0], k[1])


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


def followed_by_punct(p, j):
    ws = p["ws"]
    if j >= len(ws):
        return True
    return any(_punct(c) for c in p["raw"][ws[j - 1]["e"]:ws[j]["s"]])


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
            if spec.get("followed_by_punct") and not followed_by_punct(p, j):
                continue
            out.append((i, j, alt))
            break
    return out


def sign_glued(raw):
    """the skeleton with each critical sign glued to its neighbour (a private-use, non-separator character): what a
    sign would break if it were not a separator"""
    return G.skeleton("".join("" if c in SIGLA else c for c in raw))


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


def run_formula(spec, texts, order, prep):
    verses, positions, quotes, matched, signed = [], {}, {}, {}, []
    for k in order:
        h = match(prep[k], spec)
        if not h:
            continue
        r = ref(k)
        verses.append(r)
        ws = prep[k]["ws"]
        positions[r] = [prep[k]["pos"][i] for i, _, _ in h]
        i, j, alt = h[0]
        q = texts[k][ws[i]["s"]:ws[j - 1]["e"]]
        quotes[r] = q
        matched[r] = sorted({a for _, _, a in h})
        if any(c in SIGLA for c in q):
            kept = (" ... " not in alt) and G.bounded_in(alt, sign_glued(texts[k]), False)
            signed.append({"verse": r, "quote": q, "found_if_signs_were_not_separators": kept})
    sub = [ref(k) for k in order if any(substring_in(a, prep[k]["sk"]) for a in spec["alts"])]
    bnd = [ref(k) for k in order if any(bounded_in_alt(a, prep[k]["sk"]) for a in spec["alts"])]
    return {"verses": verses, "positions": positions, "quotes": quotes, "matched": matched, "signed": signed,
            "substring": sub, "bounded_unconstrained": bnd}


def evaluate(wit, diff_verses, sbl_absent, dox_refs):
    """wit = {'rp': {k: raw}, 'sbl': {k: raw}} -> {name: entry}, {name: {w: run}}, prepared"""
    prepd = {w: prepare(t) for w, t in wit.items()}
    absent = {ref(k) for k in sbl_absent}
    runs, out = {}, {}
    for spec in FORMULAE:
        rr = {w: run_formula(spec, wit[w], *prepd[w]) for w in ("rp", "sbl")}
        runs[spec["name"]] = rr
        a, b = set(rr["rp"]["verses"]), set(rr["sbl"]["verses"])
        dis = []
        for r in sorted((a ^ b) - absent, key=vk):
            dis.append({"verse": r, "rp": r in a, "sbl": r in b,
                        "rp_quote": rr["rp"]["quotes"].get(r), "sbl_quote": rr["sbl"]["quotes"].get(r),
                        "cause": ("wording (RP and SBLGNT skeletons differ in this verse)" if r in diff_verses else
                                  "position class only (same skeleton; the editions punctuate differently)")})
        cons = {k: spec[k] for k in ("positions", "followed_by_punct") if spec.get(k)}
        e = {"family": spec["family"], "gloss": spec["gloss"], "pattern": spec["alts"],
             "constraints": cons or None,
             "count_rp": len(rr["rp"]["verses"]), "verses_rp": rr["rp"]["verses"],
             "count_sbl": len(rr["sbl"]["verses"]), "verses_sbl": rr["sbl"]["verses"],
             "witness_disagreements": dis,
             "sbl_absent_hits": sorted(a & absent, key=vk),
             "in_doxology": {"rp": [r for r in rr["rp"]["verses"] if r in dox_refs],
                             "sbl": [r for r in rr["sbl"]["verses"] if r in dox_refs],
                             "sbl_note": "SBLGNT prints no verse of 14:24-26: its empty list is absence, not a zero"},
             "positions_rp": rr["rp"]["positions"], "positions_sbl": rr["sbl"]["positions"],
             "quotes_rp": rr["rp"]["quotes"], "quotes_sbl": rr["sbl"]["quotes"]}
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
    rp = {
        (1, 1): "Τί οὖν ἐροῦμεν; μὴ γένοιτο.",
        (1, 2): "καθὼς γέγραπται ὅτι Οὐκ ἔστιν δίκαιος.",
        (1, 3): "Παρακαλῶ οὖν ὑμᾶς, ἀδελφοί, παραστῆσαι τὰ σώματα.",
        (1, 4): "Οὐ θέλω δὲ ὑμᾶς ἀγνοεῖν, ἀδελφοί.",
        (1, 5): "καθὼς γέγραπται, Ὁ δὲ δίκαιος ἐκ πίστεως ζήσεται.",
        (1, 6): "ἀλλὰ μὴ γένοιτο.",
        (1, 7): "Τῷ δὲ δυναμένῳ ὑμᾶς στηρίξαι, ᾧ ἡ δόξα εἰς τοὺς αἰῶνας. ἀμήν.",
        (1, 8): "ὁ παρακαλῶν, ἐν τῇ παρακλήσει.",
        (1, 9): "Τί οὖν; προεχόμεθα;",
    }
    sbl = {k: t for k, t in rp.items() if k != (1, 7)}
    sbl[(1, 5)] = "καθὼς ⸀γέγραπται, Ὁ δὲ δίκαιος ἐκ πίστεως ζήσεται."
    sbl[(1, 6)] = "ἀλλὰ οὐ γένοιτο."
    absent = {(1, 7)}
    diff = {ref(k) for k in sbl if G.skeleton(rp[k]) != G.skeleton(sbl[k])}
    out, runs, prepd = evaluate({"rp": rp, "sbl": sbl}, diff, absent, {ref((1, 7))})
    V = lambda n, w="rp": out[n]["verses_" + w]
    R = lambda *vs: ["Rom.1.%d" % v for v in vs]
    tok_ok = all([w["sk"] for w in prepd[x][1][k]["ws"]] == G.skeleton(t[k]).split()
                 for x, t in (("rp", rp), ("sbl", sbl)) for k in t)
    sg = out["kathos_gegraptai"].get("sbl_hits_with_a_critical_sign_inside", [])
    quotes_ok = all(G.collate(q, (rp if w == "rp" else sbl)[vk(r)]) == "byte"
                    for e in out.values() for w in ("rp", "sbl") for r, q in e["quotes_" + w].items())
    res = [
        ("tokenisation equals greek_lib.skeleton(verse).split() (critical sign included)", tok_ok),
        ("diatribe question τί οὖν ἐροῦμεν at 1.1 only; τί οὖν standing alone (before ;) at 1.9 only",
         V("ti_oun_eroumen") == R(1) and V("ti_oun_bare") == R(9) and V("ti_oun_any") == R(1, 9)),
        ("diatribe answer μὴ γένοιτο at 1.1 and 1.6 (RP)", V("me_genoito") == R(1, 6)),
        ("citation formula καθὼς γέγραπται at 1.2 and 1.5 in both witnesses",
         V("kathos_gegraptai") == R(2, 5) and V("kathos_gegraptai", "sbl") == R(2, 5)),
        ("appeal παρακαλῶ οὖν ὑμᾶς at 1.3; disclosure οὐ θέλω δὲ ὑμᾶς ἀγνοεῖν at 1.4 (gapped and exact forms); "
         "vocative ἀδελφοί at 1.3 and 1.4",
         V("appeal_parakalo_oun_hymas") == R(3) and V("disclosure_ou_thelo_agnoein") == R(4)
         and V("disclosure_ou_thelo_de") == R(4) and V("adelphoi_any") == R(3, 4)),
        ("SBLGNT critical sign inside a pattern (1.5): the skeleton match still hits; a sign-glued reading would not",
         "Rom.1.5" in V("kathos_gegraptai", "sbl") and len(sg) == 1 and sg[0]["verse"] == "Rom.1.5"
         and sg[0]["found_if_signs_were_not_separators"] is False and "⸀" in sg[0]["quote"]),
        ("RP/SBLGNT pair where only one witness hits: μὴ γένοιτο RP-only at 1.6, disclosed as wording",
         V("me_genoito", "sbl") == R(1) and [d["verse"] for d in out["me_genoito"]["witness_disagreements"]] == R(6)
         and out["me_genoito"]["witness_disagreements"][0]["cause"].startswith("wording")),
        ("RP verse with no SBLGNT counterpart (doxology verse 1.7): sbl_absent_hits and in_doxology, never a "
         "disagreement",
         out["amen"]["sbl_absent_hits"] == R(7) and out["amen"]["witness_disagreements"] == []
         and out["amen"]["in_doxology"] == {"rp": R(7), "sbl": [], "sbl_note": out["amen"]["in_doxology"]["sbl_note"]}
         and V("ho_he_doxa") == R(7) and out["ho_he_doxa"]["witness_disagreements"] == []
         and V("to_de_dynameno") == R(7) and V("to_de_dynameno", "sbl") == []),
        ("substring vs word-bounded: παρακαλω inside παρακαλῶν is substring-only (1.8); bounded hits 1.3 only",
         V("parakalo_any") == R(3) and out["parakalo_any"]["substring_reading"]["rp"]["substring_only_verses"] == R(8)),
        ("every synthetic Greek quotation collates at tier byte in its witness", quotes_ok),
    ]
    return res


# ---------------------------------------------------------------- web text
def parse_web(raw):
    """{(c, v): [raw segments]} from Rom_web_clean.txt; the WEB_EMPTY marker opens no verse. Also returns the naive
    parse's keys (one that does not skip the marker) for G4, and the continuation line count."""
    verses, naive, cont, ch, cur, markers = {}, set(), 0, 0, None, []
    for line in raw.split("\n"):
        if line.startswith("===== ROMANS ") and line.endswith(" ====="):
            ch, cur = int(line.split()[2]), None
            continue
        if line.startswith("[v] "):
            n, text = line[4:].split(" ", 1)
            naive.add((ch, int(n)))
            if (ch, int(n)) in G.WEB_EMPTY:
                markers.append(line)
                cur = None
                continue
            cur = (ch, int(n))
            verses[cur] = [text]
            continue
        if line.strip() and line.strip() != "¶" and cur is not None:
            verses[cur].append(line)
            cont += 1
    return verses, naive, cont, markers


def web_slice(segments, kws, pad=25):
    for kw in kws:
        for seg in segments:
            i = seg.find(kw)
            if i >= 0:
                lo = seg.rfind(" ", 0, max(0, i - pad)) + 1 if i > pad else 0
                hi = seg.find(" ", i + len(kw) + pad)
                return seg[lo:hi if hi >= 0 else len(seg)], kw
    seg = segments[0]
    hi = seg.find(" ", 50)
    return seg[:hi if hi >= 0 else len(seg)], None


def token_context(text, idx, width=1):
    toks = text.split(" ")
    pos, ti = 0, 0
    for n, t in enumerate(toks):
        if pos <= idx < pos + len(t) + 1:
            ti = n
            break
        pos += len(t) + 1
    return " ".join(toks[max(0, ti - width):ti + width + 1])


# ---------------------------------------------------------------- main
def build(root):
    bind(root)
    raw = {n: (root / n).read_bytes() for n in INPUTS}
    inputs = {n: hashlib.sha256(b).hexdigest() for n, b in raw.items()}
    J = lambda n: json.loads(raw[n].decode("utf-8"))
    pm, omap, vinv, vchk = J("pmarks_Rom.json"), J("web_greek_offset_map.json"), J("verse_inventory.json"), \
        J("web_greek_verse_check.json")
    wit = {}
    for w, n in (("rp", "Rom_rp.txt"), ("sbl", "Rom_sbl.txt")):
        d = {}
        for line in raw[n].decode("utf-8").splitlines():
            key, text = line.split("\t", 1)
            assert key.split(".")[0] == BOOK
            d[vk(key)] = text
        wit[w] = d
    wtext = raw["Rom_web_clean.txt"].decode("utf-8")
    web, naive_web, cont_lines, empty_line = parse_web(wtext)
    webf = G.load_web_clean()
    A = []

    # totals, numbering, faces
    def per_ch(keys):
        return {str(c): sum(1 for k in keys if k[0] == c) for c in sorted({k[0] for k in keys})}
    pc = {w: per_ch(list(wit[w])) for w in ("rp", "sbl")}
    pc["web"] = per_ch(list(web))
    sbl_absent = sorted(set(wit["rp"]) - set(wit["sbl"]))
    A.append(("16 chapters; 433 verses in RP and in the WEB; 430 in SBLGNT, the absent verses being 14:24-26; 16:25 "
              "in no witness's verse list",
              len(pc["rp"]) == len(pc["web"]) == len(pc["sbl"]) == 16 and sum(pc["rp"].values()) == 433
              and sum(pc["web"].values()) == 433 and sum(pc["sbl"].values()) == 430 and sbl_absent == DOXOLOGY
              and set(wit["sbl"]) <= set(wit["rp"])
              and all(WEB_EMPTY_REF not in d for d in (wit["rp"], wit["sbl"], web, webf))))
    A.append(("per-chapter counts: RP = WEB = verse_inventory.json; SBLGNT less 14:24-26; equal "
              "web_greek_verse_check.json; chapter 14 the only divergent chapter",
              pc["rp"] == pc["web"] == {str(c): n for c, n in vinv["chapters"].items()}
              and all(vchk["per_chapter"][c] == {"web": n, "rp": n, "sbl": pc["sbl"][c]} for c, n in pc["rp"].items())
              and [c for c in pc["rp"] if pc["rp"][c] != pc["sbl"][c]] == ["14"] and vchk["divergent_chapters"] == [14]
              and vinv["total_verses"] == 433))
    zk = lambda z: vk(z["ref"])
    abs_zone = sorted(zk(z) for z in omap["zones"] if z["kind"] == "absent_in_sbl")
    emp_zone = sorted(zk(z) for z in omap["zones"] if z["kind"] == "web_empty_marker")
    A.append(("numbering is offset zero, not identity: identity_throughout false, ref_offset_zero_throughout true, "
              "4 zones all offset 0 (14:24-26 absent_in_sbl; 16:25 web_empty_marker); verse_inventory numbering_face "
              "WEB; WEB and RP carry the same verse keys; rom_lib agrees (web_to_greek(16, 25) is None; sbl_prints "
              "False only at 14:24-26)",
              omap["identity_throughout"] is False and omap["ref_offset_zero_throughout"] is True
              and len(omap["zones"]) == 4 and all(z["offset"] == 0 for z in omap["zones"])
              and abs_zone == sbl_absent and emp_zone == [WEB_EMPTY_REF]
              and set(abs_zone) == set(G.SBL_ABSENT) and set(emp_zone) == set(G.WEB_EMPTY)
              and vinv["numbering_face"] == "WEB" and set(wit["rp"]) == set(web) == set(webf)
              and all(G.web_to_greek(*k) == k for k in web) and G.web_to_greek(*WEB_EMPTY_REF) is None
              and [k for k in web if not G.sbl_prints(*k)] == DOXOLOGY))
    lw = G.load_witnesses()
    A.append(("rom_lib.load_witnesses() equals this builder's own parse of RP and SBLGNT, and its WEB keys",
              lw["rp"] == wit["rp"] and lw["sbl"] == wit["sbl"] and set(lw["web"]) == set(web)))
    order = sorted(wit["rp"])
    diff = sorted((ref(k) for k in order if k in wit["sbl"] and G.skeleton(wit["rp"][k]) != G.skeleton(wit["sbl"][k])),
                  key=vk)
    A.append(("RP/SBLGNT wording differs (after greek_lib.skeleton) in 166 verses of the 430 both print, equal to "
              "pmarks rp_sbl_differences", len(diff) == 166 and diff == sorted(pm["rp_sbl_differences"], key=vk)))
    sorder = sorted(wit["sbl"])
    sign_verses = sorted((ref(k) for k in sorder if any(c in SIGLA for c in wit["sbl"][k])), key=vk)
    n_signs = sum(1 for k in sorder for c in wit["sbl"][k] if c in SIGLA)
    pm_signs = sum(sum(v.values()) for v in pm["sbl_variant_sites"].values())
    A.append(("SBLGNT carries 282 critical signs over 163 verses, equal to pmarks sbl_variant_sites",
              n_signs == 282 and len(sign_verses) == 163 and pm_signs == 282
              and sign_verses == sorted(pm["sbl_variant_sites"], key=vk)))
    A.append(("RP carries no critical sign, no double bracket and no pilcrow",
              not any(c in NONTEXT or c == "¶" for t in wit["rp"].values() for c in t)))

    dox_refs = {ref(k) for k in DOXOLOGY}
    formulae, runs, prepd = evaluate(wit, set(diff), set(sbl_absent), dox_refs)
    A.append(("skeleton tokenisation equals greek_lib.skeleton(verse).split() in every verse of both witnesses "
              "(so the critical signs cannot break a skeleton match)",
              all([x["sk"] for x in prepd[w][1][k]["ws"]] == G.skeleton(wit[w][k]).split()
                  for w in ("rp", "sbl") for k in wit[w])))
    A.append(("no skeleton of either witness carries a critical sign or a double bracket",
              not any(c in NONTEXT for w in ("rp", "sbl") for k in wit[w] for c in prepd[w][1][k]["sk"])))

    # G3: character census of both Greek witnesses
    PUNCT_OK = set(".,;;··!")
    EDITORIAL = set(BRACKETS) | set("[]{}<>〈〉⟨⟩〈〉*†‡÷※⁂")
    census = {}
    other_editorial = 0
    for w in ("rp", "sbl"):
        cc = {}
        for k in sorted(wit[w]):
            t = wit[w][k]
            for i, c in enumerate(t):
                cat = unicodedata.category(c)
                if cat[0] == "L" or cat == "Mn" or c == " ":
                    continue
                if c in "⸀⸁⸂⸃":
                    cls = "sbl_critical_sign_U+2E00-2E03 (scanned by greek_lib/rom_lib SIGLA)"
                elif c in G.g.ELISION:
                    cls = "elision (deleted by skeleton)"
                elif c in EDITORIAL or ("⸄" <= c <= "⹿"):
                    cls = "OTHER_EDITORIAL_SIGN_OR_BRACKET"
                elif c in PUNCT_OK:
                    cls = "sentence punctuation"
                elif cat[0] in "PSZ":
                    cls = "other punctuation (a separator to skeleton)"
                else:
                    cls = "other (category %s)" % cat
                e = cc.setdefault("U+%04X" % ord(c), {"name": unicodedata.name(c, "?"), "category": cat,
                                                       "class": cls, "count": 0, "verses": []})
                e["count"] += 1
                if ref(k) not in e["verses"]:
                    e["verses"].append(ref(k))
                if cls not in ("sentence punctuation", "elision (deleted by skeleton)") and \
                        not cls.startswith("sbl_critical_sign"):
                    e.setdefault("contexts", {}).setdefault(ref(k), token_context(t, i))
        for e in cc.values():
            e["verse_count"] = len(e["verses"])
            if e["class"] in ("sentence punctuation", "elision (deleted by skeleton)") or \
                    e["class"].startswith("sbl_critical_sign"):
                del e["verses"]
            if e["class"] == "OTHER_EDITORIAL_SIGN_OR_BRACKET":
                other_editorial += e["count"]
        census[w] = dict(sorted(cc.items()))
    ctx_ok = all(G.collate(q, wit[w][vk(r)]) == "byte"
                 for w in census for e in census[w].values() for r, q in e.get("contexts", {}).items())
    A.append(("G3: the census contexts collate at tier byte in their witness", ctx_ok))
    g3 = {"measured": {"other_editorial_sign_or_bracket_count": other_editorial,
                       "double_brackets_U+27E6_U+27E7": sum(e["count"] for w in census for u, e in census[w].items()
                                                            if u in ("U+27E6", "U+27E7")),
                       "census": census},
          "statement": ("greek_lib's sigla scan covers U+2E00-U+2E05. This census lists every character in the text of "
                        "both Greek witnesses that is not a letter, a combining mark or a space, by class. A character "
                        "is OTHER_EDITORIAL_SIGN_OR_BRACKET if it is in U+2E04-U+2E7F, a double bracket U+27E6/7, a "
                        "square, curly or angle bracket, an asterisk, dagger or obelus. Parentheses, dashes and "
                        "hyphens are reported as 'other punctuation' with their verses and contexts; each is a "
                        "separator to greek_lib.skeleton and so cannot break a word-bounded match. Whether any of them "
                        "is editorial in function is not decided here.")}

    # G4: the WEB empty marker
    g4_naive_extra = sorted(naive_web - set(web))
    A.append(("G4: the only key a naive WEB parse would add is 16:25; its line carries no word; this builder and "
              "rom_lib list it nowhere",
              g4_naive_extra == [WEB_EMPTY_REF] and empty_line == ["[v] 25 [fn]"]
              and WEB_EMPTY_REF not in web and WEB_EMPTY_REF not in webf))

    # paragraph marks
    rpp, rpm, wpp, wmid = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"], pm["web_paragraph_starts"], \
        pm["web_paragraph_midverse"]
    G5REF = "Rom.8.37"
    wpp_nom = [r for r in wpp if r != G5REF]
    ov = sorted(set(rpp) & set(wpp), key=vk)
    ov_nom = sorted(set(rpp) & set(wpp_nom), key=vk)
    raw_lines = wtext.split("\n")
    m_idx = [i for i, l in enumerate(raw_lines) if l.strip() == "|m"]
    g5_ctx = [raw_lines[i] for i in range(m_idx[0] - 2, m_idx[0] + 2)] if len(m_idx) == 1 else []
    paragraph_marks = {
        "gloss": ("edition paragraphing from pmarks_Rom.json: RP pilcrows (removed from Rom_rp.txt) and WEB paragraph "
                  "starts. Evidence, never a driver (E-23). Every ref is WEB = RP."),
        "rp_pilcrow": {"count": len(rpp), "verses": rpp},
        "rp_pilcrow_midverse": {"count": len(rpm), "verses": sorted(rpm, key=vk), "char_offsets": rpm},
        "web_paragraph_start": {"count": len(wpp), "verses": wpp, "includes_m_before_8_37": G5REF in wpp},
        "web_paragraph_start_without_m_8_37": {"count": len(wpp_nom), "verses": wpp_nom},
        "web_paragraph_midverse": {"count": len(set(wmid)), "entries": len(wmid), "verses": sorted(set(wmid), key=vk)},
        "overlap": {"count": len(ov), "verses": ov},
        "overlap_without_m_8_37": {"count": len(ov_nom), "verses": ov_nom},
        "rp_only": {"count": len(set(rpp) - set(wpp)), "verses": sorted(set(rpp) - set(wpp), key=vk)},
        "web_only": {"count": len(set(wpp) - set(rpp)), "verses": sorted(set(wpp) - set(rpp), key=vk)},
        "rp_midverse_on_web_midverse": sorted(r for r in rpm if r in wmid),
        "g5": ("pmarks counts the WEB `\\m` with no text before 8:37 as a paragraph start (see gaps.G5); the "
               "*_without_m_8_37 counts drop it. Neither is ruled on here."),
    }
    A.append(("RP pilcrows 34 at verse start + 1 mid-verse (16:20); WEB paragraph starts 97 (8:37 among them) + 1 "
              "mid-verse (16:20); overlap 31",
              (len(rpp), len(rpm), len(wpp), len(wmid), len(set(wmid)), len(ov)) == (34, 1, 97, 1, 1, 31)
              and list(rpm) == ["Rom.16.20"] and wmid == ["Rom.16.20"] and G5REF in wpp
              and pm["tally"]["rp_paragraph_starts"] == 34))
    for e in formulae.values():
        e["paragraph_overlay"] = {
            "rp_hits_on_rp_pilcrow": sum(1 for r in e["verses_rp"] if r in set(rpp)),
            "rp_hits_on_rp_midverse_pilcrow_verse": sum(1 for r in e["verses_rp"] if r in rpm),
            "rp_hits_on_web_paragraph_start": sum(1 for r in e["verses_rp"] if r in set(wpp)),
            "rp_hits_on_web_paragraph_start_without_m_8_37": sum(1 for r in e["verses_rp"] if r in set(wpp_nom))}

    # constants
    csc = {"face": "WEB",
           "face_equals_rp": True,
           "face_equals_sbl": "every verse except 14:24-26, which SBLGNT does not print",
           "face_basis": ("John's citation_sweep.py reads every *_PAIRS key from the inventory at run time (lines "
                          "86-106) and, in the onset arm, converts a row's opening ref with web_to_greek before the "
                          "membership test (lines 155-157); its docstring states one set serves web:, rp: and sbl: "
                          "because the offset is zero (lines 83-85). So the DEVICE arm compares on the Greek face "
                          "reached from the WEB face. In Romans rom_lib.web_to_greek is offset zero on all 433 verses "
                          "and None at 16:25, so these pairs are on the WEB face and equal the RP face verse for verse; "
                          "the SBLGNT face lacks 14:24-26 (rom_lib.sbl_prints). A consumer still converts through the "
                          "range-guarded function and asks sbl_prints before reading an sbl: pair at 14:24-26."),
           "pairs_taken_from": "the RP (primary) verse lists; any SBLGNT-only hit is listed separately",
           "family_membership_notes": {
               "TRAVEL": "travel_eleusomai is measured but not a member: its RP hits include 9:9, inside a quotation, "
                         "not a travel notice (formulae.travel_eleusomai)",
               "DISCLOSURE": "disclosure_ou_thelo_agnoein is the umbrella: the gapped form alone misses 11:25, where "
                             "γάρ stands between οὐ and θέλω; its second alternative covers it"},
           "family_members": {f: m for f, _, m in CONST_FAMILIES},
           "family_role": {f: r for f, r, _ in CONST_FAMILIES},
           "family_role_statement": ("onset_candidate / closing_candidate / evidence is this lane's label for the "
                                     "writer's hypotheses (a refrain CLOSES a unit), not a ruling; John's "
                                     "DEVICE_FAMILIES rule (citation_sweep lines 95-96) makes every *_PAIRS key that "
                                     "is not an _SBL_ONLY_PAIRS or _PA_PAIRS companion a family")}
    dox_hits = {}
    for fam, _, members in CONST_FAMILIES:
        a = sorted({r for m in members for r in formulae[m]["verses_rp"]}, key=vk)
        b = sorted({r for m in members for r in formulae[m]["verses_sbl"]} - set(a), key=vk)
        csc[fam + "_PAIRS"] = [list(vk(r)) for r in a]
        csc[fam + "_SBL_ONLY_PAIRS"] = [list(vk(r)) for r in b]
        dox_hits[fam] = [list(vk(r)) for r in a if r in dox_refs]
    csc["doxology_hits"] = dox_hits
    csc["doxology_hits_statement"] = ("each family's RP pairs that fall in 14:24-26 (the doxology as RP and WEB print "
                                      "it; SBLGNT prints none of those verses). Not a *_PAIRS key, so no inherited "
                                      "suffix filter reads it as a family.")
    csc["DEVICE_NO_ONSET"] = []
    csc["DEVICE_NO_ONSET_statement"] = (
        "empty: no Romans ruling restricts onsets at any device. John's and 1 Corinthians' DEVICE_NO_ONSET were also "
        "empty and Ezekiel's came from that book's own ruling; none carries over. These constants record facts only "
        "(which verses carry which form), never an onset rule.")
    cae = {}
    for fam, _, members in CONST_FAMILIES:
        rp_set = {tuple(p) for p in csc[fam + "_PAIRS"]}
        trig = WEB_TRIGGERS.get(fam, [])
        wv = sorted({k for k, t in webf.items() for kw in trig if kw in t})
        cae[fam] = {"rp_pairs": len(rp_set), "sbl_only_pairs": len(csc[fam + "_SBL_ONLY_PAIRS"]),
                    "rp_sbl_disagreements": sorted({d["verse"] for m in members
                                                    for d in formulae[m]["witness_disagreements"]}, key=vk),
                    "sbl_absent_pairs": sorted({r for m in members for r in formulae[m]["sbl_absent_hits"]}, key=vk),
                    "web_triggers": trig, "web_trigger_verses": len(wv),
                    "web_trigger_verses_not_in_pairs": [ref(k) for k in wv if k not in rp_set],
                    "pairs_without_web_trigger": [ref(k) for k in sorted(rp_set) if trig and k not in set(wv)]}
        cae[fam]["closed_formula_clean"] = (not cae[fam]["rp_sbl_disagreements"] and not cae[fam]["sbl_only_pairs"]
                                            and not cae[fam]["sbl_absent_pairs"] and bool(rp_set)
                                            and bool(trig) and not cae[fam]["web_trigger_verses_not_in_pairs"]
                                            and not cae[fam]["pairs_without_web_trigger"])
    csc["claim_arm_evidence"] = cae
    clean = [f for f, v in cae.items() if v["closed_formula_clean"]]
    csc["claim_arm_candidates_measured_clean"] = clean
    csc["claim_arm_statement"] = (
        "John's DOUBLE_AMEN claim arm (citation_sweep lines 107-119) was kept because its trigger is a closed Greek "
        "formula, its verses in RP and SBLGNT equal its pairs, RP and SBLGNT do not disagree, and its WEB trigger "
        "verses all lie in its pairs. closed_formula_clean applies exactly those tests here, per family (no RP/SBLGNT "
        "disagreement, no SBLGNT-only pair, no pair in 14:24-26, WEB trigger verses equal to the pairs). The families "
        "that pass are listed in claim_arm_candidates_measured_clean. The port lane decides; this lane measures.")
    csc["consumer_keys_absent_in_rom"] = {
        "DOUBLE_AMEN_PAIRS": ("absent: ἀμὴν ἀμήν measures %d RP / %d SBLGNT in Romans. John's citation_sweep hard-codes "
                              "DEVICE_CLAIM_FAMILIES = ('DOUBLE_AMEN',) (line 119); a port that keeps it unchanged "
                              "arms a family that does not exist" % (formulae["jn_amen_amen"]["count_rp"],
                                                                     formulae["jn_amen_amen"]["count_sbl"])),
        "<FAMILY>_PA_PAIRS": "absent: Romans has no PA; John's reader tolerates the absence (line 105)",
        "TOPIC_MARKER_PAIRS": "absent: περὶ δέ at a sentence start measures %d RP / %d SBLGNT in Romans" % (
            formulae["cor_peri_de_sentence_start"]["count_rp"], formulae["cor_peri_de_sentence_start"]["count_sbl"]),
        "note": ("John's citation_sweep ZONE_PAIRS (line 127) is SBL_ABSENT | PA_ALTERNATE; rom_lib defines SBL_ABSENT "
                 "and WEB_EMPTY and no PA_ALTERNATE, so a port re-points the zone set to the 4 Romans zones. John's "
                 "test section 7 asserts every _SBL_ONLY_PAIRS set empty; in Romans some are not (see "
                 "claim_arm_evidence.sbl_only_pairs), so that assertion must be re-decided, not copied.")}
    A.append(("citation_sweep constants equal the union of their families' RP verse lists; SBL-only lists are "
              "disjoint from them and hold only verses SBLGNT prints; DEVICE_NO_ONSET is empty",
              all(csc[f + "_PAIRS"] == [list(vk(r)) for r in sorted({r for m in ms for r in formulae[m]["verses_rp"]},
                                                                     key=vk)]
                  and not ({tuple(p) for p in csc[f + "_PAIRS"]} & {tuple(p) for p in csc[f + "_SBL_ONLY_PAIRS"]})
                  and all(tuple(p) in wit["sbl"] for p in csc[f + "_SBL_ONLY_PAIRS"])
                  for f, _, ms in CONST_FAMILIES) and csc["DEVICE_NO_ONSET"] == []))

    # reading candidates
    web_quotes = []
    cands = []
    for fam, label, vs, members, kws in CANDIDATES:
        listed = ["Rom." + v for v in vs]
        hit_union = sorted({r for m in members for w in ("rp", "sbl") for r in formulae[m]["verses_" + w]}, key=vk)
        for r, off in [(x, False) for x in listed] + [(x, True) for x in hit_union if x not in listed]:
            hr = [m for m in members if r in formulae[m]["verses_rp"]]
            hs = [m for m in members if r in formulae[m]["verses_sbl"]]
            cls = ("present_both_witnesses" if hr and hs else
                   "present_rp_only_sbl_absent" if hr and vk(r) in sbl_absent else
                   "present_rp_only" if hr else "present_sbl_only" if hs else
                   "absent_rp_sbl_absent" if vk(r) in sbl_absent else "absent_both_witnesses")
            sl, kw = web_slice(web[vk(r)], kws)
            web_quotes.append(sl)
            cands.append({"family": fam, "candidate": label, "verse": r, "on_orchestrator_list": not off,
                          "class": cls, "formulae_hit_rp": hr, "formulae_hit_sbl": hs,
                          "positions_rp": {m: formulae[m]["positions_rp"][r] for m in hr},
                          "quote_rp": formulae[hr[0]]["quotes_rp"][r] if hr else None,
                          "quote_sbl": formulae[hs[0]]["quotes_sbl"][r] if hs else None,
                          "in_doxology": r in dox_refs,
                          "rp_pilcrow": r in rpp, "web_paragraph_start": r in wpp,
                          "rp_sbl_wording_differs": r in set(diff),
                          "web_evidence": sl, "web_keyword": kw})
    A.append(("every listed reading candidate is classified, and every off-list family hit is classified",
              all(any(c["verse"] == "Rom." + v and c["family"] == f for c in cands)
                  for f, _, vs, _, _ in CANDIDATES for v in vs)))

    # formula-level checks
    bound_ok, quote_ok, dis_ok, sign_ok, dox_ok, exist_ok, count_ok = True, True, True, True, True, True, True
    for n, e in formulae.items():
        for w in ("rp", "sbl"):
            count_ok &= e["count_" + w] == len(e["verses_" + w])
            for r in e["verses_" + w]:
                k = vk(r)
                exist_ok &= k in wit[w]
                bound_ok &= all(bounded_in_alt(a, prepd[w][1][k]["sk"]) for a in runs[n][w]["matched"][r])
                quote_ok &= G.collate(e["quotes_" + w][r], wit[w][k]) == "byte"
            dox_ok &= e["in_doxology"][w] == [r for r in e["verses_" + w] if vk(r) in DOXOLOGY]
        dox_ok &= e["in_doxology"]["sbl"] == []
        dis_ok &= [d["verse"] for d in e["witness_disagreements"]] == sorted(
            (set(e["verses_rp"]) ^ set(e["verses_sbl"])) - {ref(k) for k in sbl_absent}, key=vk)
        for s in e.get("sbl_hits_with_a_critical_sign_inside", []):
            sign_ok &= s["verse"] in e["verses_sbl"] and any(c in SIGLA for c in s["quote"])
    for c in cands:
        for w in ("rp", "sbl"):
            q = c["quote_" + w]
            if q is not None:
                quote_ok &= G.collate(q, wit[w][vk(c["verse"])]) == "byte"
    for f, _, _ in CONST_FAMILIES:
        exist_ok &= all(tuple(p) in wit["rp"] for p in csc[f + "_PAIRS"])
    for key in ("rp_pilcrow", "overlap", "overlap_without_m_8_37", "rp_only"):
        exist_ok &= all(vk(r) in wit["rp"] for r in paragraph_marks[key]["verses"])
    for key in ("web_paragraph_start", "web_paragraph_start_without_m_8_37", "web_only", "web_paragraph_midverse"):
        exist_ok &= all(vk(r) in web for r in paragraph_marks[key]["verses"])
    for key, v in paragraph_marks.items():
        if isinstance(v, dict) and "count" in v and "verses" in v and key != "web_paragraph_midverse":
            count_ok &= v["count"] == len(v["verses"])
    exist_ok &= all(vk(c["verse"]) in web for c in cands)
    web_ok = all(q and q in wtext for q in web_quotes)
    A.append(("every verse listed exists in the witness it is listed for (no SBLGNT list holds 14:24-26)", exist_ok))
    A.append(("every count equals the length of its verse list", count_ok))
    A.append(("every hit of every pattern is found word-bounded (greek_lib.bounded_find) in its witness's skeleton",
              bound_ok))
    A.append(("every Greek quotation is found by rom_lib.collate at tier byte in its witness", quote_ok))
    A.append(("every WEB quotation is found byte-exact in Rom_web_clean.txt", web_ok))
    A.append(("every formula's witness_disagreements equal the symmetric difference of its RP and SBLGNT lists, less "
              "the sbl_absent verses", dis_ok))
    A.append(("every SBLGNT hit whose span carries a critical sign is still found by the skeleton match", sign_ok))
    A.append(("every in_doxology list is the formula's hits inside 14:24-26; every SBLGNT doxology list is empty",
              dox_ok))
    all_refs = set()
    for e in formulae.values():
        all_refs |= {vk(r) for w in ("rp", "sbl") for r in e["verses_" + w]}
    for f, _, _ in CONST_FAMILIES:
        all_refs |= {tuple(p) for p in csc[f + "_PAIRS"] + csc[f + "_SBL_ONLY_PAIRS"]}
    for v in paragraph_marks.values():
        if isinstance(v, dict) and "verses" in v:
            all_refs |= {vk(r) for r in v["verses"]}
    all_refs |= {vk(c["verse"]) for c in cands}
    A.append(("G4: 16:25 appears in no verse list of this inventory (formulae, constants, paragraph marks, "
              "candidates)", WEB_EMPTY_REF not in all_refs))

    # G5 and G6
    g5 = {"measured": {"web_clean_lines_around_the_marker": g5_ctx,
                       "the_marker_line": raw_lines[m_idx[0]] if len(m_idx) == 1 else None,
                       "marker_lines_in_file": len(m_idx),
                       "counted_as_start_by_pmarks": G5REF in wpp,
                       "rp_pilcrow_at_8_37": G5REF in rpp,
                       "web_paragraph_starts": {"with": len(wpp), "without": len(wpp_nom)},
                       "rp_web_overlap": {"with": len(ov), "without": len(ov_nom)},
                       "web_only": {"with": len(set(wpp) - set(rpp)), "without": len(set(wpp_nom) - set(rpp))},
                       "formula_rp_hits_at_8_37": sorted(n for n, e in formulae.items() if G5REF in e["verses_rp"]),
                       "formulae_whose_web_start_overlay_changes": sorted(
                           n for n, e in formulae.items()
                           if e["paragraph_overlay"]["rp_hits_on_web_paragraph_start"]
                           != e["paragraph_overlay"]["rp_hits_on_web_paragraph_start_without_m_8_37"])},
          "statement": ("Rom_web_clean.txt carries a line `|m` with no text after the two poetry lines of the 8:36 "
                        "quotation and before `[v] 37`; pmarks_Rom.json counts it as a WEB paragraph start at 8:37. "
                        "The counts with and without it are above. The raw USFM is not a pinned input of this lane and "
                        "was not read. Not ruled on.")}
    g6 = {"measured": {n: e["in_doxology"]["rp"] for n, e in formulae.items() if e["in_doxology"]["rp"]},
          "sbl": "SBLGNT prints none of 14:24-26 (and no 16:25-27): every SBLGNT doxology list is empty by absence",
          "rp_doxology_text_sha256": hashlib.sha256(
              "\n".join(wit["rp"][k] for k in DOXOLOGY).encode("utf-8")).hexdigest(),
          "statement": ("the formula hits inside 14:24-26, RP (the text counted: Rom_rp.txt at 14:24-26, which WEB "
                        "also prints there). An SBLGNT zero there is absence, never disagreement; no hit there is a "
                        "witness_disagreement (asserted). The doxology's position is contested and is not decided "
                        "here.")}

    sel = selftest()
    A.append(("selftest: %d of %d synthetic checks pass" % (sum(1 for _, ok in sel if ok), len(sel)),
              all(ok for _, ok in sel)))

    sign_hits = sorted({(s["verse"], n, s["found_if_signs_were_not_separators"]) for n, e in formulae.items()
                        for s in e.get("sbl_hits_with_a_critical_sign_inside", [])})
    totals = {"verses": {"rp": len(wit["rp"]), "sbl": len(wit["sbl"]), "web": len(web)}, "chapters": len(pc["rp"]),
              "verses_per_chapter": pc,
              "rp_sbl_differing_verses": len(diff),
              "sbl_absent": {"count": len(sbl_absent), "verses": [ref(k) for k in sbl_absent]},
              "web_empty_marker": {"ref": ref(WEB_EMPTY_REF), "listed_as_a_verse": False,
                                   "line": empty_line[0] if empty_line else None},
              "sbl_critical_signs": {"signs": n_signs, "verses": len(sign_verses)},
              "sbl_hits_with_a_sign_inside_the_span": {
                  "count": len(sign_hits),
                  "would_be_missed_if_signs_were_not_separators": sum(1 for x in sign_hits if not x[2])}}
    position_census = {}
    for w in ("rp", "sbl"):
        cc = {}
        for k in sorted(wit[w]):
            for p in prepd[w][1][k]["pos"]:
                cc[p] = cc.get(p, 0) + 1
        position_census[w] = dict(sorted(cc.items()))

    gaps = {"G3": g3,
            "G4": {"measured": {"naive_parse_extra_keys": [ref(k) for k in g4_naive_extra],
                                "marker_line": empty_line, "in_builder_web": WEB_EMPTY_REF in web,
                                "in_rom_lib_load_web_clean": WEB_EMPTY_REF in webf,
                                "in_rp": WEB_EMPTY_REF in wit["rp"], "in_sbl": WEB_EMPTY_REF in wit["sbl"],
                                "rom_lib_web_to_greek": G.web_to_greek(*WEB_EMPTY_REF),
                                "in_any_output_verse_list": WEB_EMPTY_REF in all_refs},
                   "statement": ("WEB's 16:25 is a marker line carrying only `[fn]`. A naive parse would open a verse "
                                 "there; this builder skips it, as rom_lib.load_web_clean does, so it is a verse of no "
                                 "witness. No Greek witness has a 16:25 line, so no pattern can hit it, and the "
                                 "assertion that it appears in no output verse list holds.")},
            "G5": g5, "G6": g6}

    xw = crosswalk(formulae)
    fable = fable_items(formulae, cands, csc, gaps)
    out = {
        "book": BOOK,
        "produced_by": PRODUCED_BY,
        "witness": {"primary": "rp (Robinson-Pierpont Byzantine Textform, Rom_rp.txt)",
                    "secondary": "sbl (SBLGNT, Rom_sbl.txt, critical signs kept inline)",
                    "english_face": "web (World English Bible, Rom_web_clean.txt)", "ruling": "OW-31"},
        "numbering": {"statement": ("offset zero, NOT identity (web_greek_offset_map.json: identity_throughout false, "
                                    "ref_offset_zero_throughout true). A WEB ref is the RP ref in all 433 verses, and "
                                    "the SBLGNT ref wherever SBLGNT prints the verse (430). No dual is written."),
                      "zones": [{"ref": z["ref"], "kind": z["kind"], "offset": z["offset"],
                                 "name": ("doxology verse absent in SBLGNT" if z["kind"] == "absent_in_sbl" else
                                          "WEB empty verse marker (footnote only; not a verse)")}
                                for z in omap["zones"]]},
        "numbering_face": "WEB",
        "numbering_face_obligation_on_consumers": (
            "every ref here is on the WEB face. The WEB face equals the RP face in every verse (433). The SBLGNT face "
            "parts from it at 14:24, 14:25 and 14:26, which SBLGNT does not print: ask rom_lib.sbl_prints before "
            "reading an sbl: pair there. The WEB face's 16:25 is a marker, not a verse: rom_lib.web_to_greek(16, 25) is "
            "None and no list here holds it. Convert through the range-guarded rom_lib functions; never by arithmetic."),
        "method": ("skeleton match (greek_lib.skeleton through rom_lib) of skeleton-Greek word sequences on word "
                   "boundaries, re-checked with greek_lib.bounded_find; counts are of verses containing a form, per "
                   "witness; RP and SBLGNT measured separately and every disagreement reported; substring counts "
                   "reported beside the word-bounded counts"),
        "inputs": inputs,
        "web_format": {"verse_lines": len(naive_web), "verses": len(web), "continuation_lines": cont_lines,
                       "empty_marker_line": empty_line,
                       "note": "the empty 16:25 marker is a `[v]` line but opens no verse (G4)"},
        "totals": totals,
        "position_census": position_census,
        "formulae": formulae,
        "paragraph_marks": paragraph_marks,
        "citation_sweep_constants": csc,
        "reading_candidates": cands,
        "how_these_are_used": HOW,
        "john_key_crosswalk": xw,
        "for_fable_end_review": fable,
        "gaps": gaps,
        "logic_changes": LOGIC_CHANGES,
        "attribution": {
            "greek": ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), "
                      "secondary; their attribution terms travel with any quotation"),
            "english": "World English Bible (WEB); its attribution terms travel with any quotation"},
        "self_assertions": [{"assertion": a, "result": bool(ok)} for a, ok in A],
    }
    return out, A, sel


HOW = [
    "Every list is a fact (which verses carry which form, per witness). None is a boundary, and none is a ruling.",
    "A refrain CLOSES a unit, and a seam is assessed from BOTH sides: a closing_candidate family (benedictions, "
    "doxologies, amen) is tested as the last verse of a unit, never as an opening.",
    "Hypothesis to test, not a finding: a diatribe question (τί οὖν ἐροῦμεν, τί οὖν) followed by μὴ γένοιτο may open "
    "a sub-unit that answers an objection; check whether the question verse also continues the previous argument.",
    "Hypothesis to test: the appeal formula (παρακαλῶ οὖν/δὲ ὑμᾶς) and the disclosure formula (οὐ θέλω ὑμᾶς "
    "ἀγνοεῖν), usually with ἀδελφοί, may open a section; the vocative alone is weaker evidence than with a formula.",
    "A citation formula introduces a quotation inside an argument; its verse is evidence for where a quotation "
    "begins, and only rarely for where a unit begins. The quotation's end matters as much as its start.",
    "ἄρα οὖν, διὰ τοῦτο and νυνὶ δέ mark an inference or a turn; whether the turn is a unit seam or an internal step is "
    "for the writer to test from both sides.",
    "Edition paragraphing (RP pilcrows, WEB starts) is evidence, never a driver; paragraph_overlay shows how each "
    "formula's RP hits fall against both, with and without the WEB `\\m` at 8:37 (G5).",
    "Where RP and SBLGNT disagree on a hit, quote RP (primary) and disclose the SBLGNT reading; never prefer one.",
    "14:24-26 is the doxology as RP and WEB print it; SBLGNT prints it nowhere. A row there quotes RP and discloses "
    "the absence and the other placement; this inventory does not place it.",
    "16:25 is not a verse of any witness; no row cites it as text.",
    "Families tried with a count of 0 stay listed so that a later sweep does not try them again.",
    "A consumer reads citation_sweep_constants on the WEB face through rom_lib's range-guarded functions.",
]


def crosswalk(f):
    c = lambda n: "%d RP / %d SBLGNT" % (f[n]["count_rp"], f[n]["count_sbl"])
    top = {
        "book": ["book", "same"], "produced_by": ["produced_by", "same shape; Romans lane identity"],
        "witness": ["witness", "same witnesses (OW-31)"],
        "numbering": ["numbering", "4 Romans zones (14:24-26 absent_in_sbl, 16:25 web_empty_marker) replace John's 12; "
                                   "pa_note dropped (no PA)"],
        "numbering_face": ["numbering_face", "WEB, as in John"],
        "numbering_face_obligation_on_consumers": ["numbering_face_obligation_on_consumers", "Romans faces"],
        "method": ["method", "same method"], "inputs": ["inputs", "Romans inputs and digests"],
        "web_format": ["web_format", "adds the empty 16:25 marker line"],
        "totals": ["totals", "pa and sbl_double_brackets dropped (no PA; double brackets measured 0 in G3); "
                             "web_empty_marker added; hebrew-block count dropped (G3's census covers every non-Greek "
                             "character)"],
        "position_census": ["position_census", "same"],
        "formulae": ["formulae", "Romans formula set; in_pa replaced by in_doxology"],
        "paragraph_marks": ["paragraph_marks", "without_nb (8:1) replaced by without_m_8_37 (G5)"],
        "citation_sweep_constants": ["citation_sweep_constants", "Romans families; no *_PA_PAIRS; doxology_hits; "
                                                                 "consumer_keys_absent_in_rom"],
        "reading_candidates": ["reading_candidates", "Romans candidates"],
        "how_these_are_used": ["how_these_are_used", "Romans rules and hypotheses"],
        "cor_key_crosswalk": ["john_key_crosswalk", "the predecessor crosswalk, one book on"],
        "for_fable_end_review": ["for_fable_end_review", "Romans items"],
        "gaps": ["gaps", "John G1 (PA double brackets) -> Romans G3 census (U+27E6/7 measured); John G2 (repeated WEB "
                         "mid-verse refs) -> null: one entry over one verse in Romans; John G3 (5:4 absent) -> "
                         "numbering and totals.sbl_absent; John G5 (\\nb at 8:1) -> Romans G5 (\\m at 8:37); Romans "
                         "adds G4 (16:25 marker) and G6 (doxology hits)"],
        "logic_changes": ["logic_changes", "Romans changes from John"],
        "attribution": ["attribution", "same"], "self_assertions": ["self_assertions", "Romans assertions"],
    }
    fam = {
        "double_amen": [None, "ἀμὴν ἀμήν %s" % c("jn_amen_amen")],
        "double_amen_control": ["doxology_amen", "single ἀμήν %s: an epistolary amen, not a speech formula" % c("amen")],
        "ego_eimi": [None, "ἐγώ εἰμι %s" % c("jn_ego_eimi")], "ego_eimi_control": [None, "as ego_eimi"],
        "transition": [None, "μετὰ ταῦτα / μετὰ τοῦτο %s; Romans' turns are argumentative (inferential, transition "
                             "families), not narrative sequence" % c("jn_meta_tauta")],
        "festival": [None, "ἑορτή / πάσχα %s" % c("jn_heorte")], "festival_control": [None, "as festival"],
        "sign_count": [None, "σημεῖον / σημεῖα %s (Romans uses σημείων of apostolic signs, not a count)"
                             % c("jn_semeion")],
        "sign_count_control": [None, "as sign_count"],
        "day_sequence": [None, "τῇ ἐπαύριον / τῇ ἡμέρᾳ τῇ τρίτῃ %s" % c("jn_te_epaurion")],
        "fulfilment": [None, "ἵνα πληρωθῇ / τελειωθῇ %s" % c("jn_hina_plerothe")],
        "fulfilment_control": [None, "as fulfilment"],
        "citation": ["citation", "Romans citation formulae (γέγραπται with καθὼς / καθάπερ / γάρ, λέγει ἡ γραφή, named "
                                 "speakers); John's family had γεγραμμένον ἐστίν"],
        "place_closing": [None, "ταῦτα ... ἐγένετο / ταῦτα εἶπεν ἐν %s" % c("jn_place_closing")],
        "speech_closing": [None, "ταῦτα εἰπών / λελάληκα / ἐλάλησεν %s" % c("jn_tauta_eipon")],
        "hour": [None, "ἡ ὥρα / ἔρχεται ὥρα %s" % c("jn_he_hora")], "hour_control": [None, "as hour"],
        "narrator_aside": [None, "τοῦτο δὲ εἶπεν / ἔλεγεν %s" % c("jn_touto_de_eipen")],
        "beloved_disciple": [None, "ὃν ἠγάπα / ἐφίλει %s" % c("jn_hon_egapa")],
        "closing_statement": [None, "πολλὰ μὲν οὖν / ταῦτα δὲ γέγραπται %s; Romans' closings are epistolary "
                                    "(benediction, doxology families)" % c("jn_polla_men_oun")],
        "cor_control": ["cor_control", "περὶ δέ %s; the other 1Cor families (ἀδελφοί, παρακαλῶ, disclosure, greetings, "
                                       "εὐχαριστῶ, τί οὖν, μὴ γένοιτο) are first-class Romans families here"
                        % c("cor_peri_de")],
    }
    jfams = ["TRANSITION", "FESTIVAL", "DAY_SEQUENCE", "DOUBLE_AMEN", "SIGN_COUNT", "EGO_EIMI_PREDICATE",
             "EGO_EIMI_ABSOLUTE", "FULFILMENT", "BELOVED_DISCIPLE", "PLACE_CLOSING", "SPEECH_CLOSING",
             "CLOSING_STATEMENT"]
    csc = {k: [k, "same role"] for k in ("face", "face_equals_rp", "face_equals_sbl", "face_basis", "pairs_taken_from",
                                         "family_members", "family_role", "family_role_statement", "DEVICE_NO_ONSET",
                                         "DEVICE_NO_ONSET_statement", "claim_arm_evidence", "claim_arm_statement")}
    csc["consumer_keys_absent_in_john"] = ["consumer_keys_absent_in_rom", "Romans absences"]
    for jf in jfams:
        rk = "CITATION" if jf == "FULFILMENT" else None
        why = ("John's fulfilment formula is its scripture-citation device; Romans' citation formulae take its place "
               "(the Romans fulfilment form measures %s)" % c("jn_hina_plerothe")) if rk else \
            "no Romans counterpart (see formula_families)"
        for suf in ("_PAIRS", "_SBL_ONLY_PAIRS"):
            csc[jf + suf] = [rk + suf if rk else None, why]
        csc[jf + "_PA_PAIRS"] = [None, "Romans has no PA"]
    return {"source": "John/john_device_inventory.json sha256 %s (keys read by this lane's script)" % JOHN_INVENTORY_SHA,
            "top_level": top, "formula_families": fam, "citation_sweep_constants": csc,
            "formula_entry_fields": {"in_pa": ["in_doxology", "the contested passage of Romans is the doxology"],
                                     "sbl_hits_with_a_double_bracket_inside": [None, "no double bracket in Romans "
                                                                                     "(G3)"]}}


def fable_items(f, cands, csc, gaps):
    items = [
        {"item": "G5: is the WEB `\\m` with no text before 8:37 a paragraph start?",
         "measurement": gaps["G5"]["measured"]["web_paragraph_starts"]},
        {"item": "the doxology (14:24-26): the inventory counts RP's placement after 14:23 (WEB agrees); SBLGNT prints "
                 "it nowhere and WEB's 16:25 footnote names the TR's end-of-letter placement. Grade of the disclosure "
                 "owed by a row there", "measurement": gaps["G6"]["measured"]},
        {"item": "claim arm: which family, if any, may carry a claim arm (closed_formula_clean is this lane's "
                 "mechanical test, not a grade)",
         "measurement": csc["claim_arm_candidates_measured_clean"]},
        {"item": "ti_oun_bare depends on edition punctuation (followed_by_punct); RP and SBLGNT punctuate differently",
         "measurement": {"rp": f["ti_oun_bare"]["verses_rp"], "sbl": f["ti_oun_bare"]["verses_sbl"]}},
    ]
    sbl_only = {k[:-len("_SBL_ONLY_PAIRS")]: v for k, v in csc.items() if k.endswith("_SBL_ONLY_PAIRS") and v}
    if sbl_only:
        items.append({"item": "families with SBLGNT-only hits (the RP pairs exclude them): whether a sweep should "
                              "accept a claim resting on SBLGNT alone", "measurement": sbl_only})
    g3 = gaps["G3"]["measured"]["other_editorial_sign_or_bracket_count"]
    if g3:
        items.append({"item": "G3: characters classed as editorial signs outside U+2E00-U+2E03", "measurement": g3})
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(HERE))
    ap.add_argument("--out", default=None)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    if a.selftest:
        bind(root)
        res = selftest()
        for name, ok in res:
            print(("PASS " if ok else "FAIL ") + name)
        return 0 if all(ok for _, ok in res) else 1
    out, A, sel = build(root)
    bad = [n for n, ok in A if not ok]
    for n, ok in A:
        print(("PASS " if ok else "FAIL ") + n)
    if bad:
        print("FAILED %d assertion(s); nothing written" % len(bad))
        return 1
    dest = Path(a.out) if a.out else root / "rom_device_inventory.json"
    data = (json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    dest.write_bytes(data)
    print("wrote %s sha256 %s" % (dest, hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
