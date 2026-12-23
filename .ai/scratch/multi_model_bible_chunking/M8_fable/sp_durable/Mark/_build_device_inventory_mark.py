#!/usr/bin/env python3
"""MARK device inventory - the Gospel's own structural signals, counted from Greek witness bytes. Ported in form (not
content) from Romans' _build_device_inventory_rom.py (sha256 d829b6e5...); every difference beyond book tokens is listed
in LOGIC_CHANGES.

Built by lane mark_p0_device_inventory_a1#e1 on claude-opus-5-5 (grader_fallback, OW-25): a recorded downgrade, not an
equivalence.

WHAT THIS IS. It COUNTS recurring forms of Mark (immediacy and sequence connectives, amen sayings, Son of Man and
passion-prediction forms, silence commands, citation formulae, identity confessions and the heavenly voice, teaching
onsets, time and way notices, the hearing refrain) and records where they stand. It decides no boundary and rules on
nothing. The campaign rules stand: a refrain CLOSES a unit, and a seam is assessed from BOTH sides. Intercalation and
the journey section are structure candidates for the strategy lane, not pattern families: they are not counted; only
the families' hits are laid against their conventional ranges.

EVERY COUNT IS A SKELETON MATCH. greek_lib.skeleton (through mark_lib): NFD, combining marks removed, casefold, final
sigma -> σ, elision deleted; punctuation, symbols and the SBLGNT critical signs and double brackets become separators.
A pattern is a list of alternative skeleton word sequences, matched by token equality and re-checked with
greek_lib.bounded_find; an alternative may carry ' ... ', a gap of 0 to GAP words inside the verse. Counts are of
VERSES containing a form, per witness.

TWO WITNESSES, ONE LANGUAGE. Robinson-Pierpont (RP, primary) and SBLGNT (secondary), OW-31. A verse SBLGNT does not
print (7:16, 9:44, 9:46, 11:26, 15:28) is sbl_absent: never a disagreement and never a zero.

REFS. Offset zero, NOT identity: WEB and RP print the same 678 verses; SBLGNT prints 673. 5 zones in
web_greek_offset_map.json, all absent_in_sbl. The ending is a witness matter: all three witnesses number 16:9-20 alike;
SBLGNT double-brackets 16:9-20 and a passage inside its 16:8 (pmarks_Mark.json sbl_double_brackets, code-point offsets
into the SBLGNT verse text; measured and asserted here).

USAGE. Installed at SP/Mark it reads its sibling inputs, imports tools/mark_lib.py beside them (by exact path; sys.path
is never changed), and writes mark_device_inventory.json beside itself.
  --root DIR --out FILE   redirect the inputs (and the mark_lib import) and the output
  --selftest              run the synthetic self-test only (writes nothing)
It exits non-zero, and writes nothing, unless every self-assertion holds.
"""
import argparse
import difflib
import hashlib
import importlib.util
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = "Mark"
INPUTS = ["Mark_rp.txt", "Mark_sbl.txt", "Mark_web_clean.txt", "pmarks_Mark.json", "web_greek_offset_map.json",
          "verse_inventory.json", "web_greek_verse_check.json", "tools/mark_lib.py",
          "../../greek_substrate/tools/greek_lib.py"]
PRODUCED_BY = {"attempt_id": "mark_p0_device_inventory_a1", "execution_id": "mark_p0_device_inventory_a1#e1",
               "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25)",
               "statement": "a recorded downgrade, not an equivalence: this lane ran on claude-opus-5-5 under OW-25"}
STOPS = {".": "full_stop", ";": "question", ";": "question", "·": "ano_teleia", "·": "ano_teleia",
         "!": "exclamation"}
SIGLA = "⸀⸁⸂⸃⸄⸅"
BRACKETS = "⟦⟧"
NONTEXT = SIGLA + BRACKETS
GLUE = ""
GAP = 4
SENT = ["sentence_start"]
SBL_ABSENT_EXPECTED = [(7, 16), (9, 44), (9, 46), (11, 26), (15, 28)]
ENDING = [(16, v) for v in range(9, 21)]
PASSAGE_VERSE = (16, 8)
G = None  # mark_lib, bound by bind()
ROM_INVENTORY_SHA = "ef8e4df71166858fa7c27a32c0f9df62a99557932bc6adeaf6706a9cc5c4efea"

LOGIC_CHANGES = [
    {"change": "mark_lib is bound in place of rom_lib (by exact path, importlib), and greek_lib is checked to be the "
               "one at root/../../greek_substrate/tools",
     "reason": "book library; same no-sys.path rule"},
    {"change": "in_doxology is replaced by in_zones (the hits inside the 5 absent_in_sbl verses, per witness) and "
               "in_ending (the hits inside 16:9-20 per witness, the SBLGNT hits inside the double-bracketed passage of "
               "its 16:8, and whether 16:8's own words carry the form)",
     "reason": "Mark's zones are 5 single absent verses, and its ending is a witness matter the brief asks to "
               "disclose (G4, G5)"},
    {"change": "every hit keeps its character span; an SBLGNT hit at 16:8 is attributed to the bracketed passage when "
               "its span lies wholly between the recorded open and close offsets, to 16:8's own words when it ends "
               "before the open offset, and is reported as crossing otherwise; a disagreement caused only by passage "
               "hits carries its own cause",
     "reason": "G4: keep the passage's hits apart from 16:8's own words, counting each once"},
    {"change": "the WEB parser has no empty-marker branch (Mark has none, asserted) and folds continuation lines with "
               "their markers removed; its fold is asserted equal to mark_lib.load_web_clean()",
     "reason": "Mark's WEB carries 25 mid-verse paragraph continuations and poetry lines, and no empty marker"},
    {"change": "numbering assertions replaced: 5 absent_in_sbl zones, SBLGNT 673 of 678, chapters 7, 9, 11 and 15 "
               "divergent; per face, whether a chapter's verse count equals its last verse number",
     "reason": "Mark's offset map; the brief asks that count and last verse number be measured, not assumed"},
    {"change": "the critical-sign set and the sign-glued reading cover the double brackets U+27E6/7 as well as "
               "U+2E00-U+2E05 (NONTEXT); the glue character is the private-use U+E000",
     "reason": "Mark's SBLGNT carries double brackets inside verses (16:8, 16:9, 16:20); Romans carried none"},
    {"change": "G3 adds, beside Romans' character census, a scan of greek_lib's own source for each sign it names "
               "(literal or \\u escape), so the census can say which signs greek_lib and mark_lib cover",
     "reason": "the brief asks which signs mark_lib's SIGLA and DOUBLE_BRACKETS cover"},
    {"change": "G6 (mid-verse pilcrows) reports every RP hit in 3:19 and 6:6 with its character offset and whether it "
               "falls after the pilcrow; the offset unit is measured (code points versus UTF-8 bytes)",
     "reason": "Mark has two mid-verse RP pilcrows; Romans had one and did not split its hits"},
    {"change": "G7 (witness-difference families) aligns the RP and SBLGNT skeleton token lists of each verse with "
               "difflib.SequenceMatcher (autojunk off) and classifies every hit occurrence of a class as same form, "
               "lexical alternation at the same slot, or a hit with no counterpart",
     "reason": "the brief asks how much of each RP/SBLGNT count difference is alternation and how much is one-sided"},
    {"change": "the Romans formula set is not run; a rom_control set measures Romans' families on Mark for "
               "romans_key_crosswalk (the John controls of Romans are dropped, except the double amen)",
     "reason": "the brief asks for the measurement that shows a Romans family has no Mark counterpart"},
    {"change": "the Romans G4/G5/G6 (16:25 marker, WEB \\m at 8:37, doxology) are Romans file facts; they are not "
               "ported, and the paragraph overlay carries no without_m_8_37 counts",
     "reason": "Mark has no empty marker, no such \\m line in the brief's scope, and no doxology zone"},
    {"change": "citation_sweep_constants replace doxology_hits with sbl_absent_hits and ending_hits (no _PAIRS "
               "suffix, so the inherited DEVICE_FAMILIES filter does not read them as families) and add "
               "consumer_keys_absent_in_mark",
     "reason": "Mark's zones and ending; Romans' armed families have no Mark counterpart"},
    {"change": "structure_candidates_overlay: each family's RP pairs laid against the journey section and the six "
               "conventional intercalation ranges named in the brief; nothing is counted as a structure",
     "reason": "the brief asks where the families' hits fall against those ranges, and forbids counting them"},
    {"change": "each formula also records occurrences (hit count, not verse count) per witness",
     "reason": "G4, G6 and G7 work at occurrence level; counts remain verse counts"},
]


