#!/usr/bin/env python3
"""JOHN device inventory - the book's own structural signals, counted from Greek witness bytes. Ported in form (not
content) from 1 Corinthians' _build_device_inventory_1cor.py (sha256 1aef62eb...); every difference beyond book tokens
is listed in LOGIC_CHANGES.

Built by lane john_p0_device_inventory_a1#e1 on claude-opus-5-5 (grader_fallback, OW-25): a recorded downgrade, not
an equivalence.

WHAT THIS IS. It COUNTS recurring narrative and discourse formulae of John (double amen, ego eimi, transitions,
festival notices, the sign count, the day sequence, fulfilment and citation formulae, place and speech closings, the
hour, narrator asides, the beloved disciple, the closing statements) and records where they stand. It decides no
boundary and rules on nothing. The campaign rules stand: a refrain CLOSES a unit, and a seam is assessed from BOTH
sides.

EVERY COUNT IS A SKELETON MATCH. greek_lib.skeleton (through john_lib): NFD, combining marks removed, casefold, final
sigma -> σ, elision deleted; punctuation, symbols, the SBLGNT critical signs U+2E00-U+2E05 and the SBLGNT double
brackets U+27E6/U+27E7 become separators. A pattern is a list of alternative skeleton word sequences, matched by token
equality and re-checked with greek_lib.bounded_find; an alternative may carry ' ... ', a gap of 0 to GAP words inside
the verse. Counts are of VERSES containing a form, per witness.

TWO WITNESSES, ONE LANGUAGE. Robinson-Pierpont (RP, primary; its RUNNING text of 7:53-8:11, not PA.csv) and SBLGNT
(secondary), OW-31. A verse SBLGNT does not print (5:4) is sbl_absent: never a disagreement and never a zero.

REFS. Offset zero, NOT identity: WEB and RP print the same 879 verses; SBLGNT prints 878 (no 5:4). 12 zones in
web_greek_offset_map.json: 5:4 absent_in_sbl, and 11 rp_alternate_file_differs (PA.csv) verses, 7:53, 8:1-7, 8:9-11.
The PA itself, 7:53-8:11, is 12 verses; 8:8 carries no zone. in_pa counts all 12.

USAGE. Installed at SP/John it reads its sibling inputs, imports tools/john_lib.py beside them (by exact path; sys.path
is never changed), and writes john_device_inventory.json beside itself.
  --root DIR --out FILE   redirect the inputs (and the john_lib import) and the output
  --selftest              run the synthetic self-test only (writes nothing)
It exits non-zero unless every self-assertion holds.
"""
import argparse
import hashlib
import importlib.util
import json
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = "John"
INPUTS = ["John_rp.txt", "John_sbl.txt", "John_web_clean.txt", "pmarks_John.json", "web_greek_offset_map.json",
          "verse_inventory.json", "web_greek_verse_check.json", "tools/john_lib.py",
          "../../greek_substrate/tools/greek_lib.py"]
PRODUCED_BY = {"attempt_id": "john_p0_device_inventory_a1", "execution_id": "john_p0_device_inventory_a1#e1",
               "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25)",
               "statement": "a recorded downgrade, not an equivalence: this lane ran on claude-opus-5-5 under OW-25"}
STOPS = {".": "full_stop", ";": "question", ";": "question", "·": "ano_teleia", "·": "ano_teleia",
         "!": "exclamation"}
SIGLA = "⸀⸁⸂⸃⸄⸅"
BRACKETS = "⟦⟧"
NONTEXT = SIGLA + BRACKETS
GAP = 4
SENT = ["sentence_start"]
PA_VERSES = [(7, 53)] + [(8, v) for v in range(1, 12)]
G = None  # john_lib, bound by bind()

LOGIC_CHANGES = [
    {"change": "john_lib is imported by its exact path (importlib), never through sys.path",
     "reason": "john_lib's own rule: inserting a tools dir on sys.path once let a greek_substrate tool shadow a book "
               "tool (2026-10-15); 1Cor's bind() used sys.path.insert"},
    {"change": "SBLGNT double brackets U+27E6/U+27E7 are treated like the critical signs: separators for tokens, not "
               "punctuation for position classes, stripped at a verse end, and reported per hit "
               "(sbl_hits_with_a_double_bracket_inside)",
     "reason": "John's SBLGNT prints the PA inside one pair of double brackets (G1); 1 Corinthians has none"},
    {"change": "sbl_absent handling: a verse SBLGNT does not print (5:4) is excluded from witness_disagreements and "
               "listed per formula as sbl_absent_hits",
     "reason": "John numbering is offset zero but not identity; 1Cor asserted identity and had no absent verse"},
    {"change": "in_pa per formula and witness (hits inside 7:53-8:11, all 12 verses)",
     "reason": "the PA is a contested passage whose text differs by witness; the brief requires its hits apart"},
    {"change": "gapped alternatives ('A ... B', 0 to GAP=4 words between, inside the verse)",
     "reason": "John's place closings and fulfilment forms are discontinuous (ταῦτα ἐν Βηθανίᾳ ἐγένετο; ἵνα ὁ λόγος "
               "Ἠσαΐου τοῦ προφήτου πληρωθῇ); 1Cor needed none"},
    {"change": "a 'followed_by_punct' constraint (the word after the match is separated by edition punctuation, or the "
               "match ends the verse)",
     "reason": "to measure the absolute ἐγώ εἰμι mechanically; it rests on edition punctuation and is named for review"},
    {"change": "numbering assertions replaced: offset-zero-not-identity, the 12 zones measured, 5:4 the only absent "
               "verse, PA_ALTERNATE = PA less 8:8",
     "reason": "John's offset map has identity_throughout false and 12 zones; 1Cor asserted identity and zones == []"},
    {"change": "paragraph_marks adds RP mid-verse pilcrows, WEB mid-verse distinct-vs-repeated counts (G2) and the "
               "counts without the \\nb at 8:1 (G5); paragraph_overlay adds the without-8:1 count",
     "reason": "John's pmarks carries mid-verse marks, repeated refs and a \\nb counted as a start"},
    {"change": "citation_sweep_constants carry family_role (onset_candidate / closing_candidate / evidence) and no "
               "FRAME_edges / FRAME_IN_BODY_PAIRS / TOPIC_MARKER_PAIRS",
     "reason": "John has no epistolary frame and no περὶ δέ topic marker (measured in formulae.cor_*); a family role "
               "keeps the refrain-closes rule visible to the port lane"},
    {"change": "claim_arm_evidence: WEB English trigger counts beside each family's RP verses",
     "reason": "the brief asks which family could carry a claim arm; citation_sweep keys its claim arm on English and "
               "Greek trigger words, so the English rendering is measured"},
    {"change": "the 1 Corinthians formula set is not run; a small cor_control set (cor_*) measures the 1Cor families "
               "on John for the crosswalk",
     "reason": "the brief asks for the measurement that shows a 1Cor family has no John counterpart"},
]