def bind(root):
    global G
    path = (root / "tools" / "mark_lib.py").resolve()
    have = sys.modules.get("mark_lib")
    if have is not None and Path(have.__file__).resolve() != path:
        raise SystemExit("mark_lib already bound to %s, not %s" % (have.__file__, path))
    if have is None:
        spec = importlib.util.spec_from_file_location("mark_lib", path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["mark_lib"] = mod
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
SON_OF_GOD_ALTS = ["υιοσ του θεου", "υιου του θεου", "υιε του θεου", "υιον του θεου",
                   "υιοσ θεου", "υιου θεου", "υιε θεου", "υιον θεου", "υιοσ ην θεου", "θεου υιοσ ην"]
SILENCE_ALTS = ["μηδενι ... ειπησ", "μηδενι ... ειπωσιν", "μηδε ειπησ", "ινα μηδενι", "ινα μηδεισ γνω", "ινα μηδεισ γνοι",
                "επετιμησεν αυτοισ ινα", "επετιμα αυτοισ ινα", "ουκ ηφιεν λαλειν"]
FORMULAE = [
    # immediacy and sequence
    F("kai_euthys", "immediacy", ["και ευθυσ"], "καὶ εὐθύς"),
    F("kai_eutheos", "immediacy", ["και ευθεωσ"], "καὶ εὐθέως"),
    F("kai_immediacy", "immediacy", ["και ευθυσ", "και ευθεωσ"], "καὶ εὐθύς / καὶ εὐθέως (the class)"),
    F("kai_immediacy_sentence_start", "immediacy", ["και ευθυσ", "και ευθεωσ"],
      "καὶ εὐθύς / καὶ εὐθέως at a sentence start", positions=SENT),
    F("euthys_any", "immediacy_control", ["ευθυσ"], "εὐθύς, any position"),
    F("eutheos_any", "immediacy_control", ["ευθεωσ"], "εὐθέως, any position"),
    F("immediacy_any", "immediacy", ["ευθυσ", "ευθεωσ"], "εὐθύς or εὐθέως, any position (the class)"),
    F("kai_palin", "sequence", ["και παλιν"], "καὶ πάλιν"),
    F("palin_any", "sequence_control", ["παλιν"], "πάλιν, any position"),
    F("kai_egeneto", "sequence", ["και εγενετο"], "καὶ ἐγένετο"),
    F("kai_egeneto_en", "sequence", ["και εγενετο εν"], "καὶ ἐγένετο ἐν"),
    F("egeneto_any", "sequence_control", ["εγενετο"], "ἐγένετο, any position"),
    # amen sayings
    F("amen_lego_hymin", "amen_saying", ["αμην λεγω υμιν"], "ἀμὴν λέγω ὑμῖν"),
    F("amen_gar_lego_hymin", "amen_saying", ["αμην γαρ λεγω υμιν"], "ἀμὴν γὰρ λέγω ὑμῖν"),
    F("amen_lego_soi", "amen_saying", ["αμην λεγω σοι"], "ἀμὴν λέγω σοι"),
    F("amen_de_lego_hymin", "amen_saying", ["αμην δε λεγω υμιν"], "ἀμὴν δὲ λέγω ὑμῖν"),
    F("amen_saying_any", "amen_saying", ["αμην λεγω", "αμην γαρ λεγω", "αμην δε λεγω"],
      "ἀμὴν (γὰρ / δὲ) λέγω, any addressee (the class)"),
    F("amen_any", "amen_control", ["αμην"], "ἀμήν, any position"),
    F("amen_amen", "amen_control", ["αμην αμην"], "ἀμὴν ἀμήν (John's double amen; control)"),
    # Son of Man and the passion predictions
    F("ho_huios_tou_anthropou", "son_of_man", ["ο υιοσ του ανθρωπου"], "ὁ υἱὸς τοῦ ἀνθρώπου (nominative, article)"),
    F("son_of_man_any_case", "son_of_man", ["υιοσ του ανθρωπου", "υιον του ανθρωπου", "υιου του ανθρωπου",
                                            "υιω του ανθρωπου"], "υἱ- τοῦ ἀνθρώπου, any case"),
    F("passion_dei_polla_pathein", "passion_prediction", ["δει τον υιον του ανθρωπου πολλα παθειν"],
      "δεῖ τὸν υἱὸν τοῦ ἀνθρώπου πολλὰ παθεῖν"),
    F("polla_pathein", "passion_prediction_control", ["πολλα παθειν", "πολλα παθη"], "πολλὰ παθεῖν / πάθῃ"),
    F("paradidotai_any", "passion_prediction_control", ["παραδιδοται"], "παραδίδοται, any"),
    F("paradothesetai_any", "passion_prediction_control", ["παραδοθησεται"], "παραδοθήσεται, any"),
    F("son_of_man_handed_over", "passion_prediction", ["υιοσ του ανθρωπου παραδιδοται",
                                                       "υιοσ του ανθρωπου παραδοθησεται",
                                                       "παραδιδοται ο υιοσ του ανθρωπου"],
      "ὁ υἱὸς τοῦ ἀνθρώπου παραδίδοται / παραδοθήσεται (either order)"),
    F("meta_treis_hemeras_anastenai", "passion_prediction", ["μετα τρεισ ημερασ αναστηναι"],
      "μετὰ τρεῖς ἡμέρας ἀναστῆναι"),
    F("meta_treis_hemeras_anastesetai", "passion_prediction", ["μετα τρεισ ημερασ αναστησεται"],
      "μετὰ τρεῖς ἡμέρας ἀναστήσεται"),
    F("te_trite_hemera_anastesetai", "passion_prediction", ["τη τριτη ημερα αναστησεται"],
      "τῇ τρίτῃ ἡμέρᾳ ἀναστήσεται"),
    F("resurrection_on_third_day_any", "passion_prediction",
      ["μετα τρεισ ημερασ αναστηναι", "μετα τρεισ ημερασ αναστησεται", "τη τριτη ημερα αναστησεται",
       "τη τριτη ημερα αναστηναι"], "the resurrection notice, either form (the class)"),
    F("meta_treis_hemeras_any", "passion_prediction_control", ["μετα τρεισ ημερασ"], "μετὰ τρεῖς ἡμέρας, any"),
    F("te_trite_hemera_any", "passion_prediction_control", ["τη τριτη ημερα"], "τῇ τρίτῃ ἡμέρᾳ, any"),
    # silence commands
    F("medeni_eipes", "silence_command", ["μηδενι ... ειπησ"], "μηδενὶ (μηδὲν) εἴπῃς (0-4 words between)"),
    F("medeni_eiposin", "silence_command", ["μηδενι ... ειπωσιν"], "μηδενὶ ... εἴπωσιν (0-4 words between)"),
    F("mede_eipes", "silence_command", ["μηδε ειπησ"], "μηδὲ εἴπῃς"),
    F("hina_medeni", "silence_command", ["ινα μηδενι"], "ἵνα μηδενί"),
    F("hina_medeis_gno", "silence_command", ["ινα μηδεισ γνω", "ινα μηδεισ γνοι"], "ἵνα μηδεὶς γνῷ / γνοῖ"),
    F("hina_tis_gno", "silence_command_control", ["ινα τισ γνω"], "ἵνα τις γνῷ (control)"),
    F("epetimesen_autois_hina", "silence_command", ["επετιμησεν αυτοισ ινα"], "ἐπετίμησεν αὐτοῖς ἵνα"),
    F("epetima_autois_hina", "silence_command", ["επετιμα αυτοισ ινα"], "ἐπετίμα αὐτοῖς ἵνα"),
    F("ouk_ephien_lalein", "silence_command", ["ουκ ηφιεν λαλειν"], "οὐκ ἤφιεν λαλεῖν"),
    F("phimotheti", "silence_command_control", ["φιμωθητι"], "φιμώθητι 'be silent' (control; not a family member)"),
    F("diesteilato", "silence_command_control", ["διεστειλατο"], "διεστείλατο 'he charged' (control)"),
    F("silence_any", "silence_command", SILENCE_ALTS, "the silence-command class (umbrella; φιμώθητι excluded)"),
    # citation formulae
    F("kathos_gegraptai", "citation", ["καθωσ γεγραπται"], "καθὼς γέγραπται"),
    F("hos_gegraptai", "citation", ["ωσ γεγραπται"], "ὡς γέγραπται"),
    F("pos_gegraptai", "citation", ["πωσ γεγραπται"], "πῶς γέγραπται"),
    F("hoti_gegraptai", "citation", ["οτι γεγραπται"], "ὅτι γέγραπται"),
    F("ou_gegraptai", "citation", ["ου γεγραπται"], "οὐ γέγραπται"),
    F("gegraptai_any", "citation", ["γεγραπται"], "γέγραπται, any"),
    F("oude_ten_graphen_anegnote", "citation", ["ουδε την γραφην ταυτην ανεγνωτε"],
      "οὐδὲ τὴν γραφὴν ταύτην ἀνέγνωτε"),
    F("ouk_anegnote", "citation", ["ουκ ανεγνωτε"], "οὐκ ἀνέγνωτε"),
    F("oudepote_anegnote", "citation", ["ουδεποτε ανεγνωτε"], "οὐδέποτε ἀνέγνωτε"),
    F("anegnote_any", "citation_control", ["ανεγνωτε"], "ἀνέγνωτε, any (control)"),
    F("eplerothe_he_graphe", "citation", ["επληρωθη η γραφη"], "ἐπληρώθη ἡ γραφή"),
    F("hina_plerothosin_hai_graphai", "citation", ["ινα πληρωθωσιν αι γραφαι"], "ἵνα πληρωθῶσιν αἱ γραφαί"),
    F("esaias_any", "citation_control", ["ησαιασ", "ησαια"], "Ἠσαΐας / Ἠσαΐᾳ (control)"),
    # identity confessions and the heavenly voice
    F("huios_tou_theou", "son_of_god", ["υιοσ του θεου", "υιου του θεου", "υιε του θεου", "υιον του θεου"],
      "υἱ- τοῦ θεοῦ, any case"),
    F("huios_theou_anarthrous", "son_of_god", ["υιοσ θεου", "υιου θεου", "υιε θεου", "υιον θεου"],
      "υἱ- θεοῦ without article"),
    F("huios_en_theou", "son_of_god", ["υιοσ ην θεου", "θεου υιοσ ην"], "υἱὸς ἦν θεοῦ / θεοῦ υἱὸς ἦν"),
    F("son_of_god_any", "son_of_god", SON_OF_GOD_ALTS, "υἱὸς (τοῦ) θεοῦ, every form above (the class)"),
    F("su_ei_ho_christos", "confession", ["συ ει ο χριστοσ"], "σὺ εἶ ὁ χριστός"),
    F("su_ei_ho_huios", "confession", ["συ ει ο υιοσ"], "σὺ εἶ ὁ υἱός"),
    F("ho_christos_any", "confession_control", ["ο χριστοσ"], "ὁ χριστός, any (control)"),
    F("ho_huios_mou_ho_agapetos", "heavenly_voice", ["ο υιοσ μου ο αγαπητοσ"], "ὁ υἱός μου ὁ ἀγαπητός"),
    F("phone_from_heaven_or_cloud", "heavenly_voice", ["φωνη ... εκ των ουρανων", "φωνη εκ τησ νεφελησ"],
      "φωνή ... ἐκ τῶν οὐρανῶν / φωνὴ ἐκ τῆς νεφέλης"),
    F("huion_agapeton_any", "heavenly_voice_control", ["υιον αγαπητον", "υιον ... αγαπητον"],
      "υἱὸν (...) ἀγαπητόν (control)"),
    # teaching onsets
    F("erxato_didaskein", "teaching_onset", ["ηρξατο διδασκειν", "ηρξατο ... διδασκειν"],
      "ἤρξατο (...) διδάσκειν (0-4 words between)"),
    F("kai_elegen_autois", "teaching_onset", ["και ελεγεν αυτοισ"], "καὶ ἔλεγεν αὐτοῖς"),
    F("elegen_autois_any", "teaching_onset_control", ["ελεγεν αυτοισ"], "ἔλεγεν αὐτοῖς, any (control)"),
    F("en_te_didache_autou", "teaching_onset", ["εν τη διδαχη αυτου"], "ἐν τῇ διδαχῇ αὐτοῦ"),
    F("edidasken_any", "teaching_onset_control", ["εδιδασκεν"], "ἐδίδασκεν, any (control)"),
    F("en_parabolais", "teaching_onset_control", ["εν παραβολαισ"], "ἐν παραβολαῖς (control)"),
    # time and way notices
    F("en_ekeinais_tais_hemerais", "time_notice", ["εν εκειναισ ταισ ημεραισ"], "ἐν ἐκείναις ταῖς ἡμέραις"),
    F("en_te_hodo", "way_notice", ["εν τη οδω"], "ἐν τῇ ὁδῷ"),
    F("opsias_genomenes", "time_notice", ["οψιασ γενομενησ", "οψιασ δε γενομενησ", "οψιασ ηδη γενομενησ"],
      "ὀψίας (δὲ / ἤδη) γενομένης"),
    F("proi", "time_notice", ["πρωι"], "πρωΐ"),
    F("lian_proi", "time_notice_control", ["λιαν πρωι"], "λίαν πρωΐ (control)"),
    F("opse_any", "time_notice_control", ["οψε"], "ὀψέ (control)"),
    # the hearing refrain
    F("ota_akouein_akoueto", "hearing_refrain", ["ωτα ακουειν ακουετω"], "(ὁ ἔχων / εἴ τις ἔχει) ὦτα ἀκούειν ἀκουέτω"),
    # Romans families measured on Mark (crosswalk controls)
    F("rom_ti_oun_eroumen", "rom_control", ["τι ουν ερουμεν"], "Romans DIATRIBE_QUESTION"),
    F("rom_ereis_oun", "rom_control", ["ερεισ ουν"], "Romans DIATRIBE_OBJECTOR"),
    F("rom_me_genoito", "rom_control", ["μη γενοιτο"], "Romans ME_GENOITO"),
    F("rom_o_anthrope", "rom_control", ["ω ανθρωπε"], "Romans APOSTROPHE"),
    F("rom_paulos_doulos", "rom_control", ["παυλοσ δουλοσ"], "Romans PRESCRIPT"),
    F("rom_charis_hymin", "rom_control", ["χαρισ υμιν και ειρηνη"], "Romans salutation"),
    F("rom_proton_men_eucharisto", "rom_control", ["πρωτον μεν ευχαριστω", "ευχαριστω"], "Romans THANKSGIVING"),
    F("rom_ou_thelo_agnoein", "rom_control", ["ου θελω ... υμασ αγνοειν", "ου γαρ θελω υμασ αγνοειν"],
      "Romans DISCLOSURE"),
    F("rom_parakalo_hymas", "rom_control", ["παρακαλω ουν υμασ", "παρακαλω δε υμασ"], "Romans APPEAL"),
    F("rom_adelphoi", "rom_control", ["αδελφοι"], "Romans VOCATIVE (the form ἀδελφοί, any case function)"),
    F("rom_ara_oun_dia_touto", "rom_control", ["αρα ουν", "δια τουτο"], "Romans INFERENTIAL"),
    F("rom_nyni_de", "rom_control", ["νυνι δε"], "Romans NYNI_DE"),
    F("rom_ou_monon_de", "rom_control", ["ου μονον δε"], "Romans OU_MONON_DE"),
    F("rom_travel", "rom_control", ["ελθειν προσ υμασ", "σπανιαν", "πορευομαι"], "Romans TRAVEL"),
    F("rom_synistemi", "rom_control", ["συνιστημι"], "Romans COMMENDATION"),
    F("rom_greeting", "rom_control", ["ασπασασθε", "ασπαζονται", "ασπαζεται", "ασπαζομαι"], "Romans GREETING"),
    F("rom_grace_benediction", "rom_control", ["η χαρισ του κυριου"], "Romans GRACE_BENEDICTION"),
    F("rom_peace_benediction", "rom_control", ["θεοσ τησ ειρηνησ"], "Romans PEACE_BENEDICTION"),
    F("rom_doxology", "rom_control", ["ω η δοξα", "αυτω η δοξα", "ευλογητοσ εισ τουσ αιωνασ"], "Romans DOXOLOGY"),
    F("rom_eis_tous_aionas", "rom_control", ["εισ τουσ αιωνασ"], "Romans doxology control"),
    F("rom_citation_forms", "rom_control", ["καθαπερ γεγραπται", "γεγραπται γαρ", "λεγει η γραφη",
                                            "λεγει γαρ η γραφη", "η γραφη λεγει", "λεγει κυριοσ"],
      "Romans CITATION forms absent from Mark's own family"),
    F("rom_peri_de", "rom_control", ["περι δε"], "1 Corinthians TOPIC_MARKER form (Romans cor_control)"),
]

# citation_sweep families: (FAMILY, role, members); pairs = union of RP verse lists
CONST_FAMILIES = [
    ("IMMEDIACY", "onset_candidate", ["kai_immediacy"]),
    ("SEQUENCE_PALIN", "evidence", ["kai_palin"]),
    ("SEQUENCE_EGENETO", "evidence", ["kai_egeneto"]),
    ("AMEN_SAYING", "onset_candidate", ["amen_saying_any"]),
    ("SON_OF_MAN", "evidence", ["son_of_man_any_case"]),
    ("PASSION_PREDICTION", "onset_candidate", ["passion_dei_polla_pathein", "resurrection_on_third_day_any"]),
    ("SON_OF_MAN_HANDED_OVER", "evidence", ["son_of_man_handed_over"]),
    ("SILENCE_COMMAND", "closing_candidate", ["silence_any"]),
    ("CITATION", "onset_candidate", ["gegraptai_any", "oude_ten_graphen_anegnote", "ouk_anegnote",
                                     "oudepote_anegnote", "eplerothe_he_graphe", "hina_plerothosin_hai_graphai"]),
    ("SON_OF_GOD", "evidence", ["son_of_god_any"]),
    ("CONFESSION", "evidence", ["su_ei_ho_christos", "su_ei_ho_huios"]),
    ("HEAVENLY_VOICE", "evidence", ["ho_huios_mou_ho_agapetos"]),
    ("TEACHING_ONSET", "onset_candidate", ["erxato_didaskein", "en_te_didache_autou"]),
    ("KAI_ELEGEN_AUTOIS", "evidence", ["kai_elegen_autois"]),
    ("TIME_NOTICE", "onset_candidate", ["en_ekeinais_tais_hemerais", "opsias_genomenes", "proi"]),
    ("WAY_NOTICE", "evidence", ["en_te_hodo"]),
    ("HEARING_REFRAIN", "closing_candidate", ["ota_akouein_akoueto"]),
]
# G7 witness-difference classes: (CLASS, members). Every CONST family is also run.
G7_CLASSES = [
    ("IMMEDIACY_WORD", ["euthys_any", "eutheos_any"]),
    ("KAI_IMMEDIACY", ["kai_euthys", "kai_eutheos"]),
    ("CITATION_INTRO", ["kathos_gegraptai", "hos_gegraptai", "pos_gegraptai", "hoti_gegraptai", "ou_gegraptai"]),
    ("RESURRECTION_NOTICE", ["meta_treis_hemeras_anastenai", "meta_treis_hemeras_anastesetai",
                             "te_trite_hemera_anastesetai"]),
    ("AMEN_SAYING_FORMS", ["amen_lego_hymin", "amen_gar_lego_hymin", "amen_de_lego_hymin", "amen_lego_soi"]),
    ("SON_OF_GOD_FORMS", ["huios_tou_theou", "huios_theou_anarthrous", "huios_en_theou"]),
]
# English triggers in the WEB a claim arm would key on (measured, not ruled)
WEB_TRIGGERS = {"IMMEDIACY": ["immediately", "Immediately", "straightway", "Straightway"],
                "SEQUENCE_PALIN": ["again"], "SEQUENCE_EGENETO": ["It happened", "it happened", "came to pass"],
                "AMEN_SAYING": ["Most certainly", "most certainly"], "SON_OF_MAN": ["Son of Man"],
                "PASSION_PREDICTION": ["three days", "third day", "suffer many things"],
                "SON_OF_MAN_HANDED_OVER": ["betrayed", "delivered"],
                "SILENCE_COMMAND": ["tell no one", "Tell no one", "say nothing", "no one should know",
                                    "tell anyone", "make him known"],
                "CITATION": ["written", "Haven't you", "Scripture"], "SON_OF_GOD": ["Son of God"],
                "CONFESSION": ["You are the Christ", "You are the Son"], "HEAVENLY_VOICE": ["my beloved Son"],
                "TEACHING_ONSET": ["began to teach", "in his teaching"],
                "KAI_ELEGEN_AUTOIS": ["He said to them", "he said to them"],
                "TIME_NOTICE": ["In those days", "in those days", "evening", "early"],
                "WAY_NOTICE": ["on the way", "On the way", "by the way"], "HEARING_REFRAIN": ["ears to hear"]}

# the orchestrator's reading candidates (classified, not trusted): family, label, verses, member formulae, WEB keywords
CANDIDATES = [
    ("passion_prediction", "the passion predictions (8:31, 9:31, 10:33-34)", ["8.31", "9.31", "10.33", "10.34"],
     ["passion_dei_polla_pathein", "resurrection_on_third_day_any", "son_of_man_handed_over", "polla_pathein"],
     ["suffer many things", "three days", "third day", "delivered", "killed"]),
    ("silence_command", "the silence commands",
     ["1.25", "1.34", "1.44", "3.12", "5.43", "7.36", "8.26", "8.30", "9.9"],
     ["silence_any", "phimotheti"],
     ["tell no one", "Tell no one", "say nothing", "Be quiet", "didn't allow", "no one should know", "tell anyone",
      "make him known", "warned"]),
    ("amen_lego_hymin", "ἀμὴν λέγω ὑμῖν",
     ["3.28", "8.12", "9.1", "9.41", "10.15", "10.29", "11.23", "12.43", "13.30", "14.9", "14.18", "14.25", "14.30"],
     ["amen_lego_hymin", "amen_gar_lego_hymin", "amen_de_lego_hymin", "amen_lego_soi"],
     ["Most certainly", "most certainly"]),
    ("citation", "the citation formulae", ["1.2", "7.6", "9.12", "9.13", "11.17", "12.10", "12.26", "14.21", "14.27"],
     ["gegraptai_any", "oude_ten_graphen_anegnote", "ouk_anegnote", "oudepote_anegnote", "eplerothe_he_graphe",
      "hina_plerothosin_hai_graphai"], ["written", "read", "Scripture"]),
    ("son_of_god", "υἱὸς (τοῦ) θεοῦ", ["1.1", "3.11", "5.7", "15.39"], ["son_of_god_any"],
     ["Son of God", "Son of the Most High God"]),
    ("heavenly_voice", "the heavenly voice", ["1.11", "9.7"], ["ho_huios_mou_ho_agapetos", "phone_from_heaven_or_cloud"],
     ["my beloved Son", "voice"]),
    ("en_ekeinais_tais_hemerais", "ἐν ἐκείναις ταῖς ἡμέραις", ["1.9", "8.1", "13.17", "13.24"],
     ["en_ekeinais_tais_hemerais"], ["In those days", "in those days"]),
    ("en_te_hodo", "ἐν τῇ ὁδῷ", ["8.27", "9.33", "9.34", "10.32", "10.52"], ["en_te_hodo"],
     ["on the way", "On the way", "the way"]),
]
STRUCTURE_RANGES = [("journey_section", "Mark.8.27-10.52"), ("intercalation_3_20_35", "Mark.3.20-35"),
                    ("intercalation_5_21_43", "Mark.5.21-43"), ("intercalation_6_7_30", "Mark.6.7-30"),
                    ("intercalation_11_12_25", "Mark.11.12-25"), ("intercalation_14_1_11", "Mark.14.1-11"),
                    ("intercalation_14_53_72", "Mark.14.53-72")]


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
            out.append((i, j, alt))
            break
    return out


def sign_glued(raw):
    """the skeleton with each critical sign or double bracket glued to its neighbour (a private-use, non-separator
    character): what a sign would break if it were not a separator"""
    return G.skeleton("".join(GLUE if c in NONTEXT else c for c in raw))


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
    verses, positions, quotes, matched, signed, hits = [], {}, {}, {}, [], {}
    for k in order:
        h = match(prep[k], spec)
        if not h:
            continue
        r = ref(k)
        verses.append(r)
        ws = prep[k]["ws"]
        positions[r] = [prep[k]["pos"][i] for i, _, _ in h]
        hits[r] = [(i, j, alt, ws[i]["s"], ws[j - 1]["e"]) for i, j, alt in h]
        quotes[r] = texts[k][hits[r][0][3]:hits[r][0][4]]
        matched[r] = sorted({a for _, _, a in h})
        for i, j, alt, s, e in hits[r]:
            q = texts[k][s:e]
            if any(c in NONTEXT for c in q):
                kept = (" ... " not in alt) and G.bounded_in(alt, sign_glued(texts[k]), False)
                signed.append({"verse": r, "quote": q, "found_if_signs_were_not_separators": kept})
                break
    sub = [ref(k) for k in order if any(substring_in(a, prep[k]["sk"]) for a in spec["alts"])]
    bnd = [ref(k) for k in order if any(bounded_in_alt(a, prep[k]["sk"]) for a in spec["alts"])]
    return {"verses": verses, "positions": positions, "quotes": quotes, "matched": matched, "signed": signed,
            "hits": hits, "substring": sub, "bounded_unconstrained": bnd}


def passage_split(hit_list, span):
    """attribute each hit (i, j, alt, s, e) in a verse carrying an in-verse bracketed passage (open, close offsets)"""
    o, c = span
    inside = [h for h in hit_list if o < h[3] and h[4] <= c]
    own = [h for h in hit_list if h[4] <= o]
    cross = [h for h in hit_list if h not in inside and h not in own]
    return inside, own, cross


def evaluate(wit, diff_verses, sbl_absent, passages, ending_keys):
    """wit = {'rp': {k: raw}, 'sbl': {k: raw}} -> {name: entry}, {name: {w: run}}, prepared"""
    prepd = {w: prepare(t) for w, t in wit.items()}
    absent = {ref(k) for k in sbl_absent}
    ending = {ref(k) for k in ending_keys}
    runs, out = {}, {}
    for spec in FORMULAE:
        rr = {w: run_formula(spec, wit[w], *prepd[w]) for w in ("rp", "sbl")}
        runs[spec["name"]] = rr
        a, b = set(rr["rp"]["verses"]), set(rr["sbl"]["verses"])
        psg, own_words, crossing = {}, {}, []
        for k, span in sorted(passages.items()):
            r = ref(k)
            inside, own, cross = passage_split(rr["sbl"]["hits"].get(r, []), span)
            psg[r] = [{"quote": wit["sbl"][k][h[3]:h[4]], "char_offset": h[3], "alt": h[2]} for h in inside]
            own_words[r] = {"rp": r in a, "sbl": bool(own)}
            crossing += [{"verse": r, "quote": wit["sbl"][k][h[3]:h[4]], "char_offset": h[3]} for h in cross]
        dis = []
        for r in sorted((a ^ b) - absent, key=vk):
            if r in b and r not in a and r in psg and psg[r] and not own_words[r]["sbl"] and \
                    not any(x["verse"] == r for x in crossing):
                cause = ("sbl bracketed passage only (every SBLGNT hit in this verse lies inside the double-bracketed "
                         "passage SBLGNT prints within the verse; RP prints no such passage)")
            elif r in diff_verses:
                cause = "wording (RP and SBLGNT skeletons differ in this verse)"
            else:
                cause = "position class only (same skeleton; the editions punctuate differently)"
            dis.append({"verse": r, "rp": r in a, "sbl": r in b,
                        "rp_quote": rr["rp"]["quotes"].get(r), "sbl_quote": rr["sbl"]["quotes"].get(r),
                        "cause": cause})
        cons = {k: spec[k] for k in ("positions",) if spec.get(k)}
        e = {"family": spec["family"], "gloss": spec["gloss"], "pattern": spec["alts"],
             "constraints": cons or None,
             "count_rp": len(rr["rp"]["verses"]), "verses_rp": rr["rp"]["verses"],
             "count_sbl": len(rr["sbl"]["verses"]), "verses_sbl": rr["sbl"]["verses"],
             "occurrences_rp": sum(len(v) for v in rr["rp"]["hits"].values()),
             "occurrences_sbl": sum(len(v) for v in rr["sbl"]["hits"].values()),
             "witness_disagreements": dis,
             "in_zones": {"absent_in_sbl": {"rp": sorted(a & absent, key=vk), "sbl": sorted(b & absent, key=vk),
                                            "sbl_note": "SBLGNT prints none of these verses: an empty SBLGNT list is "
                                                        "absence, not a zero"}},
             "in_ending": {"ending_range": {"rp": [r for r in rr["rp"]["verses"] if r in ending],
                                            "sbl": [r for r in rr["sbl"]["verses"] if r in ending]},
                           "sbl_bracketed_passage_hits": psg,
                           "own_words_of_passage_verse": own_words,
                           "crossing_the_passage_edge": crossing},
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


def g7_class(members, wit, prepd, runs, sbl_absent, passages):
    """align RP and SBLGNT skeleton tokens per verse; classify every hit occurrence of the class"""
    rp_prep, sbl_prep = prepd["rp"][1], prepd["sbl"][1]

    def occs(w, r):
        seen = {}
        for m in members:
            for (i, j, alt, s, e) in runs[m][w]["hits"].get(r, []):
                if i not in seen:
                    seen[i] = (i, j, m, s, e)
        return [seen[i] for i in sorted(seen)]

    verses = sorted({r for m in members for w in ("rp", "sbl") for r in runs[m][w]["verses"]}, key=vk)
    cats = {"same_form": [], "alternation_same_slot": [], "rp_only_no_counterpart": [],
            "sbl_only_no_counterpart": [], "sbl_only_in_bracketed_passage": [], "rp_hit_sbl_absent": []}
    pairs, quotes = {}, []
    for r in verses:
        k = vk(r)
        ro = occs("rp", r)
        if k in sbl_absent:
            cats["rp_hit_sbl_absent"] += [{"verse": r, "rp_form": " ".join(x["sk"] for x in rp_prep[k]["ws"][o[0]:o[1]])}
                                          for o in ro]
            continue
        so = occs("sbl", r)
        rt = [x["sk"] for x in rp_prep[k]["ws"]]
        st = [x["sk"] for x in sbl_prep[k]["ws"]]
        ops = difflib.SequenceMatcher(None, rt, st, autojunk=False).get_opcodes()
        used = set()
        for (i, j, m, s, e) in ro:
            region = None
            for tag, i1, i2, j1, j2 in ops:
                if i1 <= i < i2:
                    if tag == "equal":
                        region = (j1 + (i - i1), j1 + (i - i1))
                    elif tag == "replace":
                        region = (j1, j2 - 1)
                    break
            cand = [o for o in so if o[0] not in used and region and region[0] <= o[0] <= region[1]]
            rform = " ".join(rt[i:j])
            rq = wit["rp"][k][s:e]
            if cand:
                o = cand[0]
                used.add(o[0])
                sform = " ".join(st[o[0]:o[1]])
                if rform == sform:
                    cats["same_form"].append(r)
                else:
                    sq = wit["sbl"][k][o[3]:o[4]]
                    cats["alternation_same_slot"].append({"verse": r, "rp_form": rform, "sbl_form": sform,
                                                          "rp_quote": rq, "sbl_quote": sq})
                    quotes += [("rp", k, rq), ("sbl", k, sq)]
                    pairs[rform + " -> " + sform] = pairs.get(rform + " -> " + sform, 0) + 1
            else:
                cats["rp_only_no_counterpart"].append({"verse": r, "rp_form": rform, "rp_quote": rq})
                quotes.append(("rp", k, rq))
        for o in so:
            if o[0] in used:
                continue
            sform = " ".join(st[o[0]:o[1]])
            sq = wit["sbl"][k][o[3]:o[4]]
            quotes.append(("sbl", k, sq))
            span = passages.get(k)
            if span and span[0] < o[3] and o[4] <= span[1]:
                cats["sbl_only_in_bracketed_passage"].append({"verse": r, "sbl_form": sform, "sbl_quote": sq})
            else:
                cats["sbl_only_no_counterpart"].append({"verse": r, "sbl_form": sform, "sbl_quote": sq})
    member_counts = {m: [len(runs[m]["rp"]["verses"]), len(runs[m]["sbl"]["verses"])] for m in members}
    union = {w: sorted({r for m in members for r in runs[m][w]["verses"]}, key=vk) for w in ("rp", "sbl")}
    res = {"members": members, "member_verse_counts_rp_sbl": member_counts,
           "class_verse_counts": {"rp": len(union["rp"]), "sbl": len(union["sbl"])},
           "member_counts_differ": any(a != b for a, b in member_counts.values()),
           "occurrence_counts": {c: len(v) for c, v in cats.items()},
           "alternation_pairs": dict(sorted(pairs.items())),
           "same_form_verses": sorted(set(cats["same_form"]), key=vk),
           "detail": {c: v for c, v in cats.items() if c != "same_form"}}
    return res, quotes


# ---------------------------------------------------------------- selftest over synthetic lines
def selftest():
    rp = {
        (1, 1): "Καὶ εὐθέως ἐξελθὼν ἐκ τοῦ ὕδατος εἶδεν.",
        (1, 2): "Καὶ λέγει αὐτοῖς, Ἀμὴν λέγω ὑμῖν ὅτι οὐ μὴ παρέλθῃ.",
        (1, 3): "καθὼς γέγραπται περὶ αὐτοῦ.",
        (1, 4): "Καὶ ἤρξατο διδάσκειν αὐτοὺς ὅτι δεῖ τὸν υἱὸν τοῦ ἀνθρώπου πολλὰ παθεῖν, καὶ μετὰ τρεῖς ἡμέρας "
                "ἀναστῆναι.",
        (1, 5): "εἶπεν δέ, Ἀμὴν λέγω σοι.",
        (1, 6): "καὶ ἐφοβοῦντο γάρ.",
        (1, 7): "καὶ λέγει αὐτοῖς, Ἀμὴν λέγω ὑμῖν.",
        (1, 8): "Καὶ ἐπληρώθη ἡ γραφὴ ἡ λέγουσα.",
        (1, 9): "Πρωΐας δὲ γενομένης ἦλθεν.",
        (1, 10): "Ὡς γέγραπται ἐν τοῖς προφήταις.",
    }
    sbl = {k: t for k, t in rp.items() if k != (1, 8)}
    sbl[(1, 1)] = "Καὶ εὐθὺς ἐξελθὼν ἐκ τοῦ ὕδατος εἶδεν."
    sbl[(1, 5)] = "εἶπεν δέ, Ἀμὴν ⟦λέγω σοι⟧."
    sbl[(1, 6)] = "καὶ ἐφοβοῦντο γάρ. ⟦Πάντα δὲ ἐξήγγειλαν, καὶ εὐθὺς ἐξαπέστειλεν. ἀμήν.⟧"
    sbl[(1, 7)] = "καὶ λέγει αὐτοῖς."
    sbl[(1, 10)] = "Καθὼς γέγραπται ἐν τῷ Ἠσαΐᾳ."
    absent = {(1, 8)}
    passages = {(1, 6): (sbl[(1, 6)].index("⟦"), sbl[(1, 6)].index("⟧"))}
    diff = {ref(k) for k in sbl if G.skeleton(rp[k]) != G.skeleton(sbl[k])}
    out, runs, prepd = evaluate({"rp": rp, "sbl": sbl}, diff, absent, passages, {(1, 5)})
    V = lambda n, w="rp": out[n]["verses_" + w]
    R = lambda *vs: ["Mark.1.%d" % v for v in vs]
    D = lambda n: [d["verse"] for d in out[n]["witness_disagreements"]]
    tok_ok = all([w["sk"] for w in prepd[x][1][k]["ws"]] == G.skeleton(t[k]).split()
                 for x, t in (("rp", rp), ("sbl", sbl)) for k in t)
    wit = {"rp": rp, "sbl": sbl}
    g7i, q7i = g7_class(["euthys_any", "eutheos_any"], wit, prepd, runs, absent, passages)
    g7c, q7c = g7_class(["kathos_gegraptai", "hos_gegraptai"], wit, prepd, runs, absent, passages)
    g7a, q7a = g7_class(["amen_lego_hymin", "amen_lego_soi"], wit, prepd, runs, absent, passages)
    mid = {"Mark.1.4": rp[(1, 4)].index("καὶ μετὰ")}
    g6 = g6_split(mid, rp, runs)
    after = {x["formula"] for x in g6["Mark.1.4"]["after_pilcrow"]}
    before = {x["formula"] for x in g6["Mark.1.4"]["before_pilcrow"]}
    sg = out["amen_lego_soi"].get("sbl_hits_with_a_critical_sign_inside", [])
    quotes_ok = all(G.collate(q, wit[w][vk(r)]) == "byte"
                    for e in out.values() for w in ("rp", "sbl") for r, q in e["quotes_" + w].items())
    quotes_ok &= all(G.collate(q, wit[w][k]) == "byte" for w, k, q in q7i + q7c + q7a)
    quotes_ok &= all(G.collate(x["quote"], sbl[vk(r)]) == "byte" for e in out.values()
                     for r, xs in e["in_ending"]["sbl_bracketed_passage_hits"].items() for x in xs)
    res = [
        ("tokenisation equals greek_lib.skeleton(verse).split() (critical signs and double brackets included)", tok_ok),
        ("immediacy: καὶ εὐθέως RP 1.1; καὶ εὐθύς SBLGNT 1.1 and 1.6; the class hits RP 1.1 and SBLGNT 1.1, 1.6; its "
         "only disagreement is 1.6, caused by the bracketed passage alone",
         V("kai_eutheos") == R(1) and V("kai_euthys", "sbl") == R(1, 6) and V("kai_immediacy") == R(1)
         and V("kai_immediacy", "sbl") == R(1, 6) and D("kai_immediacy") == R(6)
         and out["kai_immediacy"]["witness_disagreements"][0]["cause"].startswith("sbl bracketed passage only")),
        ("amen saying ἀμὴν λέγω ὑμῖν: RP 1.2 and 1.7, SBLGNT 1.2; 1.7 is a wording disagreement",
         V("amen_lego_hymin") == R(2, 7) and V("amen_lego_hymin", "sbl") == R(2) and D("amen_lego_hymin") == R(7)
         and out["amen_lego_hymin"]["witness_disagreements"][0]["cause"].startswith("wording")),
        ("citation formula καθὼς γέγραπται: RP 1.3, SBLGNT 1.3 and 1.10; ὡς γέγραπται RP 1.10 only; word-bounded, "
         "ὡς γέγραπται does not hit inside καθὼς γέγραπται, though a substring reading does (SBLGNT 1.3, 1.10)",
         V("kathos_gegraptai") == R(3) and V("kathos_gegraptai", "sbl") == R(3, 10) and V("hos_gegraptai") == R(10)
         and V("hos_gegraptai", "sbl") == []
         and out["hos_gegraptai"]["substring_reading"]["sbl"]["substring_only_verses"] == R(3, 10)
         and out["hos_gegraptai"]["substring_reading"]["rp"]["substring_only_verses"] == R(3)),
        ("passion prediction δεῖ τὸν υἱὸν τοῦ ἀνθρώπου πολλὰ παθεῖν and μετὰ τρεῖς ἡμέρας ἀναστῆναι at 1.4 in both",
         V("passion_dei_polla_pathein") == V("passion_dei_polla_pathein", "sbl") == R(4)
         and V("meta_treis_hemeras_anastenai") == V("meta_treis_hemeras_anastenai", "sbl") == R(4)),
        ("SBLGNT double bracket inside a pattern (1.5): the skeleton match still hits; a glued reading would not; the "
         "quote keeps the bracket and collates at byte",
         V("amen_lego_soi", "sbl") == R(5) and len(sg) == 1 and sg[0]["verse"] == "Mark.1.5"
         and sg[0]["found_if_signs_were_not_separators"] is False and "⟦" in sg[0]["quote"]
         and out["amen_lego_soi"]["in_ending"]["ending_range"] == {"rp": R(5), "sbl": R(5)}),
        ("RP/SBLGNT pair where only one witness hits: 1.7 RP only, and G7 calls it a hit with no counterpart",
         [x["verse"] for x in g7a["detail"]["rp_only_no_counterpart"]] == R(7)
         and g7a["occurrence_counts"]["alternation_same_slot"] == 0),
        ("RP verse with no SBLGNT counterpart (1.8): in_zones RP only, never a disagreement",
         V("eplerothe_he_graphe") == R(8) and V("eplerothe_he_graphe", "sbl") == []
         and out["eplerothe_he_graphe"]["in_zones"]["absent_in_sbl"]["rp"] == R(8)
         and out["eplerothe_he_graphe"]["in_zones"]["absent_in_sbl"]["sbl"] == []
         and out["eplerothe_he_graphe"]["witness_disagreements"] == []),
        ("bracketed passage inside a verse (1.6): ἀμήν and καὶ εὐθύς attributed to the passage once each, none to "
         "the verse's own words",
         [x["quote"] for x in out["amen_any"]["in_ending"]["sbl_bracketed_passage_hits"]["Mark.1.6"]] == ["ἀμήν"]
         and out["amen_any"]["in_ending"]["own_words_of_passage_verse"]["Mark.1.6"] == {"rp": False, "sbl": False}
         and len(out["kai_euthys"]["in_ending"]["sbl_bracketed_passage_hits"]["Mark.1.6"]) == 1
         and out["amen_any"]["in_ending"]["crossing_the_passage_edge"] == []),
        ("substring vs word-bounded: πρωι inside Πρωΐας is substring-only (1.9); no bounded hit",
         V("proi") == [] and out["proi"]["substring_reading"]["rp"]["substring_only_verses"] == R(9)),
        ("G7 immediacy: ευθεωσ -> ευθυσ alternation at the same slot (1.1); the passage hit (1.6) is SBLGNT-only "
         "inside the bracketed passage",
         g7i["alternation_pairs"] == {"ευθεωσ -> ευθυσ": 1}
         and [x["verse"] for x in g7i["detail"]["alternation_same_slot"]] == R(1)
         and [x["verse"] for x in g7i["detail"]["sbl_only_in_bracketed_passage"]] == R(6)
         and g7i["detail"]["sbl_only_no_counterpart"] == []),
        ("G7 citation: ωσ γεγραπται -> καθωσ γεγραπται alternation at the same slot (1.10); 1.3 same form",
         g7c["alternation_pairs"] == {"ωσ γεγραπται -> καθωσ γεγραπται": 1} and g7c["same_form_verses"] == R(3)),
        ("G6: with a mid-verse mark before καὶ μετὰ (1.4), the resurrection notice falls after it and ἤρξατο "
         "διδάσκειν before it",
         "meta_treis_hemeras_anastenai" in after and "erxato_didaskein" in before
         and "meta_treis_hemeras_anastenai" not in before and "erxato_didaskein" not in after),
        ("every synthetic Greek quotation collates at tier byte in its witness", quotes_ok),
    ]
    return res


# ---------------------------------------------------------------- G6
def g6_split(midverse, rp_texts, runs):
    out = {}
    for r, off in sorted(midverse.items(), key=lambda x: vk(x[0])):
        k = vk(r)
        t = rp_texts[k]
        after, before = [], []
        for n, rr in runs.items():
            for (i, j, alt, s, e) in rr["rp"]["hits"].get(r, []):
                (after if s >= off else before).append({"formula": n, "char_offset": s, "quote": t[s:e]})
        out[r] = {"pilcrow_offset": off, "after_pilcrow": sorted(after, key=lambda x: (x["char_offset"], x["formula"])),
                  "before_pilcrow": sorted(before, key=lambda x: (x["char_offset"], x["formula"]))}
    return out


# ---------------------------------------------------------------- web text
WEB_MARKS = ("|q1", "|q2", "|nb", "|m", "¶")


def parse_web(raw):
    """{(c, v): [segments]} from Mark_web_clean.txt: the verse line's text, then each continuation line with its marker
    removed (each segment is a substring of its raw line). Also the [v] line count and the continuation count."""
    verses, ch, cur, cont, vlines = {}, 0, None, 0, 0
    for line in raw.split("\n"):
        if line.startswith("===== MARK ") and line.endswith(" ====="):
            ch, cur = int(line.split()[2]), None
            continue
        if line.startswith("[v] "):
            n, text = line[4:].split(" ", 1)
            vlines += 1
            cur = (ch, int(n))
            verses[cur] = [text.strip()]
            continue
        s = line.strip()
        if s in ("", "¶"):
            continue
        for mark in WEB_MARKS:
            if s.startswith(mark):
                s = s[len(mark):].strip()
        if s:
            verses[cur].append(s)
            cont += 1
    return verses, vlines, cont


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
    pm, omap, vinv, vchk = J("pmarks_Mark.json"), J("web_greek_offset_map.json"), J("verse_inventory.json"), \
        J("web_greek_verse_check.json")
    wit = {}
    for w, n in (("rp", "Mark_rp.txt"), ("sbl", "Mark_sbl.txt")):
        d = {}
        for line in raw[n].decode("utf-8").splitlines():
            key, text = line.split("\t", 1)
            assert key.split(".")[0] == BOOK
            d[vk(key)] = text
        wit[w] = d
    wtext = raw["Mark_web_clean.txt"].decode("utf-8")
    web, vlines, cont_lines = parse_web(wtext)
    webf = G.load_web_clean()
    A = []

    # totals, numbering, faces
    def per_ch(keys):
        return {str(c): sum(1 for k in keys if k[0] == c) for c in sorted({k[0] for k in keys})}

    def last_v(keys):
        return {str(c): max(v for cc, v in keys if cc == c) for c in sorted({k[0] for k in keys})}
    pc = {w: per_ch(list(wit[w])) for w in ("rp", "sbl")}
    pc["web"] = per_ch(list(web))
    lv = {w: last_v(list(wit[w])) for w in ("rp", "sbl")}
    lv["web"] = last_v(list(web))
    count_vs_last = {w: {c: {"count": pc[w][c], "last_verse": lv[w][c],
                             "missing_numbers": [v for v in range(1, lv[w][c] + 1) if (int(c), v) not in
                                                 (web if w == "web" else wit[w])]}
                         for c in pc[w] if pc[w][c] != lv[w][c]} for w in ("web", "rp", "sbl")}
    sbl_absent = sorted(set(wit["rp"]) - set(wit["sbl"]))
    A.append(("16 chapters; 678 WEB, 678 RP and 673 SBLGNT verses, equal to what mark_lib loads; the absent verses are "
              "7:16, 9:44, 9:46, 11:26, 15:28; SBLGNT prints no verse RP does not",
              len(pc["rp"]) == len(pc["web"]) == len(pc["sbl"]) == 16 and sum(pc["rp"].values()) == 678
              and sum(pc["web"].values()) == 678 and sum(pc["sbl"].values()) == 673
              and sbl_absent == SBL_ABSENT_EXPECTED and set(wit["sbl"]) <= set(wit["rp"])
              and len(webf) == 678 and G.TOTAL_VERSES == 678 and G.GREEK_TOTAL_VERSES == 678))
    A.append(("per-chapter counts: RP = WEB = verse_inventory.json = mark_lib.LAST_VERSE = GREEK_LAST_VERSE; SBLGNT "
              "less the 5; equal web_greek_verse_check.json; chapters 7, 9, 11, 15 the only divergent chapters",
              pc["rp"] == pc["web"] == {str(c): n for c, n in vinv["chapters"].items()}
              == {str(c): n for c, n in G.LAST_VERSE.items()} == {str(c): n for c, n in G.GREEK_LAST_VERSE.items()}
              and all((vchk["per_chapter"][c]["web"], vchk["per_chapter"][c]["rp"], vchk["per_chapter"][c]["sbl"])
                      == (n, n, pc["sbl"][c]) for c, n in pc["rp"].items())
              and [c for c in pc["rp"] if pc["rp"][c] != pc["sbl"][c]] == ["7", "9", "11", "15"]
              and vchk["divergent_chapters"] == [7, 9, 11, 15] and sum(vinv["chapters"].values()) == 678
              and vinv.get("total_verses", 678) == 678))
    A.append(("count versus last verse number: equal in every chapter on the WEB and RP faces; on the SBLGNT face they "
              "part in chapters 7, 9, 11 and 15 only, each gap being exactly that chapter's absent verses",
              count_vs_last["web"] == {} and count_vs_last["rp"] == {}
              and sorted(count_vs_last["sbl"], key=int) == ["7", "9", "11", "15"]
              and sorted((int(c), v) for c, d in count_vs_last["sbl"].items() for v in d["missing_numbers"])
              == SBL_ABSENT_EXPECTED
              and all(d["last_verse"] == pc["rp"][c] for c, d in count_vs_last["sbl"].items())))
    zk = lambda z: vk(z["ref"])
    abs_zone = sorted(zk(z) for z in omap["zones"] if z["kind"] == "absent_in_sbl")
    A.append(("numbering is offset zero, not identity: identity_throughout false, ref_offset_zero_throughout true, "
              "5 zones all absent_in_sbl at offset 0, equal to mark_lib.SBL_ABSENT; WEB_EMPTY empty; verse_inventory "
              "numbering_face WEB; WEB and RP carry the same verse keys; web_to_greek is identity and sbl_prints is "
              "False only at the 5",
              omap["identity_throughout"] is False and omap["ref_offset_zero_throughout"] is True
              and len(omap["zones"]) == 5 and all(z["offset"] == 0 for z in omap["zones"])
              and abs_zone == sbl_absent and set(abs_zone) == set(G.SBL_ABSENT) and G.WEB_EMPTY == frozenset()
              and pm["web_empty_verse_markers"] == []
              and vinv["numbering_face"] == "WEB" and set(wit["rp"]) == set(web) == set(webf)
              and all(G.web_to_greek(*k) == k and G.greek_to_web(*k) == k for k in web)
              and [k for k in sorted(web) if not G.sbl_prints(*k)] == SBL_ABSENT_EXPECTED))
    lw = G.load_witnesses()
    fold = {k: " ".join(v) for k, v in web.items()}
    A.append(("mark_lib.load_witnesses() equals this builder's own parse of RP and SBLGNT; its WEB fold equals the "
              "builder's", lw["rp"] == wit["rp"] and lw["sbl"] == wit["sbl"] and lw["web"] == fold == webf))
    A.append(("mark_lib's sign constants equal this builder's: SIGLA U+2E00-U+2E05, DOUBLE_BRACKETS U+27E6/7",
              G.SIGLA == SIGLA and G.DOUBLE_BRACKETS == BRACKETS))
    order = sorted(wit["rp"])
    diff = sorted((ref(k) for k in order if k in wit["sbl"] and G.skeleton(wit["rp"][k]) != G.skeleton(wit["sbl"][k])),
                  key=vk)
    A.append(("RP/SBLGNT wording differs (after greek_lib.skeleton) in 501 verses of the 673 both print, equal to "
              "pmarks rp_sbl_differences", len(diff) == 501 and diff == sorted(pm["rp_sbl_differences"], key=vk)))
    sorder = sorted(wit["sbl"])
    sign_verses = sorted((ref(k) for k in sorder if any(c in SIGLA for c in wit["sbl"][k])), key=vk)
    n_signs = sum(1 for k in sorder for c in wit["sbl"][k] if c in SIGLA)
    A.append(("SBLGNT carries 1245 critical signs U+2E00-U+2E05 over 508 verses, equal to pmarks sbl_variant_sites",
              n_signs == 1245 and len(sign_verses) == 508 and sign_verses == sorted(pm["sbl_variant_sites"], key=vk)))
    A.append(("RP carries no critical sign, no double bracket and no pilcrow",
              not any(c in NONTEXT or c == "¶" for t in wit["rp"].values() for c in t)))

    # double brackets: offsets and their unit
    dbl = pm["sbl_double_brackets"]
    br_cp = {r: {"open": [wit["sbl"][vk(r)][o] for o in d["open"]], "close": [wit["sbl"][vk(r)][o] for o in d["close"]]}
             for r, d in dbl.items()}

    def byte_at(t, o):
        b = t.encode("utf-8")
        try:
            b[:o].decode("utf-8")
        except UnicodeDecodeError:
            return None
        return b[o:].decode("utf-8")[:1]
    br_bytes = {r: {"open": [byte_at(wit["sbl"][vk(r)], o) for o in d["open"]],
                    "close": [byte_at(wit["sbl"][vk(r)], o) for o in d["close"]]} for r, d in dbl.items()}
    found_br = {ref(k): {"open": [i for i, c in enumerate(t) if c == "⟦"], "close": [i for i, c in enumerate(t) if c == "⟧"]}
                for k, t in sorted(wit["sbl"].items()) if any(c in BRACKETS for c in t)}
    passage_span = (dbl[ref(PASSAGE_VERSE)]["open"][0], dbl[ref(PASSAGE_VERSE)]["close"][0])
    A.append(("pmarks sbl_double_brackets offsets are code-point offsets into the SBLGNT verse text: each names a "
              "bracket of the right kind there, every bracket in SBLGNT is named, and the UTF-8 byte reading names "
              "none; 16:8 carries one pair (its passage), 16:9 opens at 0, 16:20 closes at its last character",
              all(set(v["open"]) <= {"⟦"} and set(v["close"]) <= {"⟧"} for v in br_cp.values())
              and found_br == {r: {"open": d["open"], "close": d["close"]} for r, d in sorted(dbl.items(), key=lambda x: vk(x[0]))}
              and not any(c in BRACKETS for r, v in br_bytes.items() for o, c in zip(dbl[r]["open"] + dbl[r]["close"],
                                                                                   v["open"] + v["close"]) if c and o)
              and sorted(dbl, key=vk) == ["Mark.16.8", "Mark.16.9", "Mark.16.20"]
              and dbl["Mark.16.9"]["open"] == [0] and dbl["Mark.16.20"]["close"] == [len(wit["sbl"][(16, 20)]) - 1]
              and passage_span[1] == len(wit["sbl"][PASSAGE_VERSE]) - 1 and G.SBL_BRACKET_VERSES == {(16, 8), (16, 9), (16, 20)}))
    passages = {PASSAGE_VERSE: passage_span}

    formulae, runs, prepd = evaluate(wit, set(diff), set(sbl_absent), passages, ENDING)
    A.append(("skeleton tokenisation equals greek_lib.skeleton(verse).split() in every verse of both witnesses "
              "(so the critical signs and double brackets cannot break a skeleton match)",
              all([x["sk"] for x in prepd[w][1][k]["ws"]] == G.skeleton(wit[w][k]).split()
                  for w in ("rp", "sbl") for k in wit[w])))
    A.append(("no skeleton of either witness carries a critical sign or a double bracket",
              not any(c in NONTEXT for w in ("rp", "sbl") for k in wit[w] for c in prepd[w][1][k]["sk"])))

    # G3: character census of both Greek witnesses, and which signs greek_lib and mark_lib cover
    PUNCT_OK = set(".,;;··!")
    EDITORIAL = set(BRACKETS) | set("[]{}<>〈〉⟨⟩〈〉*†‡÷※⁂")
    gl_src = raw["../../greek_substrate/tools/greek_lib.py"].decode("utf-8")
    ml_src = raw["tools/mark_lib.py"].decode("utf-8")

    def src_mentions(src, c):
        esc = "\\u%04x" % ord(c)
        return [n for n, line in enumerate(src.split("\n"), 1) if c in line or esc in line.lower()]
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
                if c in SIGLA:
                    cls = "sbl_critical_sign_U+2E00-2E05 (mark_lib SIGLA)"
                elif c in BRACKETS:
                    cls = "double_bracket_U+27E6/7 (mark_lib DOUBLE_BRACKETS)"
                elif c in G.g.ELISION:
                    cls = "elision (deleted by skeleton)"
                elif c in EDITORIAL or ("⸆" <= c <= "⹿"):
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
        for u, e in cc.items():
            e["verse_count"] = len(e["verses"])
            if e["class"] in ("sentence punctuation", "elision (deleted by skeleton)") or \
                    e["class"].startswith("sbl_critical_sign"):
                del e["verses"]
            if e["class"] == "OTHER_EDITORIAL_SIGN_OR_BRACKET":
                other_editorial += e["count"]
            ch_ = chr(int(u[2:], 16))
            e["in_mark_lib_SIGLA"] = ch_ in G.SIGLA
            e["in_mark_lib_DOUBLE_BRACKETS"] = ch_ in G.DOUBLE_BRACKETS
            e["greek_lib_source_lines_naming_it"] = (
                src_mentions(gl_src, ch_) if e["class"].startswith(("sbl_critical", "double_bracket", "OTHER_ED"))
                else None)
            e["skeleton_separator"] = unicodedata.category(ch_)[0] in "PSZ"
        census[w] = dict(sorted(cc.items()))
    ctx_ok = all(G.collate(q, wit[w][vk(r)]) == "byte"
                 for w in census for e in census[w].values() for r, q in e.get("contexts", {}).items())
    A.append(("G3: the census contexts collate at tier byte in their witness", ctx_ok))
    sign_rows = {u: {"count": e["count"], "verse_count": e["verse_count"], "in_mark_lib_SIGLA": e["in_mark_lib_SIGLA"],
                     "in_mark_lib_DOUBLE_BRACKETS": e["in_mark_lib_DOUBLE_BRACKETS"],
                     "greek_lib_source_lines_naming_it": e["greek_lib_source_lines_naming_it"]}
                 for u, e in census["sbl"].items() if e["class"].startswith(("sbl_critical", "double_bracket", "OTHER_ED"))}
    sign_rows_rp = {u: e["count"] for u, e in census["rp"].items()
                    if e["class"].startswith(("sbl_critical", "double_bracket", "OTHER_ED"))}
    gl_sigla_lines = sorted({n for c in SIGLA + BRACKETS for n in src_mentions(gl_src, c)})
    g3 = {"measured": {"editorial_signs_sbl": sign_rows, "editorial_signs_rp": sign_rows_rp,
                       "other_editorial_sign_or_bracket_count": other_editorial,
                       "greek_lib_source_lines_naming_any_sign": {str(n): gl_src.split("\n")[n - 1].strip()[:110]
                                                                  for n in gl_sigla_lines},
                       "mark_lib_source_lines_naming_any_sign": len(sorted({n for c in SIGLA + BRACKETS
                                                                            for n in src_mentions(ml_src, c)})),
                       "census": census},
          "statement": ("Every character in the text of both Greek witnesses that is not a letter, a combining mark or "
                        "a space, by class, with its verses and (for non-punctuation) a short context. Editorial signs "
                        "found: SBLGNT U+2E00-U+2E05 (mark_lib SIGLA) and U+27E6/7 (mark_lib DOUBLE_BRACKETS); "
                        "greek_lib_source_lines_naming_it lists the greek_lib lines that name each sign as a literal "
                        "or \\u escape (a range written another way would not be seen). Parentheses, dashes and "
                        "hyphens are 'other punctuation': each is a separator to greek_lib.skeleton and so cannot "
                        "break a word-bounded match. Whether any of them is editorial in function is not decided "
                        "here.")}

    # paragraph marks
    rpp, rpm, wpp, wmid = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"], pm["web_paragraph_starts"], \
        pm["web_paragraph_midverse"]
    ov = sorted(set(rpp) & set(wpp), key=vk)
    paragraph_marks = {
        "gloss": ("edition paragraphing from pmarks_Mark.json: RP pilcrows (removed from Mark_rp.txt) and WEB paragraph "
                  "starts. Evidence, never a driver (E-23). Every ref is WEB = RP."),
        "rp_pilcrow": {"count": len(rpp), "verses": sorted(rpp, key=vk)},
        "rp_pilcrow_midverse": {"count": len(rpm), "verses": sorted(rpm, key=vk), "char_offsets": rpm,
                                "offset_unit": "code points into the RP verse text as staged (see gaps.G6)"},
        "web_paragraph_start": {"count": len(wpp), "verses": sorted(wpp, key=vk)},
        "web_paragraph_midverse": {"count": len(set(wmid)), "entries": len(wmid), "verses": sorted(set(wmid), key=vk),
                                   "repeated": sorted({r for r in wmid if wmid.count(r) > 1}, key=vk)},
        "overlap": {"count": len(ov), "verses": ov},
        "rp_only": {"count": len(set(rpp) - set(wpp)), "verses": sorted(set(rpp) - set(wpp), key=vk)},
        "web_only": {"count": len(set(wpp) - set(rpp)), "verses": sorted(set(wpp) - set(rpp), key=vk)},
        "rp_midverse_on_web_start": sorted((r for r in rpm if r in wpp), key=vk),
        "rp_midverse_on_web_midverse": sorted((r for r in rpm if r in wmid), key=vk),
    }
    A.append(("RP pilcrows 84 at verse start + 2 mid-verse (3:19, 6:6); WEB paragraph starts 255 + 25 mid-verse "
              "entries over 24 verses; overlap 71",
              (len(rpp), len(rpm), len(wpp), len(wmid), len(set(wmid)), len(ov)) == (84, 2, 255, 25, 24, 71)
              and sorted(rpm, key=vk) == ["Mark.3.19", "Mark.6.6"] and pm["tally"]["rp_and_web_agree_on_start"] == 71))
    srpp, swpp, swmid = set(rpp), set(wpp), set(wmid)
    for e in formulae.values():
        e["paragraph_overlay"] = {
            "rp_hits_on_rp_pilcrow": sum(1 for r in e["verses_rp"] if r in srpp),
            "rp_hits_on_rp_midverse_pilcrow_verse": sum(1 for r in e["verses_rp"] if r in rpm),
            "rp_hits_on_web_paragraph_start": sum(1 for r in e["verses_rp"] if r in swpp),
            "rp_hits_on_web_midverse_verse": sum(1 for r in e["verses_rp"] if r in swmid),
            "sbl_hits_on_rp_pilcrow": sum(1 for r in e["verses_sbl"] if r in srpp),
            "sbl_hits_on_web_paragraph_start": sum(1 for r in e["verses_sbl"] if r in swpp)}

    # constants
    csc = {"face": "WEB",
           "face_equals_rp": True,
           "face_equals_sbl": "every verse except 7:16, 9:44, 9:46, 11:26 and 15:28, which SBLGNT does not print",
           "face_basis": ("Romans' citation_sweep.py reads every *_PAIRS key and DEVICE_NO_ONSET from the inventory's "
                          "citation_sweep_constants at run time (lines 49-50 and 322-350, which state 'face WEB, equal "
                          "to RP verse for verse'), and in the onset arm converts a row's opening ref with web_to_greek "
                          "before the membership test (lines 573-575); its claim arms compare named verses with "
                          "<FAMILY>_PAIRS (lines 743-755). So the DEVICE arm compares on the Greek face reached from "
                          "the WEB face. In Mark mark_lib.web_to_greek is offset zero on all 678 verses, so these pairs "
                          "are on the WEB face and equal the RP face verse for verse; the SBLGNT face lacks the 5 "
                          "absent verses (mark_lib.sbl_prints). A consumer still converts through the range-guarded "
                          "function and asks sbl_prints before reading an sbl: pair there."),
           "pairs_taken_from": "the RP (primary) verse lists; any SBLGNT-only hit is listed separately",
           "family_membership_notes": {
               "SILENCE_COMMAND": ("silence_any (the umbrella) excludes φιμώθητι: formulae.phimotheti is measured and "
                                   "kept, and its verses are named in for_fable_end_review"),
               "PASSION_PREDICTION": ("the closed forms δεῖ τὸν υἱὸν τοῦ ἀνθρώπου πολλὰ παθεῖν and the resurrection "
                                      "notice (either form); the handed-over sayings are their own family, "
                                      "SON_OF_MAN_HANDED_OVER"),
               "CITATION": ("γέγραπται in any frame, the ἀνέγνωτε questions and the fulfilment notices; "
                            "formulae.anegnote_any is the control"),
               "IMMEDIACY": ("καὶ εὐθύς and καὶ εὐθέως together, so that the RP/SBLGNT alternation (G7) does not "
                             "turn into SBLGNT-only pairs")},
           "family_members": {f: m for f, _, m in CONST_FAMILIES},
           "family_role": {f: r for f, r, _ in CONST_FAMILIES},
           "family_role_statement": ("onset_candidate / closing_candidate / evidence is this lane's label for the "
                                     "writer's hypotheses (a refrain CLOSES a unit), not a ruling; Romans' "
                                     "DEVICE_FAMILIES rule (citation_sweep lines 337-338) makes every *_PAIRS key that "
                                     "is not an _SBL_ONLY_PAIRS or _PA_PAIRS companion a family")}
    absent_refs = {ref(k) for k in sbl_absent}
    end_refs = {ref(k) for k in ENDING}
    zone_hits, end_hits = {}, {}
    for fam, _, members in CONST_FAMILIES:
        a = sorted({r for m in members for r in formulae[m]["verses_rp"]}, key=vk)
        b = sorted({r for m in members for r in formulae[m]["verses_sbl"]} - set(a), key=vk)
        csc[fam + "_PAIRS"] = [list(vk(r)) for r in a]
        csc[fam + "_SBL_ONLY_PAIRS"] = [list(vk(r)) for r in b]
        zone_hits[fam] = [list(vk(r)) for r in a if r in absent_refs]
        end_hits[fam] = {"ending_16_9_20_rp": [list(vk(r)) for r in a if r in end_refs],
                         "sbl_16_8_passage": sorted({x["quote"] for m in members for x in
                                                     formulae[m]["in_ending"]["sbl_bracketed_passage_hits"].get(ref(PASSAGE_VERSE), [])})}
    csc["sbl_absent_hits"] = zone_hits
    csc["sbl_absent_hits_statement"] = ("each family's RP pairs that fall in a verse SBLGNT does not print (7:16, 9:44, "
                                        "9:46, 11:26, 15:28). Not a *_PAIRS key, so no inherited suffix filter reads it "
                                        "as a family.")
    csc["ending_hits"] = end_hits
    csc["ending_hits_statement"] = ("each family's RP pairs inside 16:9-20 (all three witnesses print 16:9-20 under the "
                                    "same numbers; SBLGNT brackets it), and the forms SBLGNT prints inside the "
                                    "double-bracketed passage of its 16:8. A 16:8 pair in an _SBL_ONLY_PAIRS list that "
                                    "comes from that passage alone is named here. Not a *_PAIRS key.")
    csc["DEVICE_NO_ONSET"] = []
    csc["DEVICE_NO_ONSET_statement"] = (
        "empty: no Mark ruling restricts onsets at any device. Romans', John's and 1 Corinthians' DEVICE_NO_ONSET were "
        "also empty and Ezekiel's came from that book's own ruling; none carries over. These constants record facts "
        "only (which verses carry which form), never an onset rule.")
    cae = {}
    for fam, _, members in CONST_FAMILIES:
        rp_set = {tuple(p) for p in csc[fam + "_PAIRS"]}
        trig = WEB_TRIGGERS.get(fam, [])
        wv = sorted({k for k, t in webf.items() for kw in trig if kw in t})
        cae[fam] = {"rp_pairs": len(rp_set), "sbl_only_pairs": len(csc[fam + "_SBL_ONLY_PAIRS"]),
                    "rp_sbl_disagreements": sorted({d["verse"] for m in members
                                                    for d in formulae[m]["witness_disagreements"]}, key=vk),
                    "sbl_absent_pairs": [ref(tuple(p)) for p in zone_hits[fam]],
                    "web_triggers": trig, "web_trigger_verses": len(wv),
                    "web_trigger_verses_not_in_pairs": [ref(k) for k in wv if k not in rp_set],
                    "pairs_without_web_trigger": [ref(k) for k in sorted(rp_set) if trig and k not in set(wv)]}
        cae[fam]["closed_formula_clean"] = (not cae[fam]["rp_sbl_disagreements"] and not cae[fam]["sbl_only_pairs"]
                                            and not cae[fam]["sbl_absent_pairs"] and bool(rp_set)
                                            and bool(trig) and not cae[fam]["web_trigger_verses_not_in_pairs"]
                                            and not cae[fam]["pairs_without_web_trigger"])
        cae[fam]["greek_only_clean"] = (not cae[fam]["rp_sbl_disagreements"] and not cae[fam]["sbl_only_pairs"]
                                        and not cae[fam]["sbl_absent_pairs"] and bool(rp_set))
    csc["claim_arm_evidence"] = cae
    csc["claim_arm_candidates_measured_clean"] = [f for f, v in cae.items() if v["closed_formula_clean"]]
    csc["claim_arm_candidates_greek_only_clean"] = [f for f, v in cae.items() if v["greek_only_clean"]]
    csc["claim_arm_statement"] = (
        "Romans' DEVICE_CLAIM_RX (citation_sweep lines 388-416) arms a family only where its closed Greek formula's "
        "verses in RP and in SBLGNT are exactly its pairs, RP and SBLGNT do not disagree, no pair falls in an SBLGNT "
        "absence, and its WEB trigger verses equal its pairs. closed_formula_clean applies exactly those tests here, "
        "per family; greek_only_clean drops the WEB-trigger tests (the Romans arms are keyed on Greek, never on an "
        "English word). The port lane decides; this lane measures.")
    rc = lambda n: "%d RP / %d SBLGNT" % (formulae[n]["count_rp"], formulae[n]["count_sbl"])
    csc["consumer_keys_absent_in_mark"] = {
        "Romans DEVICE_CLAIM_RX families": {
            "ME_GENOITO": "μὴ γένοιτο %s" % rc("rom_me_genoito"), "APOSTROPHE": "ὦ ἄνθρωπε %s" % rc("rom_o_anthrope"),
            "APPEAL": "παρακαλῶ οὖν/δὲ ὑμᾶς %s" % rc("rom_parakalo_hymas"),
            "OU_MONON_DE": "οὐ μόνον δέ %s" % rc("rom_ou_monon_de"),
            "PRESCRIPT": "Παῦλος δοῦλος %s" % rc("rom_paulos_doulos"),
            "COMMENDATION": "συνίστημι %s" % rc("rom_synistemi"),
            "GRACE_BENEDICTION": "ἡ χάρις τοῦ κυρίου %s" % rc("rom_grace_benediction"),
            "PEACE_BENEDICTION": "θεὸς τῆς εἰρήνης %s" % rc("rom_peace_benediction"),
            "note": ("a port that keeps Romans' DEVICE_CLAIM_RX unchanged arms families with no Mark pairs (and "
                     "citation_sweep line 340 would raise KeyError on their absent _PAIRS keys)")},
        "DOUBLE_AMEN_PAIRS": "absent: ἀμὴν ἀμήν %s in Mark" % rc("amen_amen"),
        "<FAMILY>_PA_PAIRS": "absent: Mark has no PA; Romans' reader tolerates the absence (line 349)",
        "doxology_hits": "absent: Mark has no doxology zone; sbl_absent_hits and ending_hits take its place",
        "note": ("Romans' ZONE handling is 14:24-26; a port re-points it to mark_lib.SBL_ABSENT (5 verses). Some Mark "
                 "_SBL_ONLY_PAIRS sets are not empty (claim_arm_evidence.sbl_only_pairs), so any test that asserts "
                 "them must read them from this file.")}
    A.append(("citation_sweep constants equal the union of their families' RP verse lists; SBL-only lists are "
              "disjoint from them and hold only verses SBLGNT prints; DEVICE_NO_ONSET is empty; no extra key ends in "
              "_PAIRS",
              all(csc[f + "_PAIRS"] == [list(vk(r)) for r in sorted({r for m in ms for r in formulae[m]["verses_rp"]},
                                                                     key=vk)]
                  and not ({tuple(p) for p in csc[f + "_PAIRS"]} & {tuple(p) for p in csc[f + "_SBL_ONLY_PAIRS"]})
                  and all(tuple(p) in wit["sbl"] for p in csc[f + "_SBL_ONLY_PAIRS"])
                  for f, _, ms in CONST_FAMILIES) and csc["DEVICE_NO_ONSET"] == []
              and sorted(k[:-6] for k in csc if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"))
              == sorted(f for f, _, _ in CONST_FAMILIES)))

    # reading candidates
    web_quotes = []
    cands = []
    for fam, label, vs, members, kws in CANDIDATES:
        listed = ["Mark." + v for v in vs]
        hit_union = sorted({r for m in members for w in ("rp", "sbl") for r in formulae[m]["verses_" + w]}, key=vk)
        for r, off in [(x, False) for x in listed] + [(x, True) for x in hit_union if x not in listed]:
            hr = [m for m in members if r in formulae[m]["verses_rp"]]
            hs = [m for m in members if r in formulae[m]["verses_sbl"]]
            in_psg = [m for m in hs if formulae[m]["in_ending"]["sbl_bracketed_passage_hits"].get(r)]
            cls = ("present_both_witnesses" if hr and hs else
                   "present_rp_only_sbl_absent" if hr and vk(r) in sbl_absent else
                   "present_rp_only" if hr else
                   "present_sbl_only_in_bracketed_passage" if hs and in_psg == hs else
                   "present_sbl_only" if hs else
                   "absent_rp_sbl_absent" if vk(r) in sbl_absent else "absent_both_witnesses")
            sl, kw = web_slice(web[vk(r)], kws)
            web_quotes.append((vk(r), sl))
            cands.append({"family": fam, "candidate": label, "verse": r, "on_orchestrator_list": not off,
                          "class": cls, "formulae_hit_rp": hr, "formulae_hit_sbl": hs,
                          "positions_rp": {m: formulae[m]["positions_rp"][r] for m in hr},
                          "quote_rp": formulae[hr[0]]["quotes_rp"][r] if hr else None,
                          "quote_sbl": formulae[hs[0]]["quotes_sbl"][r] if hs else None,
                          "in_sbl_absent_zone": vk(r) in sbl_absent, "in_ending_16_9_20": vk(r) in ENDING,
                          "rp_pilcrow": r in srpp, "web_paragraph_start": r in swpp,
                          "rp_sbl_wording_differs": r in set(diff),
                          "web_evidence": sl, "web_keyword": kw})
    A.append(("every listed reading candidate is classified, and every off-list family hit is classified",
              all(any(c["verse"] == "Mark." + v and c["family"] == f for c in cands)
                  for f, _, vs, _, _ in CANDIDATES for v in vs)))

    # structure candidates overlay (not counted as structures)
    rng = {n: set(G.expand_ref_token(t)) for n, t in STRUCTURE_RANGES}
    structure = {"statement": ("the journey section and the intercalations are structure candidates for the strategy "
                               "lane, as conventionally bounded in the brief; nothing here counts them. Each family's "
                               "RP pairs are laid against each range."),
                 "ranges": {n: {"token": t, "verses": len(rng[n])} for n, t in STRUCTURE_RANGES},
                 "family_rp_pairs_in_range": {f: {n: [ref(tuple(p)) for p in csc[f + "_PAIRS"] if tuple(p) in rng[n]]
                                                  for n, _ in STRUCTURE_RANGES} for f, _, _ in CONST_FAMILIES}}

    # G4: the ending; G5: the absences; G6: mid-verse pilcrows; G7: witness-difference families
    g4 = {"measured": {
        "offset_unit": ("code points: pmarks sbl_double_brackets index the SBLGNT verse text as a Python str; each "
                        "offset names a bracket there, and the UTF-8 byte reading names none (asserted)"),
        "sites": dbl, "bracket_at_code_point_offset": br_cp, "char_at_utf8_byte_offset": br_bytes,
        "passage_16_8": {"open": passage_span[0], "close": passage_span[1],
                         "sbl_16_8_length": len(wit["sbl"][PASSAGE_VERSE]),
                         "own_words_skeleton_word_count": len(G.skeleton(wit["sbl"][PASSAGE_VERSE][:passage_span[0]]).split()),
                         "passage_skeleton_word_count": len(G.skeleton(wit["sbl"][PASSAGE_VERSE][passage_span[0]:]).split()),
                         "rp_16_8_skeleton_equals_sbl_own_words_skeleton":
                             G.skeleton(wit["rp"][PASSAGE_VERSE]) == G.skeleton(wit["sbl"][PASSAGE_VERSE][:passage_span[0]])},
        "hits_16_9_20": {n: e["in_ending"]["ending_range"] for n, e in formulae.items()
                         if e["in_ending"]["ending_range"]["rp"] or e["in_ending"]["ending_range"]["sbl"]},
        "hits_in_sbl_16_8_passage": {n: e["in_ending"]["sbl_bracketed_passage_hits"][ref(PASSAGE_VERSE)]
                                     for n, e in formulae.items()
                                     if e["in_ending"]["sbl_bracketed_passage_hits"].get(ref(PASSAGE_VERSE))},
        "hits_in_16_8_own_words": {n: e["in_ending"]["own_words_of_passage_verse"][ref(PASSAGE_VERSE)]
                                   for n, e in formulae.items()
                                   if any(e["in_ending"]["own_words_of_passage_verse"][ref(PASSAGE_VERSE)].values())},
        "crossing_hits": [x for e in formulae.values() for x in e["in_ending"]["crossing_the_passage_edge"]]},
        "statement": ("16:9-20: each formula's verses inside 16:9-20, per witness (RP prints them unbracketed; SBLGNT "
                      "prints them between a bracket opening at the head of 16:9 and one closing at the end of 16:20; "
                      "WEB prints them with footnotes at 16:8 and 16:9). The 16:8 passage: an SBLGNT hit at 16:8 is "
                      "attributed to the passage when its whole span lies between the open and close offsets, to "
                      "16:8's own words when it ends before the open offset, and is listed as crossing otherwise; "
                      "each hit is counted once. A verse list still names 16:8 if SBLGNT's 16:8 carries the form "
                      "anywhere; a disagreement caused by passage hits alone says so. RP prints no such passage. "
                      "The text counted is Mark_rp.txt and Mark_sbl.txt as staged. Nothing is judged.")}
    g5 = {"measured": {n: {"rp": e["in_zones"]["absent_in_sbl"]["rp"]} for n, e in formulae.items()
                       if e["in_zones"]["absent_in_sbl"]["rp"]},
          "zone_verses": [ref(k) for k in sbl_absent],
          "rp_zone_text_sha256": hashlib.sha256("\n".join(wit["rp"][k] for k in sbl_absent).encode("utf-8")).hexdigest(),
          "statement": ("the formula hits inside the 5 verses SBLGNT does not print, RP (the text counted: Mark_rp.txt "
                        "at those refs, which WEB also prints). An SBLGNT zero there is absence, never disagreement; no "
                        "hit there is a witness_disagreement (asserted).")}
    g6_rows = g6_split(rpm, wit["rp"], runs)
    g6_units = {}
    for r, off in sorted(rpm.items(), key=lambda x: vk(x[0])):
        t = wit["rp"][vk(r)]
        b = t.encode("utf-8")
        try:
            pre = b[:off].decode("utf-8")
            byte_reading = {"char_boundary": True, "lands_at_code_point": len(pre), "char_there": t[len(pre)],
                            "lands_at_word_start": len(pre) == 0 or not _is_word(t[len(pre) - 1])}
        except UnicodeDecodeError:
            byte_reading = {"char_boundary": False}
        g6_units[r] = {"offset": off, "code_point_reading": {"preceding_two": t[off - 2:off], "char_there": t[off],
                                                             "lands_at_word_start": not _is_word(t[off - 1])
                                                             and _is_word(t[off])},
                       "utf8_byte_reading": byte_reading}
    A.append(("G6: each mid-verse pilcrow offset, read as code points, lands at a word start after a stop and a space",
              all(u["code_point_reading"]["lands_at_word_start"] and u["code_point_reading"]["preceding_two"][0] in STOPS
                  for u in g6_units.values())))
    g6 = {"measured": {"offset_units": g6_units, "hits": g6_rows},
          "statement": ("pmarks_Mark.json rp_paragraph_midverse records each pilcrow's character offset in the RP body "
                        "before pilcrow removal. Read as code points into the staged RP verse it lands at a word start "
                        "after a stop (asserted); the UTF-8 byte reading is reported beside it. Every RP hit in those "
                        "verses is listed with its code-point offset, split at the pilcrow, so a consumer can tell a "
                        "mid-verse onset from a verse-start one.")}
    g7_rows, g7_quotes = {}, []
    for name, members in G7_CLASSES + [(f, m) for f, _, m in CONST_FAMILIES]:
        row, qs = g7_class(members, wit, prepd, runs, set(sbl_absent), passages)
        g7_rows[name] = row
        g7_quotes += qs
    A.append(("G7: every alignment quote collates at tier byte in its witness",
              all(G.collate(q, wit[w][k]) == "byte" for w, k, q in g7_quotes)))
    A.append(("G7: in every class, the occurrences classified equal the RP and SBLGNT hit occurrences of its members "
              "(deduplicated by start word)",
              all(row["occurrence_counts"]["same_form"] * 2 + row["occurrence_counts"]["alternation_same_slot"] * 2
                  + row["occurrence_counts"]["rp_only_no_counterpart"] + row["occurrence_counts"]["rp_hit_sbl_absent"]
                  + row["occurrence_counts"]["sbl_only_no_counterpart"]
                  + row["occurrence_counts"]["sbl_only_in_bracketed_passage"]
                  == sum(len({h[0] for m in row["members"] for h in runs[m][w]["hits"].get(r, [])})
                         for w in ("rp", "sbl") for r in {r for m in row["members"] for r in runs[m][w]["verses"]})
                  for row in g7_rows.values())))
    g7 = {"measured": g7_rows,
          "statement": ("for each class (the named G7 classes and every citation_sweep family): the RP and SBLGNT "
                        "skeleton token lists of each verse are aligned with difflib.SequenceMatcher (autojunk off). "
                        "An RP hit whose first word lies in an equal block is matched to an SBLGNT hit of the class "
                        "starting at the aligned word; in a replace block, to one starting anywhere in the replaced "
                        "SBLGNT span. Matched with the same skeleton words: same_form; with different words: "
                        "alternation_same_slot (a lexical alternation). Unmatched: a hit with no counterpart. SBLGNT "
                        "hits inside its 16:8 passage and RP hits in an SBLGNT absence are kept apart. Counts are "
                        "occurrences; member_verse_counts_rp_sbl gives the verse counts. Every count is relative to the class's "
                        "patterns: a form outside them at the same slot is counted as no counterpart.")}

    # formula-level checks
    bound_ok, quote_ok, dis_ok, sign_ok, zone_ok, end_ok, exist_ok, count_ok = (True,) * 8
    for n, e in formulae.items():
        for w in ("rp", "sbl"):
            count_ok &= e["count_" + w] == len(e["verses_" + w])
            for r in e["verses_" + w]:
                k = vk(r)
                exist_ok &= k in wit[w]
                bound_ok &= all(bounded_in_alt(a, prepd[w][1][k]["sk"]) for a in runs[n][w]["matched"][r])
                quote_ok &= G.collate(e["quotes_" + w][r], wit[w][k]) == "byte"
            zone_ok &= e["in_zones"]["absent_in_sbl"][w] == [r for r in e["verses_" + w] if vk(r) in sbl_absent]
            end_ok &= e["in_ending"]["ending_range"][w] == [r for r in e["verses_" + w] if vk(r) in ENDING]
        zone_ok &= e["in_zones"]["absent_in_sbl"]["sbl"] == []
        for r, xs in e["in_ending"]["sbl_bracketed_passage_hits"].items():
            for x in xs:
                quote_ok &= G.collate(x["quote"], wit["sbl"][vk(r)]) == "byte"
            hl = runs[n]["sbl"]["hits"].get(r, [])
            ins, own, cr = passage_split(hl, passages[vk(r)])
            end_ok &= len(ins) + len(own) + len(cr) == len(hl) and len(ins) == len(xs)
            end_ok &= e["in_ending"]["own_words_of_passage_verse"][r]["sbl"] == bool(own)
        dis_ok &= [d["verse"] for d in e["witness_disagreements"]] == sorted(
            (set(e["verses_rp"]) ^ set(e["verses_sbl"])) - absent_refs, key=vk)
        for s in e.get("sbl_hits_with_a_critical_sign_inside", []):
            sign_ok &= s["verse"] in e["verses_sbl"] and any(c in NONTEXT for c in s["quote"])
        count_ok &= e["occurrences_rp"] >= e["count_rp"] and e["occurrences_sbl"] >= e["count_sbl"]
    for c in cands:
        for w in ("rp", "sbl"):
            q = c["quote_" + w]
            if q is not None:
                quote_ok &= G.collate(q, wit[w][vk(c["verse"])]) == "byte"
    for rows in g6_rows.values():
        for x in rows["after_pilcrow"] + rows["before_pilcrow"]:
            pass
    for r, rows in g6_rows.items():
        for x in rows["after_pilcrow"] + rows["before_pilcrow"]:
            quote_ok &= G.collate(x["quote"], wit["rp"][vk(r)]) == "byte"
    for f, _, _ in CONST_FAMILIES:
        exist_ok &= all(tuple(p) in wit["rp"] for p in csc[f + "_PAIRS"])
        exist_ok &= all(tuple(p) in wit["sbl"] for p in csc[f + "_SBL_ONLY_PAIRS"])
    for key in ("rp_pilcrow", "rp_pilcrow_midverse", "overlap", "rp_only"):
        exist_ok &= all(vk(r) in wit["rp"] for r in paragraph_marks[key]["verses"])
    for key in ("web_paragraph_start", "web_only", "web_paragraph_midverse"):
        exist_ok &= all(vk(r) in web for r in paragraph_marks[key]["verses"])
    for key, v in paragraph_marks.items():
        if isinstance(v, dict) and "count" in v and "verses" in v:
            count_ok &= v["count"] == len(v["verses"])
    exist_ok &= all(vk(c["verse"]) in web for c in cands)
    web_ok = all(q and q in wtext and G.web_quote_found(q, [webf[k]]) for k, q in web_quotes)
    A.append(("every verse listed exists in the witness it is listed for (no SBLGNT list holds an SBL_ABSENT verse)",
              exist_ok))
    A.append(("every count equals the length of its verse list", count_ok))
    A.append(("every hit of every pattern is found word-bounded (greek_lib.bounded_find) in its witness's skeleton",
              bound_ok))
    A.append(("every Greek quotation is found by mark_lib.collate at tier byte in its witness", quote_ok))
    A.append(("every WEB quotation is found byte-exact in Mark_web_clean.txt and by mark_lib.web_quote_found over "
              "load_web_clean() for its verse (WJ_SPACE_VERSES = %s: the staged text is the one quoted)"
              % sorted(G.WJ_SPACE_VERSES), web_ok))
    A.append(("every formula's witness_disagreements equal the symmetric difference of its RP and SBLGNT lists, less "
              "the sbl_absent verses", dis_ok))
    A.append(("every SBLGNT hit whose span carries a critical sign or double bracket is still found by the skeleton "
              "match", sign_ok))
    A.append(("every in_zones list is the formula's hits inside the 5 absent verses; every SBLGNT zone list is empty",
              zone_ok))
    A.append(("every in_ending list is the formula's hits inside 16:9-20; every SBLGNT 16:8 hit is attributed exactly "
              "once (passage, own words or crossing)", end_ok))

    sel = selftest()
    A.append(("selftest: %d of %d synthetic checks pass" % (sum(1 for _, ok in sel if ok), len(sel)),
              all(ok for _, ok in sel)))

    sign_hits = sorted({(s["verse"], n, s["found_if_signs_were_not_separators"]) for n, e in formulae.items()
                        for s in e.get("sbl_hits_with_a_critical_sign_inside", [])})
    totals = {"verses": {"rp": len(wit["rp"]), "sbl": len(wit["sbl"]), "web": len(web)}, "chapters": len(pc["rp"]),
              "verses_per_chapter": pc,
              "count_differs_from_last_verse_number": count_vs_last,
              "rp_sbl_differing_verses": len(diff),
              "zones": {"absent_in_sbl": {"count": len(sbl_absent), "verses": [ref(k) for k in sbl_absent]}},
              "double_bracket_sites": {"sites": dbl, "offset_unit": "code points (gaps.G4)"},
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

    gaps = {"G3": g3, "G4": g4, "G5": g5, "G6": g6, "G7": g7}
    xw = crosswalk(formulae)
    fable = fable_items(formulae, csc, g7_rows)
    out = {
        "book": BOOK,
        "produced_by": PRODUCED_BY,
        "witness": {"primary": "rp (Robinson-Pierpont Byzantine Textform, Mark_rp.txt)",
                    "secondary": "sbl (SBLGNT, Mark_sbl.txt, critical signs and double brackets kept inline)",
                    "english_face": "web (World English Bible, Mark_web_clean.txt)", "ruling": "OW-31"},
        "numbering": {"statement": ("offset zero, NOT identity (web_greek_offset_map.json: identity_throughout false, "
                                    "ref_offset_zero_throughout true). A WEB ref is the RP ref in all 678 verses, and "
                                    "the SBLGNT ref wherever SBLGNT prints the verse (673). No dual is written. The "
                                    "ending is a witness matter, not a numbering one: all three witnesses number "
                                    "16:9-20 alike."),
                      "zones": [{"ref": z["ref"], "kind": z["kind"], "offset": z["offset"],
                                 "name": "verse absent in SBLGNT (WEB and RP print it)"}
                                for z in sorted(omap["zones"], key=lambda z: vk(z["ref"]))]},
        "numbering_face": "WEB",
        "numbering_face_obligation_on_consumers": (
            "every ref here is on the WEB face. The WEB face equals the RP face in every verse (678); in every chapter "
            "the verse count equals the last verse number on both. The SBLGNT face parts from it at 7:16, 9:44, 9:46, "
            "11:26 and 15:28, which SBLGNT does not print (its chapters 7, 9, 11 and 15 have fewer verses than their "
            "last verse number): ask mark_lib.sbl_prints before reading an sbl: pair there. Convert through the "
            "range-guarded mark_lib functions; never by arithmetic."),
        "method": ("skeleton match (greek_lib.skeleton through mark_lib) of skeleton-Greek word sequences on word "
                   "boundaries, re-checked with greek_lib.bounded_find; counts are of verses containing a form, per "
                   "witness; RP and SBLGNT measured separately and every disagreement reported; substring counts "
                   "reported beside the word-bounded counts; occurrences kept with character spans for G4, G6 and G7"),
        "inputs": inputs,
        "web_format": {"verse_lines": vlines, "verses": len(web), "continuation_lines": cont_lines,
                       "empty_marker_lines": 0,
                       "note": "continuation lines (mid-verse `¶ ` and poetry `|q1`/`|q2`) fold into their verse"},
        "totals": totals,
        "position_census": position_census,
        "formulae": formulae,
        "paragraph_marks": paragraph_marks,
        "citation_sweep_constants": csc,
        "reading_candidates": cands,
        "structure_candidates_overlay": structure,
        "how_these_are_used": HOW,
        "romans_key_crosswalk": xw,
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
    "A refrain CLOSES a unit, and a seam is assessed from BOTH sides: a closing_candidate family (the silence command, "
    "the hearing refrain) is tested as the last verse of a unit, never as an opening.",
    "Hypothesis to test, not a finding: καὶ εὐθύς / καὶ εὐθέως at a sentence start may open a scene; test whether it "
    "instead links two steps inside one scene. Compare the class, never one form: RP and SBLGNT alternate the adverb "
    "at the same slot (gaps.G7).",
    "Hypothesis to test: a passion prediction (PASSION_PREDICTION) may open a teaching sub-unit; test it from both "
    "sides, and against structure_candidates_overlay, which the strategy lane owns.",
    "An amen saying marks a solemn pronouncement inside discourse; it is evidence of internal emphasis more often than "
    "of a seam. Test before using it as an onset.",
    "A citation formula introduces a quotation inside a scene; its verse is evidence for where a quotation begins, and "
    "only rarely for where a unit begins. The quotation's end matters as much as its start.",
    "Time and way notices (ἐν ἐκείναις ταῖς ἡμέραις, ὀψίας γενομένης, πρωΐ, ἐν τῇ ὁδῷ) set a scene; test them as onset "
    "evidence, and check whether the notice continues the previous scene.",
    "Edition paragraphing (RP pilcrows, WEB starts) is evidence, never a driver; paragraph_overlay shows how each "
    "formula's hits fall against both. Two RP pilcrows stand mid-verse (3:19, 6:6); gaps.G6 splits their hits.",
    "Where RP and SBLGNT disagree on a hit, quote RP (primary) and disclose the SBLGNT reading; never prefer one.",
    "A verse SBLGNT does not print (7:16, 9:44, 9:46, 11:26, 15:28): quote RP and disclose the absence; an SBLGNT zero "
    "there is absence, not disagreement.",
    "16:9-20 is a disclosed unit for the strategy lane; the passage SBLGNT prints inside its 16:8 is disclosure "
    "metadata of 16:8, and no hit inside it is RP evidence. This inventory judges no reading.",
    "Families tried with a count of 0 stay listed so that a later sweep does not try them again.",
    "A consumer reads citation_sweep_constants on the WEB face through mark_lib's range-guarded functions.",
]


def crosswalk(f):
    c = lambda n: "%d RP / %d SBLGNT in Mark" % (f[n]["count_rp"], f[n]["count_sbl"])
    top = {
        "book": ["book", "same"], "produced_by": ["produced_by", "same shape; Mark lane identity"],
        "witness": ["witness", "same witnesses (OW-31)"],
        "numbering": ["numbering", "5 Mark zones, all absent_in_sbl, replace Romans' 4 (3 absent_in_sbl and the "
                                   "16:25 web_empty_marker)"],
        "numbering_face": ["numbering_face", "WEB, as in Romans"],
        "numbering_face_obligation_on_consumers": ["numbering_face_obligation_on_consumers", "Mark faces"],
        "method": ["method", "same method; occurrences kept with spans"], "inputs": ["inputs", "Mark inputs"],
        "web_format": ["web_format", "no empty marker line in Mark"],
        "totals": ["totals", "web_empty_marker dropped (none in Mark); zones, double_bracket_sites and "
                             "count_differs_from_last_verse_number added"],
        "position_census": ["position_census", "same"],
        "formulae": ["formulae", "Mark formula set; in_doxology and sbl_absent_hits replaced by in_zones and in_ending; "
                                 "occurrences_rp/sbl added"],
        "paragraph_marks": ["paragraph_marks", "the *_without_m_8_37 keys dropped (a Romans file fact); mid-verse "
                                               "lists carry Mark's 2 RP and 25 WEB entries"],
        "citation_sweep_constants": ["citation_sweep_constants", "Mark families; doxology_hits replaced by "
                                                                 "sbl_absent_hits and ending_hits; "
                                                                 "consumer_keys_absent_in_rom by "
                                                                 "consumer_keys_absent_in_mark"],
        "reading_candidates": ["reading_candidates", "Mark candidates"],
        "how_these_are_used": ["how_these_are_used", "Mark rules and hypotheses"],
        "john_key_crosswalk": ["romans_key_crosswalk", "the predecessor crosswalk, one book on"],
        "for_fable_end_review": ["for_fable_end_review", "Mark items"],
        "gaps": ["gaps", "Romans G3 (census) kept and extended to sign coverage; Romans G4 (16:25 marker), G5 (\\m at "
                         "8:37) and G6 (doxology hits) have no Mark instance -> Mark G4 (ending), G5 (absences), G6 "
                         "(mid-verse pilcrows), G7 (witness-difference families)"],
        "logic_changes": ["logic_changes", "Mark changes from Romans"],
        "attribution": ["attribution", "same"], "self_assertions": ["self_assertions", "Mark assertions"],
    }
    fam = {
        "diatribe_question": [None, "τί οὖν ἐροῦμεν %s" % c("rom_ti_oun_eroumen")],
        "diatribe_question_control": [None, "as diatribe_question"],
        "diatribe_objector": [None, "ἐρεῖς οὖν %s" % c("rom_ereis_oun")],
        "diatribe_answer": [None, "μὴ γένοιτο %s" % c("rom_me_genoito")],
        "apostrophe": [None, "ὦ ἄνθρωπε %s" % c("rom_o_anthrope")], "apostrophe_control": [None, "as apostrophe"],
        "epistolary_frame": [None, "Παῦλος δοῦλος %s; χάρις ὑμῖν καὶ εἰρήνη %s; (πρῶτον μὲν) εὐχαριστῶ %s"
                             % (c("rom_paulos_doulos"), c("rom_charis_hymin"), c("rom_proton_men_eucharisto"))],
        "epistolary_frame_control": [None, "as epistolary_frame"],
        "disclosure": [None, "οὐ θέλω ὑμᾶς ἀγνοεῖν %s" % c("rom_ou_thelo_agnoein")],
        "appeal": [None, "παρακαλῶ οὖν/δὲ ὑμᾶς %s" % c("rom_parakalo_hymas")],
        "appeal_control": [None, "as appeal"],
        "travel_notice": [None, "ἐλθεῖν πρὸς ὑμᾶς / Σπανίαν / πορεύομαι %s" % c("rom_travel")],
        "commendation": [None, "συνίστημι %s" % c("rom_synistemi")],
        "greeting": [None, "ἀσπάζ- greeting forms %s" % c("rom_greeting")],
        "benediction": [None, "ἡ χάρις τοῦ κυρίου %s" % c("rom_grace_benediction")],
        "benediction_control": [None, "θεὸς τῆς εἰρήνης %s" % c("rom_peace_benediction")],
        "citation": ["citation", "Mark's family: γέγραπται with καθὼς / ὡς / πῶς / ὅτι / οὐ, the ἀνέγνωτε questions, "
                                 "the fulfilment notices; Romans-only forms (καθάπερ γέγραπται, γέγραπται γάρ, λέγει ἡ "
                                 "γραφή, λέγει κύριος) %s" % c("rom_citation_forms")],
        "citation_control": ["citation_control", "γέγραπται any is a family member in Mark; ἀνέγνωτε and Ἠσαΐας are "
                                                 "Mark's controls"],
        "inferential": [None, "ἄρα οὖν / διὰ τοῦτο %s, not a Mark family" % c("rom_ara_oun_dia_touto")],
        "transition": [None, "νυνὶ δέ %s; οὐ μόνον δέ %s" % (c("rom_nyni_de"), c("rom_ou_monon_de"))],
        "transition_control": ["sequence", "Mark's narrative turns are the sequence family (καὶ πάλιν, καὶ ἐγένετο) "
                                           "and the immediacy family"],
        "vocative": [None, "the form ἀδελφοί %s, not a Mark family" % c("rom_adelphoi")],
        "doxology_amen": ["amen_control", "single ἀμήν %s: in Mark it stands in the amen sayings (amen_saying), at "
                                          "RP 16:20 and inside SBLGNT's 16:8 passage" % c("amen_any")],
        "doxology": [None, "ᾧ / αὐτῷ ἡ δόξα, εὐλογητὸς εἰς τοὺς αἰῶνας %s" % c("rom_doxology")],
        "doxology_control": [None, "εἰς τοὺς αἰῶνας %s" % c("rom_eis_tous_aionas")],
        "john_control": [None, "Romans' John controls are not re-run; the double amen is: %s" % c("amen_amen")],
        "cor_control": [None, "περὶ δέ %s (any position)" % c("rom_peri_de")],
    }
    keys = {
        "DIATRIBE_QUESTION_PAIRS": None, "DIATRIBE_OBJECTOR_PAIRS": None, "ME_GENOITO_PAIRS": None,
        "APOSTROPHE_PAIRS": None, "APPEAL_PAIRS": None, "DISCLOSURE_PAIRS": None, "VOCATIVE_PAIRS": None,
        "CITATION_PAIRS": "CITATION_PAIRS", "INFERENTIAL_PAIRS": None, "NYNI_DE_PAIRS": None,
        "OU_MONON_DE_PAIRS": None, "PRESCRIPT_PAIRS": None, "THANKSGIVING_PAIRS": None, "TRAVEL_PAIRS": None,
        "COMMENDATION_PAIRS": None, "GREETING_PAIRS": None, "GRACE_BENEDICTION_PAIRS": None,
        "PEACE_BENEDICTION_PAIRS": None, "DOXOLOGY_PAIRS": None, "DOXOLOGY_AMEN_PAIRS": None,
        "<FAMILY>_SBL_ONLY_PAIRS": "<FAMILY>_SBL_ONLY_PAIRS (the companion of each Mark family)",
        "face / face_equals_rp / face_equals_sbl / face_basis / pairs_taken_from": "same keys, Mark faces",
        "family_membership_notes / family_members / family_role / family_role_statement": "same keys, Mark families",
        "doxology_hits / doxology_hits_statement": "sbl_absent_hits and ending_hits (with statements)",
        "DEVICE_NO_ONSET / DEVICE_NO_ONSET_statement": "same keys; empty",
        "claim_arm_evidence / claim_arm_candidates_measured_clean / claim_arm_statement":
            "same keys, plus claim_arm_candidates_greek_only_clean",
        "consumer_keys_absent_in_rom": "consumer_keys_absent_in_mark",
    }
    return {"source": "Rom/rom_device_inventory.json sha256 %s (read through a script; 22 top-level keys, 80 formulae, "
                      "57 citation_sweep_constants keys)" % ROM_INVENTORY_SHA,
            "top_level": top, "formula_families": fam, "citation_sweep_constants": keys,
            "statement": ("each Romans key maps to the Mark key that replaces it, or null with the measurement that "
                          "shows the Romans device has no Mark counterpart. Romans' 20 families have one Mark "
                          "counterpart key (CITATION_PAIRS); the diatribe, epistolary frame and doxology families "
                          "have none.")}


def fable_items(f, csc, g7):
    c = lambda n: "%d RP / %d SBLGNT" % (f[n]["count_rp"], f[n]["count_sbl"])
    return [
        {"item": ("Mark IMMEDIACY class: whether RP εὐθέως and SBLGNT εὐθύς at the same slot are one device for "
                  "onset purposes, as IMMEDIACY_PAIRS treats them"),
         "measurement": ("εὐθύς %s; εὐθέως %s; aligned alternations %s; occurrence classes %s"
                         % (c("euthys_any"), c("eutheos_any"), g7["IMMEDIACY_WORD"]["alternation_pairs"],
                            g7["IMMEDIACY_WORD"]["occurrence_counts"]))},
        {"item": ("Mark PASSION_PREDICTION membership: whether the handed-over sayings (SON_OF_MAN_HANDED_OVER) outside "
                  "the prediction verses belong to the passion-prediction class"),
         "measurement": ("PASSION_PREDICTION_PAIRS %s; SON_OF_MAN_HANDED_OVER_PAIRS %s; resurrection notice classes %s"
                         % (csc["PASSION_PREDICTION_PAIRS"], csc["SON_OF_MAN_HANDED_OVER_PAIRS"],
                            g7["RESURRECTION_NOTICE"]["alternation_pairs"]))},
        {"item": ("Mark SILENCE_COMMAND membership: whether φιμώθητι belongs to the silence-command class"),
         "measurement": ("φιμώθητι RP %s, SBLGNT %s; SILENCE_COMMAND_PAIRS %s"
                         % (f["phimotheti"]["verses_rp"], f["phimotheti"]["verses_sbl"], csc["SILENCE_COMMAND_PAIRS"]))},
        {"item": ("Mark CITATION membership: whether the ἀνέγνωτε questions and the fulfilment notices belong to the "
                  "citation-formula class"),
         "measurement": ("ἀνέγνωτε forms RP %s; fulfilment notices RP %s / SBLGNT %s; γέγραπται %s"
                         % (sorted(set(f["ouk_anegnote"]["verses_rp"] + f["oudepote_anegnote"]["verses_rp"]
                                       + f["oude_ten_graphen_anegnote"]["verses_rp"]), key=vk),
                            sorted(set(f["eplerothe_he_graphe"]["verses_rp"]
                                       + f["hina_plerothosin_hai_graphai"]["verses_rp"]), key=vk),
                            sorted(set(f["eplerothe_he_graphe"]["verses_sbl"]
                                       + f["hina_plerothosin_hai_graphai"]["verses_sbl"]), key=vk),
                            c("gegraptai_any")))},
    ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(HERE))
    ap.add_argument("--out", default=None)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    root = Path(a.root).resolve()
    if a.selftest:
        bind(root)
        res = selftest()
        for n, ok in res:
            print(("PASS " if ok else "FAIL ") + n)
        print("selftest: %d of %d pass" % (sum(1 for _, ok in res if ok), len(res)))
        return 0 if all(ok for _, ok in res) else 1
    out, A, sel = build(root)
    failed = [n for n, ok in A if not ok]
    print(json.dumps({"assertions": len(A), "passed": len(A) - len(failed), "failed": failed,
                      "selftest": "%d/%d" % (sum(1 for _, ok in sel if ok), len(sel))}, ensure_ascii=False, indent=1))
    if failed:
        return 1
    dest = Path(a.out) if a.out else root / "mark_device_inventory.json"
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