def bind(root):
    global G
    path = (root / "tools" / "john_lib.py").resolve()
    have = sys.modules.get("john_lib")
    if have is not None and Path(have.__file__).resolve() != path:
        raise SystemExit("john_lib already bound to %s, not %s" % (have.__file__, path))
    if have is None:
        spec = importlib.util.spec_from_file_location("john_lib", path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["john_lib"] = mod
        spec.loader.exec_module(mod)
        have = mod
    want_g = (root / ".." / ".." / "greek_substrate" / "tools" / "greek_lib.py").resolve()
    if Path(have.g.__file__).resolve() != want_g:
        raise SystemExit("greek_lib bound to %s, not %s" % (have.g.__file__, want_g))
    G = have
    return have


def F(name, family, alts, gloss, **opt):
    return {"name": name, "family": family, "alts": alts, "gloss": gloss, **opt}


PRED = ["εγω ειμι ο αρτοσ", "εγω ειμι το φωσ", "εγω ειμι η θυρα", "εγω ειμι ο ποιμην", "εγω ειμι η αναστασισ",
        "εγω ειμι η οδοσ", "εγω ειμι η αμπελοσ"]

# ---------------------------------------------------------------- formulae (skeleton words; alternatives listed)
FORMULAE = [
    # double amen
    F("amen_amen_lego_soi", "double_amen", ["αμην αμην λεγω σοι"], "ἀμὴν ἀμὴν λέγω σοι 'truly, truly I say to you (sg.)'"),
    F("amen_amen_lego_hymin", "double_amen", ["αμην αμην λεγω υμιν"], "ἀμὴν ἀμὴν λέγω ὑμῖν '... to you (pl.)'"),
    F("amen_amen_any", "double_amen", ["αμην αμην"], "ἀμὴν ἀμήν, any continuation (control)"),
    F("amen_any", "double_amen_control", ["αμην"], "ἀμήν, single or doubled (frequency control)"),
    # ego eimi
    F("ego_eimi_any", "ego_eimi", ["εγω ειμι"], "ἐγώ εἰμι, any continuation (control)"),
    F("ego_eimi_predicate", "ego_eimi", PRED,
      "ἐγώ εἰμι + one of the seven predicates ὁ ἄρτος, τὸ φῶς, ἡ θύρα, ὁ ποιμήν, ἡ ἀνάστασις, ἡ ὁδός, ἡ ἄμπελος"),
    F("ego_eimi_absolute", "ego_eimi", ["εγω ειμι"],
      "ἐγώ εἰμι followed by edition punctuation or the verse end (the absolute reading; a mechanical heuristic)",
      followed_by_punct=True),
    F("eimi_ego_inverted", "ego_eimi_control", ["ειμι εγω"], "εἰμὶ ἐγώ, inverted order (control)"),
    # transitions
    F("meta_tauta", "transition", ["μετα ταυτα"], "μετὰ ταῦτα 'after these things'"),
    F("meta_touto", "transition", ["μετα τουτο"], "μετὰ τοῦτο 'after this'"),
    F("meta_de_tauta", "transition", ["μετα δε ταυτα"], "μετὰ δὲ ταῦτα (tried)"),
    # festival notices
    F("to_pascha", "festival_control", ["το πασχα"],
      "τὸ πάσχα (nominative/accusative with article; control: at 18:28 it is 'eat the Passover', not a notice)"),
    F("he_heorte", "festival", ["η εορτη"], "ἡ ἑορτή (nominative with article; τῇ ἑορτῇ is a different token)"),
    F("he_skenopegia", "festival", ["η σκηνοπηγια"], "ἡ σκηνοπηγία 'Tabernacles'"),
    F("ta_enkainia", "festival", ["τα εγκαινια"], "τὰ ἐγκαίνια 'Dedication'"),
    F("eggys_festival", "festival", ["εγγυσ ην το πασχα", "εγγυσ το πασχα", "εγγυσ η εορτη"],
      "ἐγγὺς (ἦν) τὸ πάσχα / ἐγγὺς ἡ ἑορτή 'the Passover/feast was near'"),
    F("pro_festival", "festival", ["προ εξ ημερων του πασχα", "προ δε τησ εορτησ του πασχα", "προ τησ εορτησ"],
      "πρὸ ἓξ ἡμερῶν τοῦ πάσχα / πρὸ (δὲ) τῆς ἑορτῆς 'before the Passover/feast'"),
    F("heorte_ton_ioudaion", "festival", ["εορτη των ιουδαιων"], "ἑορτὴ τῶν Ἰουδαίων 'a/the feast of the Jews'"),
    F("pascha_any", "festival_control", ["πασχα"], "πάσχα, any case (frequency control)"),
    F("heorte_any", "festival_control", ["εορτη", "εορτησ", "εορτην"], "ἑορτή, any case (frequency control)"),
    # sign count
    F("arche_ton_semeion", "sign_count", ["αρχην των σημειων"], "ἀρχὴν τῶν σημείων 'beginning of the signs'"),
    F("deuteron_semeion", "sign_count", ["δευτερον σημειον"], "δεύτερον σημεῖον 'a second sign'"),
    F("semeia_plural", "sign_count", ["σημεια"], "σημεῖα, plural nominative/accusative (the summary form; control)"),
    F("semeion_any", "sign_count_control", ["σημειον", "σημειου", "σημεια", "σημειων", "σημειοισ"],
      "σημεῖον, any case (frequency control)"),
    # day sequence
    F("te_epaurion", "day_sequence", ["τη επαυριον"], "τῇ ἐπαύριον 'on the next day'"),
    F("te_hemera_te_trite", "day_sequence", ["τη ημερα τη τριτη"], "τῇ ἡμέρᾳ τῇ τρίτῃ 'on the third day'"),
    F("te_trite_hemera", "day_sequence", ["τη τριτη ημερα"], "τῇ τρίτῃ ἡμέρᾳ (tried)"),
    # fulfilment and citation
    F("hina_he_graphe_plerothe", "fulfilment", ["ινα η γραφη πληρωθη"], "ἵνα ἡ γραφὴ πληρωθῇ"),
    F("hina_plerothe_ho_logos", "fulfilment", ["ινα πληρωθη ο λογοσ"], "ἵνα πληρωθῇ ὁ λόγος"),
    F("hina_ho_logos_gap_plerothe", "fulfilment", ["ινα ο λογοσ ... πληρωθη"],
      "ἵνα ὁ λόγος ... πληρωθῇ (0-4 words between)"),
    F("hina_teleiothe_he_graphe", "fulfilment", ["ινα τελειωθη η γραφη"], "ἵνα τελειωθῇ ἡ γραφή"),
    F("plerothe_any", "fulfilment_control", ["πληρωθη"], "πληρωθῇ, any (control)"),
    F("gegrammenon_estin", "citation", ["γεγραμμενον εστιν"], "γεγραμμένον ἐστίν"),
    F("estin_gegrammenon", "citation", ["εστιν γεγραμμενον"], "ἐστὶν γεγραμμένον (inverted order)"),
    F("kathos_gegraptai", "citation", ["καθωσ γεγραπται"], "καθὼς γέγραπται (tried)"),
    F("gegraptai_any", "citation", ["γεγραπται"], "γέγραπται, any (control)"),
    # place closings and speech closings
    F("tauta_gap_egeneto", "place_closing", ["ταυτα ... εγενετο"], "ταῦτα ... ἐγένετο (0-4 words between)"),
    F("tauta_eipen_en", "place_closing", ["ταυτα ειπεν εν"], "ταῦτα εἶπεν ἐν 'these things he said in'"),
    F("tauta_ta_rhemata_elalesen", "place_closing", ["ταυτα τα ρηματα ελαλησεν"], "ταῦτα τὰ ῥήματα ἐλάλησεν"),
    F("tauta_eipon", "speech_closing", ["ταυτα ειπων"], "ταῦτα εἰπών 'having said these things'"),
    F("tauta_lelaleka_hymin", "speech_closing", ["ταυτα λελαληκα υμιν"], "ταῦτα λελάληκα ὑμῖν"),
    F("tauta_elalesen", "speech_closing", ["ταυτα ελαλησεν"], "ταῦτα ἐλάλησεν"),
    # the hour
    F("he_hora", "hour", ["η ωρα"], "ἡ ὥρα (nominative with article)"),
    F("eleluthen_he_hora", "hour", ["εληλυθεν η ωρα", "εληλυθεν αυτου η ωρα"], "ἐλήλυθεν (αὐτοῦ) ἡ ὥρα"),
    F("oupo_hekei_he_hora", "hour", ["ουπω ηκει η ωρα"], "οὔπω ἥκει ἡ ὥρα"),
    F("oupo_eleluthei_he_hora", "hour", ["ουπω εληλυθει η ωρα"], "οὔπω ἐληλύθει ἡ ὥρα"),
    F("erchetai_hora", "hour", ["ερχεται ωρα"], "ἔρχεται ὥρα 'an hour is coming'"),
    F("hora_any", "hour_control", ["ωρα", "ωρασ", "ωραν", "ωραι", "ωρων"], "ὥρα, any case (frequency control)"),
    # narrator asides
    F("touto_de_eipen", "narrator_aside", ["τουτο δε ειπεν"], "τοῦτο δὲ εἶπεν"),
    F("touto_de_elegen", "narrator_aside", ["τουτο δε ελεγεν"], "τοῦτο δὲ ἔλεγεν"),
    F("tauta_eipen_gap_semainon", "narrator_aside", ["ταυτα ειπεν ... σημαινων"], "ταῦτα εἶπεν ... σημαίνων (tried)"),
    F("semainon_any", "narrator_aside", ["σημαινων"], "σημαίνων 'signifying', any"),
    # beloved disciple
    F("hon_egapa", "beloved_disciple", ["ον ηγαπα"], "ὃν ἠγάπα 'whom he loved', any subject"),
    F("hon_egapa_ho_iesous", "beloved_disciple", ["ον ηγαπα ο ιησουσ"], "ὃν ἠγάπα ὁ Ἰησοῦς"),
    F("hon_ephilei", "beloved_disciple", ["ον εφιλει"], "ὃν ἐφίλει, any subject"),
    F("hon_ephilei_ho_iesous", "beloved_disciple", ["ον εφιλει ο ιησουσ"], "ὃν ἐφίλει ὁ Ἰησοῦς"),
    # closing statements
    F("polla_men_oun_kai_alla_semeia", "closing_statement", ["πολλα μεν ουν και αλλα σημεια"],
      "πολλὰ μὲν οὖν καὶ ἄλλα σημεῖα"),
    F("tauta_de_gegraptai", "closing_statement", ["ταυτα δε γεγραπται"], "ταῦτα δὲ γέγραπται"),
    F("houtos_estin_ho_mathetes", "closing_statement", ["ουτοσ εστιν ο μαθητησ"], "οὗτός ἐστιν ὁ μαθητής"),
    F("estin_de_kai_alla_polla", "closing_statement", ["εστιν δε και αλλα πολλα"], "ἔστιν δὲ καὶ ἄλλα πολλά"),
    # 1 Corinthians families measured on John (crosswalk controls)
    F("cor_peri_de", "cor_control", ["περι δε"], "1Cor TOPIC_MARKER form περὶ δέ, any position"),
    F("cor_peri_de_sentence_start", "cor_control", ["περι δε"], "περὶ δέ at a sentence start", positions=SENT),
    F("cor_adelphoi", "cor_control", ["αδελφοι"], "1Cor vocative family ἀδελφοί, any reading"),
    F("cor_parakalo", "cor_control", ["παρακαλω"], "1Cor appeal family παρακαλῶ"),
    F("cor_disclosure", "cor_control", ["ου θελω υμασ αγνοειν", "γνωριζω υμιν"], "1Cor disclosure forms"),
    F("cor_grace_peace", "cor_control", ["χαρισ υμιν και ειρηνη"], "1Cor frame salutation"),
    F("cor_greet", "cor_control", ["ασπαζεται", "ασπαζονται", "ασπασασθε"], "1Cor frame greetings"),
    F("cor_eucharisto", "cor_control", ["ευχαριστω"], "1Cor thanksgiving verb"),
    F("cor_ti_oun", "cor_control", ["τι ουν"], "1Cor question opener τί οὖν"),
    F("cor_me_genoito", "cor_control", ["μη γενοιτο"], "1Cor question opener μὴ γένοιτο"),
    F("cor_idou", "cor_control", ["ιδου"], "1Cor other_marker ἰδού"),
    F("cor_ouk_oidate", "cor_control", ["ουκ οιδατε"], "1Cor rhetorical οὐκ οἴδατε"),
    F("cor_panta_exestin", "cor_control", ["παντα μοι εξεστιν", "παντα εξεστιν"], "1Cor slogan"),
    F("cor_paredoka_parelabon", "cor_control", ["παρεδωκα", "παρελαβον", "παραδοσεισ"], "1Cor tradition"),
    F("cor_epaino", "cor_control", ["επαινω"], "1Cor praise"),
]

# citation_sweep families: (FAMILY, role, members); pairs = union of RP verse lists
CONST_FAMILIES = [
    ("TRANSITION", "onset_candidate", ["meta_tauta", "meta_touto"]),
    ("FESTIVAL", "onset_candidate", ["he_heorte", "he_skenopegia", "ta_enkainia", "eggys_festival",
                                     "pro_festival", "heorte_ton_ioudaion"]),
    ("DAY_SEQUENCE", "onset_candidate", ["te_epaurion", "te_hemera_te_trite"]),
    ("DOUBLE_AMEN", "onset_candidate", ["amen_amen_lego_soi", "amen_amen_lego_hymin"]),
    ("SIGN_COUNT", "evidence", ["arche_ton_semeion", "deuteron_semeion"]),
    ("EGO_EIMI_PREDICATE", "evidence", ["ego_eimi_predicate"]),
    ("EGO_EIMI_ABSOLUTE", "evidence", ["ego_eimi_absolute"]),
    ("FULFILMENT", "evidence", ["hina_he_graphe_plerothe", "hina_plerothe_ho_logos", "hina_ho_logos_gap_plerothe",
                                "hina_teleiothe_he_graphe"]),
    ("BELOVED_DISCIPLE", "evidence", ["hon_egapa", "hon_ephilei"]),
    ("PLACE_CLOSING", "closing_candidate", ["tauta_gap_egeneto", "tauta_eipen_en", "tauta_ta_rhemata_elalesen"]),
    ("SPEECH_CLOSING", "closing_candidate", ["tauta_eipon", "tauta_lelaleka_hymin", "tauta_elalesen"]),
    ("CLOSING_STATEMENT", "closing_candidate", ["polla_men_oun_kai_alla_semeia", "tauta_de_gegraptai",
                                               "houtos_estin_ho_mathetes", "estin_de_kai_alla_polla"]),
]
# English triggers in the WEB a claim arm would key on (measured, not ruled)
WEB_TRIGGERS = {"DOUBLE_AMEN": ["Most certainly"], "TRANSITION": ["After these things", "After this"],
                "FESTIVAL": ["Passover", "feast", "Feast"], "DAY_SEQUENCE": ["next day", "third day"],
                "EGO_EIMI_PREDICATE": ["I am the"], "FULFILMENT": ["fulfilled"], "BELOVED_DISCIPLE": ["loved"]}

# the orchestrator's reading candidates (classified, not trusted): family, label, verses, member formulae, WEB keywords
CANDIDATES = [
    ("ego_eimi_predicate", "ἐγώ εἰμι + predicate", ["6.35", "8.12", "10.7", "10.11", "11.25", "14.6", "15.1"],
     ["ego_eimi_predicate"], ["I am the"]),
    ("ego_eimi_absolute", "ἐγώ εἰμι absolute", ["8.24", "8.28", "8.58", "13.19", "18.5"],
     ["ego_eimi_absolute"], ["I am", "I AM"]),
    ("transition", "μετὰ ταῦτα / μετὰ τοῦτο",
     ["2.12", "3.22", "5.1", "5.14", "6.1", "7.1", "11.7", "11.11", "19.28", "19.38", "21.1"],
     ["meta_tauta", "meta_touto"], ["After these things", "After this", "after"]),
    ("festival", "festival notice", ["2.13", "5.1", "6.4", "7.2", "10.22", "11.55", "12.1", "13.1"],
     ["he_heorte", "he_skenopegia", "ta_enkainia", "eggys_festival", "pro_festival",
      "heorte_ton_ioudaion"], ["Passover", "Feast", "feast"]),
    ("sign_count", "the sign count", ["2.11", "4.54", "12.37", "20.30"],
     ["arche_ton_semeion", "deuteron_semeion", "semeia_plural", "polla_men_oun_kai_alla_semeia"], ["sign"]),
    ("day_sequence", "τῇ ἐπαύριον / τῇ ἡμέρᾳ τῇ τρίτῃ", ["1.29", "1.35", "1.43", "2.1", "6.22", "12.12"],
     ["te_epaurion", "te_hemera_te_trite"], ["next day", "third day"]),
    ("fulfilment", "fulfilment formula", ["12.38", "13.18", "15.25", "17.12", "18.9", "18.32", "19.24", "19.36"],
     ["hina_he_graphe_plerothe", "hina_plerothe_ho_logos", "hina_ho_logos_gap_plerothe", "hina_teleiothe_he_graphe"],
     ["fulfilled", "accomplished"]),
    ("place_closing", "place-closing notice", ["1.28", "6.59", "8.20"],
     ["tauta_gap_egeneto", "tauta_eipen_en", "tauta_ta_rhemata_elalesen"], ["These things", "He said these things"]),
    ("beloved_disciple", "ὃν ἠγάπα / ἐφίλει ὁ Ἰησοῦς", ["13.23", "19.26", "20.2", "21.7", "21.20"],
     ["hon_egapa", "hon_ephilei"], ["loved"]),
    ("closing_statement", "closing statements", ["20.30", "20.31", "21.24", "21.25"],
     ["polla_men_oun_kai_alla_semeia", "tauta_de_gegraptai", "houtos_estin_ho_mathetes", "estin_de_kai_alla_polla"],
     ["many other signs", "written", "This is the disciple", "many other things"]),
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
    """end index (exclusive) of alternative sg matched at token i, or None; segments after the first may start 0..GAP
    words after the previous one ends."""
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


def sign_blind(raw):
    """the skeleton WITHOUT turning signs and punctuation into spaces: what a sign would break"""
    d = unicodedata.normalize("NFD", raw)
    d = "".join(c for c in d if unicodedata.category(c) != "Mn").casefold().replace("ς", "σ")
    return " ".join(d.split())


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
    verses, positions, quotes, matched, signed, bracketed = [], {}, {}, {}, [], []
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
        kept = (" ... " not in alt) and alt in sign_blind(texts[k])
        if any(c in SIGLA for c in q):
            signed.append({"verse": r, "quote": q, "found_if_signs_kept": kept})
        if any(c in BRACKETS for c in q):
            bracketed.append({"verse": r, "quote": q, "found_if_brackets_kept": kept})
    sub = [ref(k) for k in order if any(substring_in(a, prep[k]["sk"]) for a in spec["alts"])]
    bnd = [ref(k) for k in order if any(bounded_in_alt(a, prep[k]["sk"]) for a in spec["alts"])]
    return {"verses": verses, "positions": positions, "quotes": quotes, "matched": matched, "signed": signed,
            "bracketed": bracketed, "substring": sub, "bounded_unconstrained": bnd}


def evaluate(wit, diff_verses, sbl_absent, pa_refs):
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
             "in_pa": {"rp": [r for r in rr["rp"]["verses"] if r in pa_refs],
                       "sbl": [r for r in rr["sbl"]["verses"] if r in pa_refs]},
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
        if rr["sbl"]["bracketed"]:
            e["sbl_hits_with_a_double_bracket_inside"] = rr["sbl"]["bracketed"]
        out[spec["name"]] = e
    return out, runs, prepd


# ---------------------------------------------------------------- selftest over synthetic lines
def selftest():
    rp = {
        (1, 1): "Ἀμὴν ἀμὴν λέγω ὑμῖν, ἐγώ εἰμι ὁ ἄρτος τῆς ζωῆς.",
        (1, 2): "λέγει αὐτοῖς, Ἐγώ εἰμι. καὶ ἀπῆλθον.",
        (1, 3): "Μετὰ ταῦτα ἦν ἡ ἑορτὴ τῶν Ἰουδαίων.",
        (1, 4): "Ἦν δὲ ἐγγὺς τὸ πάσχα, καὶ ἐγώ εἰμι ὁ λαλῶν.",
        (1, 5): "Τῇ ἐπαύριον μετὰ τοῦτο ἦλθεν.",
        (1, 6): "Ταῦτα ἐν Βηθανίᾳ ἐγένετο.",
        (1, 7): "ἀμὴν ἀμὴν λέγω σοι.",
        (1, 8): "καὶ ἀπῆλθεν μετὰ ταῦτα εἰς τὴν πόλιν.",
        (1, 9): "Μετὰ ταῦτα ἐπορεύθη.",
        (1, 10): "ἐγένετο δὲ τὰ ἐγκαίνια, ἀμὴν ἀμὴν λέγω ὑμῖν.",
        (1, 11): "ἡ πύλη ἡ ὡραία.",
    }
    sbl = {k: t for k, t in rp.items() if k != (1, 10)}
    sbl[(1, 7)] = "ἀμὴν λέγω σοι."
    sbl[(1, 8)] = "καὶ ἀπῆλθεν μετὰ ⸀ταῦτα εἰς τὴν πόλιν."
    sbl[(1, 9)] = "Μετὰ ⟦ταῦτα ἐπορεύθη.⟧"
    absent = {(1, 10)}
    diff = {ref(k) for k in sbl if G.skeleton(rp[k]) != G.skeleton(sbl[k])}
    out, runs, prepd = evaluate({"rp": rp, "sbl": sbl}, diff, absent, set())
    V = lambda n, w="rp": out[n]["verses_" + w]
    R = lambda *vs: ["John.1.%d" % v for v in vs]
    tok_ok = all([w["sk"] for w in prepd[x][1][k]["ws"]] == G.skeleton(t[k]).split()
                 for x, t in (("rp", rp), ("sbl", sbl)) for k in t)
    sg = out["meta_tauta"].get("sbl_hits_with_a_critical_sign_inside", [])
    bg = out["meta_tauta"].get("sbl_hits_with_a_double_bracket_inside", [])
    quotes_ok = all(G.collate(q, (rp if w == "rp" else sbl)[vk(r)]) == "byte"
                    for e in out.values() for w in ("rp", "sbl") for r, q in e["quotes_" + w].items())
    res = [
        ("tokenisation equals greek_lib.skeleton(verse).split() (critical sign and double brackets included)", tok_ok),
        ("double amen: λέγω ὑμῖν at 1.1 and 1.10 (RP), λέγω σοι at 1.7 (RP)",
         V("amen_amen_lego_hymin") == R(1, 10) and V("amen_amen_lego_soi") == R(7)),
        ("ἐγώ εἰμι with a predicate (1.1 ὁ ἄρτος); absolute before a stop (1.2); 1.4 (ὁ λαλῶν, no stop) is neither",
         V("ego_eimi_predicate") == R(1) and V("ego_eimi_absolute") == R(2) and V("ego_eimi_any") == R(1, 2, 4)),
        ("transition μετὰ ταῦτα (1.3, 1.8, 1.9) and μετὰ τοῦτο (1.5)",
         V("meta_tauta") == R(3, 8, 9) and V("meta_touto") == R(5)),
        ("festival notices: ἡ ἑορτὴ τῶν Ἰουδαίων (1.3), ἐγγὺς τὸ πάσχα (1.4), τὰ ἐγκαίνια (1.10)",
         V("he_heorte") == R(3) and V("heorte_ton_ioudaion") == R(3) and V("eggys_festival") == R(4)
         and V("to_pascha") == R(4) and V("ta_enkainia") == R(10)),
        ("day sequence τῇ ἐπαύριον (1.5); gapped place closing ταῦτα ... ἐγένετο (1.6)",
         V("te_epaurion") == R(5) and V("tauta_gap_egeneto") == R(6)),
        ("SBLGNT critical sign inside a pattern: the skeleton match still hits 1.8; a sign-kept reading would not",
         "John.1.8" in V("meta_tauta", "sbl") and len(sg) == 1 and sg[0]["verse"] == "John.1.8"
         and sg[0]["found_if_signs_kept"] is False and "⸀" in sg[0]["quote"]),
        ("SBLGNT double bracket inside a pattern: the skeleton match still hits 1.9; a bracket-kept reading would not",
         "John.1.9" in V("meta_tauta", "sbl") and len(bg) == 1 and bg[0]["verse"] == "John.1.9"
         and bg[0]["found_if_brackets_kept"] is False and "⟦" in bg[0]["quote"]),
        ("RP/SBLGNT pair where only one witness hits: ἀμὴν ἀμὴν λέγω σοι RP-only at 1.7, disclosed as wording",
         V("amen_amen_lego_soi", "sbl") == [] and [d["verse"] for d in out["amen_amen_lego_soi"]["witness_disagreements"]]
         == R(7) and out["amen_amen_lego_soi"]["witness_disagreements"][0]["cause"].startswith("wording")),
        ("RP verse with no SBLGNT counterpart (1.10): sbl_absent_hits, never a disagreement",
         out["amen_amen_lego_hymin"]["sbl_absent_hits"] == R(10)
         and out["amen_amen_lego_hymin"]["witness_disagreements"] == []
         and V("amen_amen_lego_hymin", "sbl") == R(1) and out["ta_enkainia"]["witness_disagreements"] == []),
        ("substring vs word-bounded: ωρα inside ὡραία is substring-only (1.11), bounded count 0",
         V("hora_any") == [] and out["hora_any"]["substring_reading"]["rp"]["substring_only_verses"] == R(11)),
        ("every synthetic Greek quotation collates at tier byte in its witness", quotes_ok),
    ]
    return res


# ---------------------------------------------------------------- web text
def parse_web(raw):
    verses, cont, ch, cur = {}, 0, 0, None
    for line in raw.split("\n"):
        if line.startswith("===== JOHN ") and line.endswith(" ====="):
            ch, cur = int(line.split()[2]), None
            continue
        if line.startswith("[v] "):
            n, text = line[4:].split(" ", 1)
            cur = (ch, int(n))
            verses[cur] = [text]
            continue
        if line.strip() and line.strip() != "¶" and cur is not None:
            verses[cur].append(line)
            cont += 1
    return verses, cont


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


# ---------------------------------------------------------------- main
def build(root):
    bind(root)
    raw = {n: (root / n).read_bytes() for n in INPUTS}
    inputs = {n: hashlib.sha256(b).hexdigest() for n, b in raw.items()}
    J = lambda n: json.loads(raw[n].decode("utf-8"))
    pm, omap, vinv, vchk = J("pmarks_John.json"), J("web_greek_offset_map.json"), J("verse_inventory.json"), \
        J("web_greek_verse_check.json")
    wit = {}
    for w, n in (("rp", "John_rp.txt"), ("sbl", "John_sbl.txt")):
        d = {}
        for line in raw[n].decode("utf-8").splitlines():
            key, text = line.split("\t", 1)
            assert key.split(".")[0] == BOOK
            d[vk(key)] = text
        wit[w] = d
    wtext = raw["John_web_clean.txt"].decode("utf-8")
    web, cont_lines = parse_web(wtext)
    A = []

    # totals, numbering, faces
    def per_ch(keys):
        return {str(c): sum(1 for k in keys if k[0] == c) for c in sorted({k[0] for k in keys})}
    pc = {w: per_ch(list(wit[w])) for w in ("rp", "sbl")}
    pc["web"] = per_ch(list(web))
    sbl_absent = sorted(set(wit["rp"]) - set(wit["sbl"]))
    A.append(("21 chapters; 879 verses in RP and in the WEB; 878 in SBLGNT, the one absent verse being 5:4",
              len(pc["rp"]) == len(pc["web"]) == len(pc["sbl"]) == 21 and sum(pc["rp"].values()) == 879
              and sum(pc["web"].values()) == 879 and sum(pc["sbl"].values()) == 878 and sbl_absent == [(5, 4)]
              and set(wit["sbl"]) <= set(wit["rp"])))
    A.append(("per-chapter counts: RP = WEB = verse_inventory.json; SBLGNT less 5:4; equal web_greek_verse_check.json; "
              "chapter 5 the only divergent chapter",
              pc["rp"] == pc["web"] == {str(c): n for c, n in vinv["chapters"].items()}
              and all(vchk["per_chapter"][c] == {"web": n, "rp": n, "sbl": pc["sbl"][c]} for c, n in pc["rp"].items())
              and [c for c in pc["rp"] if pc["rp"][c] != pc["sbl"][c]] == ["5"] and vchk["divergent_chapters"] == [5]))
    zk = lambda z: vk(z["ref"])
    pa_zone = sorted(zk(z) for z in omap["zones"] if z["kind"] == "rp_alternate_file_differs")
    abs_zone = sorted(zk(z) for z in omap["zones"] if z["kind"] == "absent_in_sbl")
    A.append(("numbering is offset zero, not identity: identity_throughout false, ref_offset_zero_throughout true, "
              "12 zones all offset 0 (5:4 absent_in_sbl; 11 PA.csv verses = 7:53-8:11 less 8:8); verse_inventory "
              "numbering_face WEB; WEB and RP carry the same verse keys",
              omap["identity_throughout"] is False and omap["ref_offset_zero_throughout"] is True
              and len(omap["zones"]) == 12 and all(z["offset"] == 0 for z in omap["zones"])
              and abs_zone == sbl_absent and pa_zone == [k for k in PA_VERSES if k != (8, 8)]
              and all(z.get("file") == "PA.csv" for z in omap["zones"] if z["kind"] == "rp_alternate_file_differs")
              and set(pa_zone) == set(G.PA_ALTERNATE) and set(abs_zone) == set(G.SBL_ABSENT)
              and vinv["numbering_face"] == "WEB" and set(wit["rp"]) == set(web)
              and all(G.web_to_greek(*k) == k for k in web)
              and [k for k in web if not G.sbl_prints(*k)] == [(5, 4)]))
    order = sorted(wit["rp"])
    diff = sorted((ref(k) for k in order if k in wit["sbl"] and G.skeleton(wit["rp"][k]) != G.skeleton(wit["sbl"][k])),
                  key=vk)
    A.append(("RP/SBLGNT wording differs (after greek_lib.skeleton) in 503 verses of the 878 both print, equal to "
              "pmarks rp_sbl_differences", len(diff) == 503 and diff == sorted(pm["rp_sbl_differences"], key=vk)))
    sorder = sorted(wit["sbl"])
    sign_verses = sorted((ref(k) for k in sorder if any(c in SIGLA for c in wit["sbl"][k])), key=vk)
    n_signs = sum(1 for k in sorder for c in wit["sbl"][k] if c in SIGLA)
    pm_signs = sum(sum(v.values()) for v in pm["sbl_variant_sites"].values())
    A.append(("SBLGNT carries 977 critical signs over 509 verses, equal to pmarks sbl_variant_sites",
              n_signs == 977 and len(sign_verses) == 509 and pm_signs == 977
              and sign_verses == sorted(pm["sbl_variant_sites"], key=vk)))
    br = {ref(k): {"U+27E6": wit["sbl"][k].count("⟦"), "U+27E7": wit["sbl"][k].count("⟧")}
          for k in sorder if any(c in BRACKETS for c in wit["sbl"][k])}
    A.append(("SBLGNT carries exactly 2 double brackets: U+27E6 heading 7:53, U+27E7 ending 8:11",
              br == {"John.7.53": {"U+27E6": 1, "U+27E7": 0}, "John.8.11": {"U+27E6": 0, "U+27E7": 1}}
              and wit["sbl"][(7, 53)].startswith("⟦") and wit["sbl"][(8, 11)].rstrip().endswith("⟧")))
    A.append(("RP carries no critical sign, no double bracket and no pilcrow",
              not any(c in NONTEXT or c == "¶" for t in wit["rp"].values() for c in t)))
    hebrew = sum(1 for w in ("rp", "sbl") for t in wit[w].values() for c in t if "֐" <= c <= "׿")
    A.append(("no Hebrew-block character in either Greek witness", hebrew == 0))

    pa_refs = {ref(k) for k in PA_VERSES}
    formulae, runs, prepd = evaluate(wit, set(diff), set(sbl_absent), pa_refs)
    A.append(("skeleton tokenisation equals greek_lib.skeleton(verse).split() in every verse of both witnesses",
              all([x["sk"] for x in prepd[w][1][k]["ws"]] == G.skeleton(wit[w][k]).split()
                  for w in ("rp", "sbl") for k in wit[w])))
    A.append(("no skeleton of either witness carries a critical sign or a double bracket",
              not any(c in NONTEXT for w in ("rp", "sbl") for k in wit[w] for c in prepd[w][1][k]["sk"])))

    # G1: double brackets outside the sigla scan
    g1 = {"measured": {"double_bracket_chars": sum(sum(v.values()) for v in br.values()), "verses": br,
                       "bracket_verses_in_pmarks_sbl_variant_sites": sorted(r for r in br if r in pm["sbl_variant_sites"]),
                       "john_lib_SIGLA_contains_a_bracket": any(c in G.SIGLA for c in BRACKETS),
                       "skeleton_head_7_53": " ".join(G.skeleton(wit["sbl"][(7, 53)]).split()[:4]),
                       "skeleton_tail_8_11": " ".join(G.skeleton(wit["sbl"][(8, 11)]).split()[-4:]),
                       "skeleton_equal_rp_7_53": G.skeleton(wit["sbl"][(7, 53)]) == G.skeleton(wit["rp"][(7, 53)]),
                       "skeleton_equal_rp_8_11": G.skeleton(wit["sbl"][(8, 11)]) == G.skeleton(wit["rp"][(8, 11)]),
                       "formula_hits_with_a_bracket_inside_the_span": sorted(
                           {(s["verse"], n) for n, e in formulae.items()
                            for s in e.get("sbl_hits_with_a_double_bracket_inside", [])})},
          "statement": ("SBLGNT prints 2 double-bracket characters (U+27E6 at the head of 7:53, U+27E7 at the end of "
                        "8:11). They are outside john_lib.SIGLA and outside pmarks sbl_variant_sites' sign count; "
                        "greek_lib.skeleton turns each into a separator (Unicode category Ps/Pe), so a skeleton of a "
                        "bracketed verse holds Greek words only and the bracket cannot break a word-bounded match. "
                        "Whether 7:53 and 8:11 are variant sites at all is shown above (they are listed there only if "
                        "they also carry a critical sign).")}
    A.append(("G1: the skeletons of 7:53 and 8:11 (SBLGNT) carry no bracket character",
              not any(c in BRACKETS for c in G.skeleton(wit["sbl"][(7, 53)]) + G.skeleton(wit["sbl"][(8, 11)]))))

    # paragraph marks
    rpp, rpm, wpp, wmid = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"], pm["web_paragraph_starts"], \
        pm["web_paragraph_midverse"]
    wpp_nonb = [r for r in wpp if r != "John.8.1"]
    ov = sorted(set(rpp) & set(wpp), key=vk)
    ov_nonb = sorted(set(rpp) & set(wpp_nonb), key=vk)
    wmid_d = sorted(set(wmid), key=vk)
    reps = {r: wmid.count(r) for r in wmid_d if wmid.count(r) > 1}
    raw_lines = wtext.split("\n")
    nb_idx = [i for i, l in enumerate(raw_lines) if l.strip() == "|nb"]
    g5_ctx = [raw_lines[i] for i in range(nb_idx[0] - 2, nb_idx[0] + 3)] if len(nb_idx) == 1 else []
    paragraph_marks = {
        "gloss": ("edition paragraphing from pmarks_John.json: RP pilcrows (removed from John_rp.txt) and WEB paragraph "
                  "starts. Evidence, never a driver (E-23). Every ref is WEB = RP."),
        "rp_pilcrow": {"count": len(rpp), "verses": rpp},
        "rp_pilcrow_midverse": {"count": len(rpm), "verses": sorted(rpm, key=vk), "char_offsets": rpm},
        "web_paragraph_start": {"count": len(wpp), "verses": wpp, "includes_nb_at_8_1": "John.8.1" in wpp},
        "web_paragraph_start_without_nb": {"count": len(wpp_nonb), "verses": wpp_nonb},
        "web_paragraph_midverse": {"entries": len(wmid), "distinct": {"count": len(wmid_d), "verses": wmid_d},
                                   "repeated_refs": reps,
                                   "counted_as": "distinct verses; the entries count is kept beside it (G2)"},
        "overlap": {"count": len(ov), "verses": ov},
        "overlap_without_nb": {"count": len(ov_nonb), "verses": ov_nonb},
        "rp_only": {"count": len(set(rpp) - set(wpp)), "verses": sorted(set(rpp) - set(wpp), key=vk)},
        "web_only": {"count": len(set(wpp) - set(rpp)), "verses": sorted(set(wpp) - set(rpp), key=vk)},
        "rp_midverse_on_web_start": sorted(r for r in rpm if r in wpp),
    }
    A.append(("RP pilcrows 72 at verse start + 3 mid-verse; WEB paragraph starts 319 (318 without the \\nb at 8:1); "
              "overlap 54; WEB mid-verse 53 entries over 46 distinct verses",
              (len(rpp), len(rpm), len(wpp), len(wpp_nonb), len(ov), len(wmid), len(wmid_d))
              == (72, 3, 319, 318, 54, 53, 46) and pm["tally"]["rp_and_web_agree_on_start"] == 54))
    for e in formulae.values():
        e["paragraph_overlay"] = {
            "rp_hits_on_rp_pilcrow": sum(1 for r in e["verses_rp"] if r in set(rpp)),
            "rp_hits_on_rp_midverse_pilcrow_verse": sum(1 for r in e["verses_rp"] if r in rpm),
            "rp_hits_on_web_paragraph_start": sum(1 for r in e["verses_rp"] if r in set(wpp)),
            "rp_hits_on_web_paragraph_start_without_nb": sum(1 for r in e["verses_rp"] if r in set(wpp_nonb))}

    # constants
    csc = {"face": "WEB",
           "face_equals_rp": True,
           "face_equals_sbl": "every verse except 5:4, which SBLGNT does not print",
           "face_basis": ("1 Corinthians' citation_sweep.py reads its DEVICE constants from the inventory "
                          "(lines 283-304) and, in the onset arm, converts a row's opening WEB ref with web_to_greek "
                          "before the membership test (lines 452-454); the topic-marker claim arm compares covered "
                          "verses with TOPIC_MARKER_PAIRS (lines 607-616). So 1Cor's DEVICE arm compares on the Greek "
                          "face reached from the WEB face, which in 1Cor is identity. In John, john_lib.web_to_greek is "
                          "offset zero on all 879 verses, so these pairs are on the WEB face and equal the RP face "
                          "verse for verse; the SBLGNT face lacks 5:4 (john_lib.sbl_prints), and no pair here is 5:4. "
                          "A consumer still converts through the range-guarded function."),
           "pairs_taken_from": "the RP (primary) verse lists, RP running text of 7:53-8:11 included; any SBLGNT-only "
                               "hit is listed separately",
           "family_members": {f: m for f, _, m in CONST_FAMILIES},
           "family_role": {f: r for f, r, _ in CONST_FAMILIES},
           "family_role_statement": ("onset_candidate / closing_candidate / evidence is this lane's label for the "
                                     "writer's hypotheses (a refrain CLOSES a unit), not a ruling; citation_sweep's "
                                     "1Cor DEVICE_FAMILIES rule (line 295) makes every *_PAIRS key here a family")}
    for fam, _, members in CONST_FAMILIES:
        a = sorted({r for m in members for r in formulae[m]["verses_rp"]}, key=vk)
        b = sorted({r for m in members for r in formulae[m]["verses_sbl"]} - set(a), key=vk)
        csc[fam + "_PAIRS"] = [list(vk(r)) for r in a]
        csc[fam + "_SBL_ONLY_PAIRS"] = [list(vk(r)) for r in b]
        csc[fam + "_PA_PAIRS"] = [list(vk(r)) for r in a if r in pa_refs]
    csc["DEVICE_NO_ONSET"] = []
    csc["DEVICE_NO_ONSET_statement"] = (
        "empty: no John ruling restricts onsets at any device. 1 Corinthians' DEVICE_NO_ONSET was also empty and "
        "Ezekiel's came from that book's own ruling; neither carries over. These constants record facts only (which "
        "verses carry which form), never an onset rule.")
    # claim arm evidence: WEB English triggers
    webj = {k: " ".join(v) for k, v in web.items()}
    cae = {}
    for fam, _, members in CONST_FAMILIES:
        rp_set = {tuple(p) for p in csc[fam + "_PAIRS"]}
        trig = WEB_TRIGGERS.get(fam, [])
        wv = sorted({k for k, t in webj.items() for kw in trig if kw in t})
        cae[fam] = {"rp_pairs": len(rp_set), "sbl_only_pairs": len(csc[fam + "_SBL_ONLY_PAIRS"]),
                    "rp_sbl_disagreements": sorted({d["verse"] for m in members
                                                    for d in formulae[m]["witness_disagreements"]}, key=vk),
                    "web_triggers": trig, "web_trigger_verses": len(wv),
                    "web_trigger_verses_not_in_pairs": len([k for k in wv if k not in rp_set]),
                    "pairs_without_web_trigger": len([k for k in rp_set if trig and k not in set(wv)])}
    csc["claim_arm_evidence"] = cae
    csc["claim_arm_statement"] = (
        "1 Corinthians' TOPIC_MARKER claim arm (citation_sweep lines 305-316) keys on a closed Greek formula and its "
        "English name. Measured here per family: RP pairs, SBLGNT-only pairs, witness disagreements, and how the WEB "
        "trigger words fall against the pairs. A family whose WEB trigger verses equal its pairs, with no witness "
        "disagreement, is the closest analogue; a family whose trigger is an ordinary English word (feast, next day, "
        "loved) would fire on prose that makes no device claim. The port lane decides; this lane measures.")
    csc["consumer_keys_absent_in_john"] = {
        "TOPIC_MARKER_PAIRS": "absent: περὶ δέ at a sentence start measures %d RP / %d SBLGNT in John" % (
            formulae["cor_peri_de_sentence_start"]["count_rp"], formulae["cor_peri_de_sentence_start"]["count_sbl"]),
        "FRAME_IN_BODY_PAIRS": "absent: John has no epistolary frame (cor_grace_peace %d RP, cor_greet %d RP)" % (
            formulae["cor_grace_peace"]["count_rp"], formulae["cor_greet"]["count_rp"]),
        "FRAME_edges": "absent, as FRAME_IN_BODY_PAIRS",
        "note": ("1Cor citation_sweep.py lines 301, 303 and 304 read DEVICE_PAIRS['TOPIC_MARKER'], "
                 "FRAME_IN_BODY_PAIRS and FRAME_edges unconditionally; a John port that keeps them unchanged raises "
                 "KeyError. *_PA_PAIRS keys end in _PAIRS: line 295's DEVICE_FAMILIES filter would treat "
                 "<FAMILY>_PA as a family unless the port excludes the suffix.")}
    A.append(("citation_sweep constants equal the union of their families' RP verse lists; SBL-only lists are disjoint "
              "from them; PA lists are subsets; no pair is 5:4 in an SBL list; DEVICE_NO_ONSET is empty",
              all(csc[f + "_PAIRS"] == [list(vk(r)) for r in sorted({r for m in ms for r in formulae[m]["verses_rp"]},
                                                                     key=vk)]
                  and not ({tuple(p) for p in csc[f + "_PAIRS"]} & {tuple(p) for p in csc[f + "_SBL_ONLY_PAIRS"]})
                  and {tuple(p) for p in csc[f + "_PA_PAIRS"]} <= {tuple(p) for p in csc[f + "_PAIRS"]}
                  and [5, 4] not in csc[f + "_SBL_ONLY_PAIRS"]
                  for f, _, ms in CONST_FAMILIES) and csc["DEVICE_NO_ONSET"] == []))

    # reading candidates
    web_quotes = []
    cands = []
    for fam, label, vs, members, kws in CANDIDATES:
        listed = ["John." + v for v in vs]
        hit_union = sorted({r for m in members for w in ("rp", "sbl") for r in formulae[m]["verses_" + w]}, key=vk)
        for r, off in [(x, False) for x in listed] + [(x, True) for x in hit_union if x not in listed]:
            hr = [m for m in members if r in formulae[m]["verses_rp"]]
            hs = [m for m in members if r in formulae[m]["verses_sbl"]]
            cls = ("present_both_witnesses" if hr and hs else
                   "present_rp_only_sbl_absent" if hr and vk(r) in sbl_absent else
                   "present_rp_only" if hr else "present_sbl_only" if hs else "absent_both_witnesses")
            sl, kw = web_slice(web[vk(r)], kws)
            web_quotes.append(sl)
            cands.append({"family": fam, "candidate": label, "verse": r, "on_orchestrator_list": not off,
                          "class": cls, "formulae_hit_rp": hr, "formulae_hit_sbl": hs,
                          "positions_rp": {m: formulae[m]["positions_rp"][r] for m in hr},
                          "quote_rp": formulae[hr[0]]["quotes_rp"][r] if hr else None,
                          "quote_sbl": formulae[hs[0]]["quotes_sbl"][r] if hs else None,
                          "in_pa": r in pa_refs,
                          "rp_pilcrow": r in rpp, "web_paragraph_start": r in wpp,
                          "rp_sbl_wording_differs": r in set(diff),
                          "web_evidence": sl, "web_keyword": kw})
    A.append(("every listed reading candidate is classified, and every off-list family hit is classified",
              all(any(c["verse"] == "John." + v and c["family"] == f for c in cands)
                  for f, _, vs, _, _ in CANDIDATES for v in vs)))

    # formula-level checks
    rset = {w: {ref(k) for k in wit[w]} for w in ("rp", "sbl")}
    bound_ok, quote_ok, dis_ok, sign_ok, pa_ok = True, True, True, True, True
    for n, e in formulae.items():
        for w in ("rp", "sbl"):
            for r in e["verses_" + w]:
                k = vk(r)
                bound_ok &= all(bounded_in_alt(a, prepd[w][1][k]["sk"]) for a in runs[n][w]["matched"][r])
                quote_ok &= G.collate(e["quotes_" + w][r], wit[w][k]) == "byte"
            pa_ok &= e["in_pa"][w] == [r for r in e["verses_" + w] if vk(r) in PA_VERSES]
        dis_ok &= [d["verse"] for d in e["witness_disagreements"]] == sorted(
            (set(e["verses_rp"]) ^ set(e["verses_sbl"])) - {ref(k) for k in sbl_absent}, key=vk)
        for s in e.get("sbl_hits_with_a_critical_sign_inside", []):
            sign_ok &= s["verse"] in e["verses_sbl"] and any(c in SIGLA for c in s["quote"])
        for s in e.get("sbl_hits_with_a_double_bracket_inside", []):
            sign_ok &= s["verse"] in e["verses_sbl"] and any(c in BRACKETS for c in s["quote"])
    for c in cands:
        for w in ("rp", "sbl"):
            q = c["quote_" + w]
            if q is not None:
                quote_ok &= G.collate(q, wit[w][vk(c["verse"])]) == "byte"
    A.append(("every hit of every pattern is found word-bounded (greek_lib.bounded_find) in its witness's skeleton",
              bound_ok))
    A.append(("every Greek quotation is found by john_lib.collate at tier byte in its witness", quote_ok))
    A.append(("every formula's witness_disagreements equal the symmetric difference of its RP and SBLGNT lists, "
              "less the sbl_absent verse", dis_ok))
    A.append(("every SBLGNT hit whose span carries a critical sign or a double bracket is still found by the skeleton "
              "match", sign_ok))
    A.append(("every in_pa list is the formula's hits inside 7:53-8:11 (12 verses)", pa_ok))

    sign_hits = sorted({(s["verse"], n, s["found_if_signs_kept"]) for n, e in formulae.items()
                        for s in e.get("sbl_hits_with_a_critical_sign_inside", [])})
    totals = {"verses": {"rp": len(wit["rp"]), "sbl": len(wit["sbl"]), "web": len(web)}, "chapters": len(pc["rp"]),
              "verses_per_chapter": pc,
              "rp_sbl_differing_verses": len(diff),
              "sbl_absent": {"count": len(sbl_absent), "verses": [ref(k) for k in sbl_absent]},
              "sbl_critical_signs": {"signs": n_signs, "verses": len(sign_verses)},
              "sbl_double_brackets": {"chars": sum(sum(v.values()) for v in br.values()), "verses": sorted(br)},
              "sbl_hits_with_a_sign_inside_the_span": {
                  "count": len(sign_hits),
                  "would_be_missed_if_signs_were_kept": sum(1 for x in sign_hits if not x[2])},
              "pa": {"verses": [ref(k) for k in PA_VERSES], "count": len(PA_VERSES),
                     "rp_alternate_file_verses": [ref(k) for k in pa_zone], "rp_alternate_file_count": len(pa_zone),
                     "not_flagged": [ref(k) for k in PA_VERSES if k not in pa_zone],
                     "text_counted": "RP running text (John_rp.txt), not PA.csv; SBLGNT's bracketed text"},
              "hebrew_block_characters_in_greek_witnesses": hebrew}
    position_census = {}
    for w in ("rp", "sbl"):
        cc = {}
        for k in sorted(wit[w]):
            for p in prepd[w][1][k]["pos"]:
                cc[p] = cc.get(p, 0) + 1
        position_census[w] = dict(sorted(cc.items()))

    gaps = {
        "G1": g1,
        "G2": {"measured": {"entries": len(wmid), "distinct_refs": len(wmid_d), "repeats": len(wmid) - len(wmid_d),
                            "repeated_refs": reps},
               "statement": ("pmarks_John.json web_paragraph_midverse lists one entry per mid-verse break, so a verse "
                             "with several breaks repeats. paragraph_marks counts DISTINCT verses (%d) and keeps the "
                             "entries count (%d) beside it." % (len(wmid_d), len(wmid)))},
        "G3": {"measured": {"divergent_chapter": [c for c in pc["rp"] if pc["rp"][c] != pc["sbl"][c]],
                            "verse": [ref(k) for k in sbl_absent],
                            "chapter_5_counts": {"web": pc["web"]["5"], "rp": pc["rp"]["5"], "sbl": pc["sbl"]["5"]},
                            "verse_check_verses_not_in_all_three": vchk["verses_not_in_all_three"]},
               "statement": ("verse_inventory.json's numbering_face_basis names chapter 5 as divergent; the verse is "
                             "5:4, which WEB and RP print and SBLGNT does not (47 / 47 / 46 in chapter 5).")},
        "G5": {"measured": {"nb_lines": len(nb_idx), "context_lines": g5_ctx,
                            "web_paragraph_starts": {"with_nb": len(wpp), "without_nb": len(wpp_nonb)},
                            "overlap_with_rp_pilcrow": {"with_nb": len(ov), "without_nb": len(ov_nonb)},
                            "web_only": {"with_nb": len(set(wpp) - set(rpp)),
                                         "without_nb": len(set(wpp_nonb) - set(rpp))},
                            "rp_only": {"with_nb": len(set(rpp) - set(wpp)),
                                        "without_nb": len(set(rpp) - set(wpp_nonb))},
                            "rp_pilcrow_at_8_1": "John.8.1" in rpp,
                            "formula_rp_hits_at_8_1": sorted(n for n, e in formulae.items()
                                                             if "John.8.1" in e["verses_rp"])},
               "statement": ("The WEB source carries a bare `|nb` line (USFM \\nb, 'no break') between the chapter 8 "
                             "banner and `[v] 1`, with no `¶` before 8:1; pmarks counts 8:1 as a paragraph start. The "
                             "counts above show each figure with and without it. No ruling is made.")},
    }

    out = {
        "book": BOOK,
        "produced_by": PRODUCED_BY,
        "witness": {"primary": "Robinson-Pierpont Byzantine Textform (RP), John_rp.txt (running text of 7:53-8:11; "
                               "RP's alternate PA.csv is not staged and not counted)",
                    "secondary": "SBLGNT, John_sbl.txt (inline critical signs U+2E00-U+2E05 and the double brackets "
                                 "around 7:53-8:11 kept)",
                    "english_face": "World English Bible (WEB), John_web_clean.txt",
                    "ruling": "OW-31: Byzantine primary, SBLGNT secondary; neither is preferred here"},
        "numbering": {
            "statement": ("offset zero, NOT identity: WEB and RP print the same 879 verses in 21 chapters; SBLGNT prints "
                          "878, every one at the same ref, and not 5:4 (web_greek_offset_map.json identity_throughout "
                          "false, ref_offset_zero_throughout true, 12 zones)."),
            "zones": [{"ref": z["ref"], "kind": z["kind"], "file": z.get("file"), "offset": z["offset"],
                       "name": ("5:4 absent in SBLGNT" if z["kind"] == "absent_in_sbl" else
                                "pericope adulterae: RP's PA.csv wording differs from the running text")}
                      for z in omap["zones"]],
            "pa_note": ("the PA (7:53-8:11) is 12 verses; 11 carry a PA.csv zone; 8:8 carries none. in_pa counts all "
                        "12 (orchestrator erratum to BRIEF_D, re-measured here).")},
        "numbering_face": "WEB",
        "numbering_face_obligation_on_consumers": (
            "every ref here is on the WEB face. The WEB face equals the RP face in every verse; the SBLGNT face is the "
            "same less 5:4. They part at exactly one verse (5:4: no SBLGNT text) and differ in wording, not numbering, "
            "in the 11 PA.csv verses (RP alternate text). verse_inventory.json declares the WEB face too. A consumer "
            "asserts the face before verse arithmetic, maps through john_lib.web_to_greek (range-guarded) and asks "
            "john_lib.sbl_prints before any SBLGNT lookup."),
        "method": ("word-bounded skeleton match. Each verse of each witness is tokenised into greek_lib.skeleton words "
                   "(NFD, combining marks removed, casefold, final sigma to σ, elision deleted; punctuation, the SBLGNT "
                   "signs and the double brackets become separators); the token list is asserted equal to "
                   "skeleton(verse).split(). A pattern is a list of alternative skeleton word sequences, matched by "
                   "token equality (an alternative with ' ... ' allows 0-%d words between its parts, inside the verse) "
                   "and re-checked with greek_lib.bounded_find. Position classes come from the raw separators: "
                   "sentence_start, verse_initial_mid_sentence, after_comma, after_other_punct, internal; signs and "
                   "brackets are not punctuation. Punctuation is each EDITION's, so positions and the "
                   "followed_by_punct constraint are per witness. Counts are of VERSES containing a form, per "
                   "witness. The substring reading is reported per formula." % GAP),
        "inputs": inputs,
        "web_format": {"verse_lines": len(web), "continuation_lines": cont_lines,
                       "verses_with_continuation_lines": sum(1 for v in web.values() if len(v) > 1),
                       "note": ("John_web_clean.txt has one '[v] N' line per verse plus paragraph, poetry, |nb and |m "
                                "continuation lines; every WEB quotation is sliced from a single line and asserted "
                                "byte-exact in the file")},
        "totals": totals,
        "position_census": position_census,
        "formulae": formulae,
        "paragraph_marks": paragraph_marks,
        "citation_sweep_constants": csc,
        "reading_candidates": cands,
        "how_these_are_used": [
            "RULE: these are EVIDENCE, not a verdict. No boundary is set by a count alone; edition punctuation, "
            "edition paragraphing and translation formatting never drive one (E-23).",
            "RULE: a refrain CLOSES a unit, so a closing formula (a speech closing ταῦτα λελάληκα ὑμῖν, a place "
            "closing, the closing statements) belongs to the unit BEFORE it.",
            "RULE: a seam is assessed from BOTH sides; an onset-only diagnosis is incomplete until the adjacent "
            "unit's close is weighed from bytes.",
            "RULE: refs are WEB = RP (offset zero); SBLGNT lacks 5:4. Assert the face and ask sbl_prints before an "
            "SBLGNT comparison; a 5:4 hit is sbl_absent, never a disagreement.",
            "RULE: quote RP (primary); where RP and SBLGNT disagree on a hit, disclose both and argue from neither "
            "alone. A disagreement whose cause is 'position class only' is an edition-punctuation fact.",
            "RULE: a hit inside 7:53-8:11 (in_pa, *_PA_PAIRS) stands in a contested passage; name which witness text "
            "it comes from, and never let it alone carry a boundary.",
            "RULE: the absolute ἐγώ εἰμι class rests on edition punctuation; it is evidence about the edition.",
            "HYPOTHESIS to test: μετὰ ταῦτα / μετὰ τοῦτο opens a narrative section; weigh each against the close of "
            "the section before it (13:7 is inside a dialogue, measured).",
            "HYPOTHESIS to test: festival notices (ἐγγὺς τὸ πάσχα, ἡ ἑορτὴ τῶν Ἰουδαίων, τὰ ἐγκαίνια, πρὸ τῆς ἑορτῆς) "
            "set a new time frame; the bare festival nouns are far more frequent than the notices.",
            "HYPOTHESIS to test: τῇ ἐπαύριον / τῇ ἡμέρᾳ τῇ τρίτῃ step a day sequence inside a larger unit as often "
            "as they open one.",
            "HYPOTHESIS to test: the double amen opens a saying inside a discourse more often than it opens a unit.",
            "HYPOTHESIS to test: the sign count (2:11, 4:54) and the closing statements (20:30-31, 21:24-25) close "
            "units; test each from both sides.",
        ],
        "cor_key_crosswalk": None,
        "for_fable_end_review": None,
        "gaps": gaps,
        "logic_changes": LOGIC_CHANGES,
        "attribution": {
            "greek": ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), "
                      "secondary; their attribution terms travel with any quotation"),
            "english": "World English Bible (WEB); its attribution terms travel with any quotation",
        },
    }
    out["cor_key_crosswalk"] = crosswalk(formulae)
    out["for_fable_end_review"] = fable_items(formulae, cands, csc, gaps)

    # ---- remaining self-assertions over the finished output
    listed = {"rp": set(), "sbl": set()}

    def walk(o):
        ok = True
        if isinstance(o, dict):
            for w in ("rp", "sbl"):
                if "count_" + w in o and "verses_" + w in o:
                    vs = o["verses_" + w]
                    ok &= o["count_" + w] == len(vs) and len(set(vs)) == len(vs)
                    listed[w].update(vs)
            if "count" in o and isinstance(o.get("verses"), list):
                ok &= o["count"] == len(o["verses"]) and len(set(o["verses"])) == len(o["verses"])
                listed["rp"].update(v for v in o["verses"] if isinstance(v, str))
            for v in o.values():
                ok &= walk(v)
        elif isinstance(o, list):
            for v in o:
                ok &= walk(v)
        return ok
    A.append(("every count equals the length of its verse list (and no list repeats a verse)", walk(out)))
    for e in formulae.values():
        listed["rp"].update(e["in_pa"]["rp"])
        listed["sbl"].update(e["in_pa"]["sbl"])
    A.append(("every verse listed exists in the witness it is listed for (no SBLGNT list holds 5:4)",
              listed["rp"] <= rset["rp"] and listed["sbl"] <= rset["sbl"] and len(listed["rp"]) > 0
              and "John.5.4" not in listed["sbl"] and all(c["verse"] in rset["rp"] for c in cands)
              and all(c["quote_sbl"] is None for c in cands if c["verse"] not in rset["sbl"])))
    A.append(("every WEB quotation is found byte-exact in John_web_clean.txt",
              all(q and q in wtext for q in web_quotes)
              and all(ln in wtext for ln in g5_ctx)))
    out["self_assertions"] = [{"assertion": n, "holds": bool(ok)} for n, ok in A]
    return out, A


def crosswalk(f):
    c = lambda n: "RP %d / SBLGNT %d" % (f[n]["count_rp"], f[n]["count_sbl"])
    top = [
        ("book", "book", "same role; value 'John'"),
        ("produced_by", "produced_by", "same role and shape"),
        ("witness", "witness", "same role; RP running text of the PA named"),
        ("numbering", "numbering", "now an object: offset zero, not identity, 12 named zones (1Cor: identity, none)"),
        ("numbering_face", "numbering_face", "'WEB', equal to RP; SBLGNT lacks 5:4"),
        ("numbering_face_obligation_on_consumers", "numbering_face_obligation_on_consumers",
         "same role; adds sbl_prints and where the faces part"),
        ("method", "method", "same; adds gapped alternatives, followed_by_punct and the double brackets"),
        ("inputs", "inputs", "same role ({path: sha256})"),
        ("web_format", "web_format", "same role"),
        ("totals", "totals", "same role; verses per witness, sbl_absent, double brackets and the PA added"),
        ("position_census", "position_census", "same role"),
        ("formulae", "formulae", "same role; entries add in_pa, sbl_absent_hits, sbl_hits_with_a_double_bracket_inside"),
        ("paragraph_marks", "paragraph_marks", "same role; adds RP mid-verse pilcrows, G2 distinct counts, G5 without-nb"),
        ("citation_sweep_constants", "citation_sweep_constants",
         "same role; John families, family_role, *_PA_PAIRS, claim_arm_evidence; no TOPIC_MARKER / FRAME keys"),
        ("reading_candidates", "reading_candidates", "same role; John's candidates"),
        ("how_these_are_used", "how_these_are_used", "same role"),
        ("dan_key_crosswalk", "cor_key_crosswalk", "same role, one book on"),
        ("for_fable_end_review", "for_fable_end_review", "same role"),
        ("attribution", "attribution", "same keys"),
        ("self_assertions", "self_assertions", "same role and shape"),
        (None, "gaps", "new: G1, G2, G3, G5 measured"),
        (None, "logic_changes", "new: the builder's differences from 1Cor's, carried in the output"),
    ]
    fam = [
        ("topic_marker (peri_de*, peri_any)", None,
         "no John counterpart: περὶ δέ any position %s, at a sentence start %s" % (c("cor_peri_de"),
                                                                                 c("cor_peri_de_sentence_start"))),
        ("vocative (adelphoi*, agapetoi*)", None,
         "no letter vocative: ἀδελφοί %s (narrative uses, not address)" % c("cor_adelphoi")),
        ("disclosure", None, "no John counterpart: %s" % c("cor_disclosure")),
        ("appeal (parakalo*)", None, "no John counterpart: παρακαλῶ %s" % c("cor_parakalo")),
        ("rhetorical (ouk_oidate*)", None, "οὐκ οἴδατε %s; not a John device family" % c("cor_ouk_oidate")),
        ("citation (gegraptai*, legei*)", "fulfilment / citation families",
         "γέγραπται %s; ἐστὶν γεγραμμένον %s; ἵνα ἡ γραφὴ πληρωθῇ %s" % (c("gegraptai_any"), c("estin_gegrammenon"),
                                                                      c("hina_he_graphe_plerothe"))),
        ("slogan", None, "no John counterpart: %s" % c("cor_panta_exestin")),
        ("tradition", None, "no John counterpart: %s" % c("cor_paredoka_parelabon")),
        ("praise", None, "no John counterpart: ἐπαινῶ %s" % c("cor_epaino")),
        ("frame (prescript, adscript, greeting, thanksgiving, benediction, amen, ego_paulos)",
         "closing_statement family (book end) / amen_any",
         "no epistolary frame: χάρις ὑμῖν καὶ εἰρήνη %s, greetings %s, εὐχαριστῶ %s; ἀμήν outside the double "
         "amen only at %s (amen_any %s, amen_amen_any %s)" % (
             c("cor_grace_peace"), c("cor_greet"), c("cor_eucharisto"),
             ", ".join(sorted(set(f["amen_any"]["verses_rp"]) - set(f["amen_amen_any"]["verses_rp"]), key=vk)),
             c("amen_any"), c("amen_amen_any"))),
        ("question (ti_oun, me_genoito, ti_gar)", None,
         "τί οὖν %s, μὴ γένοιτο %s; not a John device family" % (c("cor_ti_oun"), c("cor_me_genoito"))),
        ("other_marker (touto_de_phemi, idou, charis_to_theo)", "narrator_aside family",
         "ἰδού %s kept as a control; τοῦτο δὲ εἶπεν %s is John's aside" % (c("cor_idou"), c("touto_de_eipen"))),
        ("date_family_control (year/month/day words, first_of_the_week, pentecost, pascha)",
         "festival / day_sequence families", "πάσχα %s; τῇ ἐπαύριον %s" % (c("pascha_any"), c("te_epaurion"))),
    ]
    fields = [
        ("family/gloss/pattern/constraints", "same", "pattern alternatives may carry ' ... ' gaps"),
        ("count_rp/verses_rp/count_sbl/verses_sbl", "same", "SBLGNT lists never hold 5:4"),
        ("witness_disagreements", "witness_disagreements", "excludes the sbl_absent verse"),
        (None, "sbl_absent_hits", "new"), (None, "in_pa", "new"),
        ("sbl_hits_with_a_critical_sign_inside", "same", "plus sbl_hits_with_a_double_bracket_inside"),
        ("substring_reading", "same", "gapped alternatives read as ordered substrings"),
        ("paragraph_overlay", "same", "adds midverse-pilcrow and without-nb counts"),
    ]
    csk = [
        ("TOPIC_MARKER_PAIRS / TOPIC_MARKER_SBL_ONLY_PAIRS", None, "no topic marker in John (see above)"),
        ("BARE_PERI_SENTENCE_START, DISCLOSURE, APPEAL, TRADITION, PRAISE, SLOGAN, THANKSGIVING _PAIRS", None,
         "no John counterpart (cor_control measurements)"),
        ("FRAME_PAIRS / FRAME_IN_BODY_PAIRS / FRAME_edges / FRAME_edges_statement", None, "no epistolary frame"),
        ("DEVICE_NO_ONSET / DEVICE_NO_ONSET_statement", "same", "empty; no John ruling"),
        ("face / face_equals_greek / face_basis", "face / face_equals_rp / face_equals_sbl / face_basis",
         "the Greek face splits: RP equal everywhere, SBLGNT lacks 5:4"),
        ("pairs_taken_from / family_members", "same", "plus family_role"),
        (None, "TRANSITION, FESTIVAL, DAY_SEQUENCE, DOUBLE_AMEN, SIGN_COUNT, EGO_EIMI_*, FULFILMENT, BELOVED_DISCIPLE, "
               "PLACE_CLOSING, SPEECH_CLOSING, CLOSING_STATEMENT (_PAIRS, _SBL_ONLY_PAIRS, _PA_PAIRS)", "new"),
    ]
    return {"top_level": [{"cor_key": a, "john_key": b, "reason": r} for a, b, r in top],
            "formula_families": [{"cor_family": a, "john_key": b, "reason": r} for a, b, r in fam],
            "formula_entry_fields": [{"cor_field": a, "john_field": b, "reason": r} for a, b, r in fields],
            "citation_sweep_constants": [{"cor_key": a, "john_key": b, "reason": r} for a, b, r in csk]}


def fable_items(f, cands, csc, gaps):
    word_dis = sorted({d["verse"] for e in f.values() for d in e["witness_disagreements"]
                       if d["cause"].startswith("wording") and e["family"] != "cor_control"}, key=vk)
    pos_dis = sorted({d["verse"] for e in f.values() for d in e["witness_disagreements"]
                      if d["cause"].startswith("position") and e["family"] != "cor_control"}, key=vk)
    pa_hits = sorted({(r, n) for n, e in f.items() for w in ("rp", "sbl") for r in e["in_pa"][w]
                      if e["family"] != "cor_control"})
    ego_other = sorted(set(f["ego_eimi_any"]["verses_rp"]) - set(f["ego_eimi_absolute"]["verses_rp"])
                       - set(f["ego_eimi_predicate"]["verses_rp"]), key=vk)
    off = sorted({(c["family"], c["verse"]) for c in cands if not c["on_orchestrator_list"]})
    absent = sorted({(c["family"], c["verse"]) for c in cands if c["class"] == "absent_both_witnesses"})
    return [
        {"item": "absolute ἐγώ εἰμι rests on edition punctuation",
         "measurement": "absolute RP %s / SBLGNT %s; predicate RP %s; neither class RP %s" % (
             f["ego_eimi_absolute"]["verses_rp"], f["ego_eimi_absolute"]["verses_sbl"],
             f["ego_eimi_predicate"]["verses_rp"], ego_other),
         "question": "is 'followed by punctuation or verse end' an acceptable test for the absolute class, or must it "
                     "be read from syntax (e.g. a comma before an apposition)?"},
        {"item": "witness disagreements on a hit",
         "measurement": "wording-caused, over John formulae: %s; position-only: %s" % (word_dis, pos_dis),
         "question": "does an RP-only or SBLGNT-only form count for an onset family? (pairs come from RP; SBLGNT-only "
                     "hits are listed apart)"},
        {"item": "hits inside the PA (7:53-8:11)",
         "measurement": "%s; counted on the RP running text and the bracketed SBLGNT text, not PA.csv" % pa_hits,
         "question": "do device hits inside the contested passage count toward a family's constants?"},
        {"item": "G5: the WEB \\nb at 8:1",
         "measurement": json.dumps(gaps["G5"]["measured"]["web_paragraph_starts"]) + "; overlap " +
                        json.dumps(gaps["G5"]["measured"]["overlap_with_rp_pilcrow"]),
         "question": "is a USFM \\nb ('no break') a WEB paragraph start?"},
        {"item": "claim-arm candidate",
         "measurement": json.dumps({k: {x: v[x] for x in ("rp_pairs", "rp_sbl_disagreements", "web_trigger_verses",
                                                          "web_trigger_verses_not_in_pairs",
                                                          "pairs_without_web_trigger")}
                                    for k, v in csc["claim_arm_evidence"].items() if v["web_triggers"]},
                                   ensure_ascii=False),
         "question": "which John family, if any, is closed enough to carry a claim arm as TOPIC_MARKER does in 1Cor?"},
        {"item": "family membership and role labels",
         "measurement": "off-list family hits classified: %s; listed candidates absent in both witnesses: %s" % (
             off, absent),
         "question": "are the FESTIVAL notice set, the closing families and the onset/closing role labels the right "
                     "classes for a DEVICE arm, or plain evidence?"},
        {"item": "model downgrade",
         "measurement": "this inventory was built and self-checked on claude-opus-5-5 as grader_fallback (OW-25)",
         "question": "the Fable end review is the first non-Opus check of these constants"},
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
        return 0 if all(ok for _, ok in res) else 1
    out, A = build(root)
    data = json.dumps(out, ensure_ascii=False, indent=1) + "\n"
    dest = Path(a.out) if a.out else root / "john_device_inventory.json"
    dest.write_bytes(data.encode("utf-8"))
    for n, ok in A:
        print(("PASS " if ok else "FAIL ") + n)
    print("sha256", hashlib.sha256(data.encode("utf-8")).hexdigest())
    return 0 if all(ok for _, ok in A) else 1


if __name__ == "__main__":
    sys.exit(main())
