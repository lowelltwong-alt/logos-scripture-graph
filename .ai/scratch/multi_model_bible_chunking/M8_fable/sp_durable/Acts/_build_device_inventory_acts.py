#!/usr/bin/env python3
"""_build_device_inventory_acts.py - Acts Phase 0, lane D: the device inventory (attempt acts_p0_device_inventory_a1).

Counts the book's own structural signals on Greek skeletons, in both Greek witnesses (Robinson-Pierpont primary,
SBLGNT secondary, OW-31): recurring formulae and the paragraph marks they fall against. It decides no boundary and
makes no text-critical choice.

Usage (installable at SP/Acts; reads its sibling files, imports tools/acts_lib.py by exact path):
  python -B _build_device_inventory_acts.py [--root DIR] [--out FILE]
  python -B _build_device_inventory_acts.py --selftest [--root DIR]
Defaults: --root is this file's directory; --out is <root>/acts_device_inventory.json.
It writes nothing unless every self-assertion holds; it then prints the failures and exits 1.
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
BOOK = "Acts"
INPUTS = ["Acts_rp.txt", "Acts_sbl.txt", "Acts_web_clean.txt", "pmarks_Acts.json", "web_greek_offset_map.json",
          "verse_inventory.json", "web_greek_verse_check.json", "tools/acts_lib.py",
          "../../greek_substrate/tools/greek_lib.py"]
PRODUCED_BY = {"attempt_id": "acts_p0_device_inventory_a1", "execution_id": "acts_p0_device_inventory_a1#e1",
               "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25)",
               "statement": "a recorded downgrade from the OW-13 grader model, not an equivalence (grader_models.v1.json)"}
SIGNS = "⸀⸁⸂⸃"
GLUE = ""                      # a non-separator (category Co) stand-in for a glued sign
GLUE_MAP = {ord(c): GLUE for c in SIGNS}
GAP = 4                              # words allowed between two segments of a gapped pattern ("…")
VI_MAX = 2                           # verse_initial: the hit starts at word index 0..2
ZONE_KINDS = ["web_empty_marker", "absent_in_sbl", "rp_separate_file_only", "rp_alternate_file_differs",
              "sbl_renumbered"]
G = None                             # acts_lib, bound by bind()
ELISION = ""

LOGIC_CHANGES = [
    {"change": "acts_lib is bound in place of rom_lib (exact path, importlib; sys.path never changed), and greek_lib is "
               "checked to be the one at root/../../greek_substrate/tools",
     "reason": "book library; same no-sys.path rule"},
    {"change": "the doxology zone (in_doxology, doxology_hits) is replaced by in_zones / zone_hits over the nine "
               "numbering zones of five kinds read from web_greek_offset_map.json",
     "reason": "Acts has no contested closing passage; its numbering exceptions are 8:37, 15:34, 24:7 (WEB empty "
               "markers), 24:7 (RP separate file only), 24:6 and 24:8 (RP alternate file differs), 19:41 (SBLGNT "
               "renumbered into its 19:40) and 24:7, 28:29 (absent in SBLGNT)"},
    {"change": "SBLGNT hits are attributed to the WEB face through the renumbering seam: a hit in SBLGNT 19:40 whose "
               "first word lies in the words WEB and RP number 19:41 is compared with RP 19:41; verses_sbl keeps "
               "SBLGNT's own number (19:40) and counts that verse once",
     "reason": "gap G5; Romans had no renumbered verse"},
    {"change": "RP's separate-file verse 24:7 is counted in RP lists only and kept off every WEB-face constant "
               "(rp_separate_file_hits instead of a *_PAIRS key)",
     "reason": "gaps G4 and G6; WEB prints only an empty marker there and SBLGNT prints nothing"},
    {"change": "matching runs on greek_lib.skeleton word tokens that carry their character span in the witness text "
               "(the join of the token skeletons is asserted equal to greek_lib.skeleton of every verse), so every hit "
               "has an exact span in the witness bytes",
     "reason": "gap G7 places each hit against the mid-verse pilcrow positions; quotations are sliced from those "
               "spans and collated at byte tier"},
    {"change": "a gap token (…) lets up to 4 words stand between two pattern segments; only control formulae use it",
     "reason": "the growth notice and the resurrection formula vary in word order; measured as controls, never as "
               "constants"},
    {"change": "a verse_initial constraint (the hit starts at word 0-2 with no punctuation before it) replaces "
               "Romans' followed_by_punct",
     "reason": "the brief asks for μὲν οὖν at a verse start; μέν οὖν is postpositive"},
    {"change": "paragraph_marks carry the RP mid-verse pilcrows with their recorded offsets converted to stored-text "
               "positions (offset minus the pilcrow characters removed earlier in the verse), each asserted to fall at "
               "a word start",
     "reason": "gap G7"},
    {"change": "three WEB empty markers (8:37, 15:34, 24:7) are handled, with an assertion that no verse printed by no "
               "witness stands in any list and that 24:7 stands in RP lists only",
     "reason": "gap G4; Romans had one (16:25)"},
    {"change": "the john_control and cor_control sets are not run; a romans_control set measures each Romans family "
               "on Acts for the crosswalk",
     "reason": "the brief asks for the measurement that shows a Romans family has no Acts counterpart"},
    {"change": "the RP/SBLGNT differing-verse set (689) and the SBLGNT sign-verse set (677) are recomputed from the "
               "witness texts and asserted equal to pmarks_Acts.json",
     "reason": "the brief states them as measured facts to verify"},
    {"change": "WEB quotations are sliced from single raw lines of Acts_web_clean.txt and asserted byte-exact in it",
     "reason": "a slice of the folded text can cross a line join and so not stand in the file"},
    {"change": "nothing is written when a self-assertion fails",
     "reason": "installed at SP/Acts, a failing run must not overwrite a good inventory beside it"},
]


def bind(root):
    global G, ELISION
    path = (root / "tools" / "acts_lib.py").resolve()
    have = sys.modules.get("acts_lib")
    if have is not None and Path(have.__file__).resolve() != path:
        raise SystemExit("acts_lib already bound to %s, not %s" % (have.__file__, path))
    if have is None:
        spec = importlib.util.spec_from_file_location("acts_lib", path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["acts_lib"] = mod
        spec.loader.exec_module(mod)
        have = mod
    want_g = (root / ".." / ".." / "greek_substrate" / "tools" / "greek_lib.py").resolve()
    if Path(have.g.__file__).resolve() != want_g:
        raise SystemExit("greek_lib bound to %s, not %s" % (have.g.__file__, want_g))
    G = have
    ELISION = have.g.ELISION
    return have


def F(name, family, alts, gloss, **opt):
    return {"name": name, "family": family, "alts": alts, "gloss": gloss, **opt}


# ------------------------------------------------------------------ formulae (skeleton words; alternatives listed)
FORMULAE = [
    # speech addresses
    F("andres_adelphoi", "speech_address", ["ανδρεσ αδελφοι"], "ἄνδρες ἀδελφοί 'brothers' (includes the καὶ πατέρες form)"),
    F("andres_adelphoi_kai_pateres", "speech_address", ["ανδρεσ αδελφοι και πατερεσ"], "ἄνδρες ἀδελφοὶ καὶ πατέρες"),
    F("andres_israelitai", "speech_address", ["ανδρεσ ισραηλιται"], "ἄνδρες Ἰσραηλῖται 'men of Israel'"),
    F("andres_ioudaioi", "speech_address", ["ανδρεσ ιουδαιοι"], "ἄνδρες Ἰουδαῖοι"),
    F("andres_galilaioi", "speech_address", ["ανδρεσ γαλιλαιοι"], "ἄνδρες Γαλιλαῖοι"),
    F("andres_athenaioi", "speech_address", ["ανδρεσ αθηναιοι"], "ἄνδρες Ἀθηναῖοι"),
    F("andres_ephesioi", "speech_address", ["ανδρεσ εφεσιοι"], "ἄνδρες Ἐφέσιοι (added by this lane; measured)"),
    F("akousate_mou", "speech_address", ["ακουσατε μου"], "ἀκούσατέ μου 'hear me'"),
    F("andres_any", "speech_address_control", ["ανδρεσ"], "ἄνδρες, any case use (control)"),
    F("akousate_any", "speech_address_control", ["ακουσατε"], "ἀκούσατε, any (control)"),
    F("adelphoi_any", "speech_address_control", ["αδελφοι"], "ἀδελφοί, any (control)"),
    # growth and summary notices
    F("logos_euxanen", "growth_notice", ["ο λογοσ του θεου ηυξανεν", "ο δε λογοσ του θεου ηυξανεν",
                                         "ο λογοσ του κυριου ηυξανεν", "ο δε λογοσ του κυριου ηυξανεν"],
      "ὁ (δὲ) λόγος τοῦ θεοῦ / τοῦ κυρίου ηὔξανεν 'the word of God / of the Lord grew'"),
    F("euxanen_any", "growth_notice_control", ["ηυξανεν"], "ηὔξανεν, any (control)"),
    F("logos_gap_euxanen", "growth_notice_control", ["λογοσ … ηυξανεν"],
      "λόγος with up to 4 words before ηὔξανεν, either order of the genitive (control)"),
    F("hai_men_oun_ekklesiai", "summary_notice", ["αι μεν ουν εκκλησιαι"], "αἱ μὲν οὖν ἐκκλησίαι"),
    F("he_men_oun_ekklesia", "summary_notice", ["η μεν ουν εκκλησια"], "ἡ μὲν οὖν ἐκκλησία (the singular)"),
    F("prosetethesan", "summary_notice", ["προσετεθησαν"], "προσετέθησαν 'were added'"),
    F("prosetithento", "summary_notice", ["προσετιθεντο"], "προσετίθεντο 'were being added'"),
    F("prosetethe", "summary_notice", ["προσετεθη"], "προσετέθη 'was added'"),
    F("eplethuneto", "summary_notice", ["επληθυνετο"], "ἐπληθύνετο 'was multiplied'"),
    F("eplethunonto", "summary_notice", ["επληθυνοντο"], "ἐπληθύνοντο (plural)"),
    F("eperisseuon", "summary_notice", ["επερισσευον"], "ἐπερίσσευον 'increased'"),
    # narrative transitions
    F("egeneto_de", "narrative_transition", ["εγενετο δε"], "ἐγένετο δέ 'and it happened'"),
    F("kai_egeneto", "narrative_transition_control", ["και εγενετο"], "καὶ ἐγένετο (control)"),
    F("en_de_tais_hemerais_tautais", "narrative_transition", ["εν δε ταισ ημεραισ ταυταισ"],
      "ἐν δὲ ταῖς ἡμέραις ταύταις 'in these days'"),
    F("en_tais_hemerais_tautais", "narrative_transition_control", ["εν ταισ ημεραισ ταυταισ"],
      "ἐν ταῖς ἡμέραις ταύταις without δέ (control)"),
    F("men_oun_verse_initial", "narrative_transition", ["μεν ουν"], "μὲν οὖν at a verse start", verse_initial=True),
    F("men_oun_any", "narrative_transition_control", ["μεν ουν"], "μὲν οὖν, anywhere (control)"),
    F("tauta_eipon", "narrative_transition", ["ταυτα ειπων"], "ταῦτα εἰπών 'having said these things'"),
    F("touto_eipon", "narrative_transition_control", ["τουτο ειπων"], "τοῦτο εἰπών (control)"),
    F("te_epiouse", "narrative_transition", ["τη επιουση", "τη δε επιουση", "τη τε επιουση"],
      "τῇ (δὲ / τε) ἐπιούσῃ 'on the next day'"),
    F("epiouse_any", "narrative_transition_control", ["επιουση"], "ἐπιούσῃ, any (control)"),
    F("te_epaurion", "narrative_transition", ["τη επαυριον", "τη δε επαυριον"], "τῇ (δὲ) ἐπαύριον 'on the morrow'"),
    F("epaurion_any", "narrative_transition_control", ["επαυριον"], "ἐπαύριον, any (control)"),
    # citation formulae
    F("kathos_gegraptai", "citation", ["καθωσ γεγραπται"], "καθὼς γέγραπται 'as it is written'"),
    F("gegraptai_gar", "citation", ["γεγραπται γαρ"], "γέγραπται γάρ 'for it is written'"),
    F("to_eiremenon_dia_tou_prophetou", "citation", ["το ειρημενον δια του προφητου"],
      "τὸ εἰρημένον διὰ τοῦ προφήτου 'what was spoken through the prophet'"),
    F("dabid_gar_legei", "citation", ["δαβιδ γαρ λεγει", "δαυιδ γαρ λεγει"],
      "Δαβὶδ (RP) / Δαυὶδ (SBLGNT) γὰρ λέγει 'for David says'"),
    F("kalos_to_pneuma_elalesen", "citation", ["καλωσ το πνευμα το αγιον ελαλησεν"],
      "καλῶς τὸ πνεῦμα τὸ ἅγιον ἐλάλησεν 'the Holy Spirit spoke rightly'"),
    F("kathos_ho_prophetes_legei", "citation", ["καθωσ ο προφητησ λεγει"], "καθὼς ὁ προφήτης λέγει (added; measured)"),
    F("legei_de_autos", "citation", ["λεγει δε αυτοσ"], "λέγει δὲ αὐτός 'but he says' (added; measured)"),
    F("en_heteroi_legei", "citation", ["εν ετερω λεγει"], "ἐν ἑτέρῳ λέγει 'he says in another' (added; measured)"),
    F("gegraptai_any", "citation_control", ["γεγραπται"], "γέγραπται, any (control)"),
    F("to_eiremenon_any", "citation_control", ["το ειρημενον"], "τὸ εἰρημένον, any (control)"),
    F("dabid_any", "citation_control", ["δαβιδ", "δαυιδ"], "David, either spelling (control)"),
    # Spirit, witness and resurrection formulae
    F("plestheis_pneumatos_hagiou", "spirit_witness", ["πλησθεισ πνευματοσ αγιου"], "πλησθεὶς πνεύματος ἁγίου"),
    F("eplesthesan_pneumatos_hagiou", "spirit_witness", ["επλησθησαν παντεσ πνευματοσ αγιου",
                                                          "επλησθησαν απαντεσ πνευματοσ αγιου",
                                                          "επλησθησαν πνευματοσ αγιου"],
      "ἐπλήσθησαν (πάντες / ἅπαντες) πνεύματος ἁγίου"),
    F("pneumatos_hagiou_any", "spirit_witness_control", ["πνευματοσ αγιου"], "πνεύματος ἁγίου, any (control)"),
    F("martyres", "spirit_witness", ["μαρτυρεσ"], "μάρτυρες 'witnesses' (nominative plural only)"),
    F("martys_other_forms", "spirit_witness_control", ["μαρτυσ", "μαρτυρα", "μαρτυρασ", "μαρτυρων", "μαρτυσιν",
                                                        "μαρτυρι"], "μάρτυς in its other forms (control)"),
    F("hon_ho_theos_egeiren", "spirit_witness", ["ον ο θεοσ ηγειρεν"], "ὃν ὁ θεὸς ἤγειρεν 'whom God raised'"),
    F("hon_de_ho_theos_egeiren", "spirit_witness", ["ον δε ο θεοσ ηγειρεν"], "ὃν δὲ ὁ θεὸς ἤγειρεν"),
    F("ho_theos_egeiren", "spirit_witness", ["ο θεοσ ηγειρεν", "ο δε θεοσ ηγειρεν"],
      "ὁ (δὲ) θεὸς ἤγειρεν, any antecedent (includes the ὃν forms)"),
    F("hon_ho_theos_anestesen", "spirit_witness", ["ον ο θεοσ ανεστησεν"], "ὃν ὁ θεὸς ἀνέστησεν"),
    F("anestesen_ho_theos", "spirit_witness", ["ανεστησεν ο θεοσ"], "ἀνέστησεν ὁ θεός"),
    F("theos_gap_egeiren", "spirit_witness_control", ["θεοσ … ηγειρεν"], "θεός with up to 4 words before ἤγειρεν "
      "(control)"),
    F("egeiren_any", "spirit_witness_control", ["ηγειρεν"], "ἤγειρεν, any (control)"),
    F("anestesen_any", "spirit_witness_control", ["ανεστησεν"], "ἀνέστησεν, any (control)"),
    # vision and angel notices
    F("en_horamati", "vision_angel", ["εν οραματι"], "ἐν ὁράματι 'in a vision'"),
    F("horama_forms", "vision_angel_control", ["οραμα", "οραματι", "οραματοσ", "οραματα", "οραματων"],
      "ὅραμα, any form (control)"),
    F("angelos_kyriou", "vision_angel", ["αγγελοσ κυριου"], "ἄγγελος κυρίου 'an angel of the Lord'"),
    F("angelos_tou_theou", "vision_angel", ["αγγελοσ του θεου"], "ἄγγελος τοῦ θεοῦ (added; measured)"),
    F("angelos_any", "vision_angel_control", ["αγγελοσ"], "ἄγγελος nominative, any (control)"),
    # Romans' families measured on Acts (for the crosswalk)
    F("rom_ti_oun_eroumen", "romans_control", ["τι ουν ερουμεν"], "Romans' diatribe question"),
    F("rom_ereis_oun", "romans_control", ["ερεισ ουν"], "Romans' objector"),
    F("rom_me_genoito", "romans_control", ["μη γενοιτο"], "Romans' diatribe answer"),
    F("rom_o_anthrope", "romans_control", ["ω ανθρωπε"], "Romans' apostrophe"),
    F("rom_paulos_doulos", "romans_control", ["παυλοσ δουλοσ"], "Romans' prescript"),
    F("rom_charis_hymin", "romans_control", ["χαρισ υμιν"], "Romans' salutation"),
    F("rom_eucharisto", "romans_control", ["ευχαριστω"], "Romans' thanksgiving"),
    F("rom_chairein", "romans_control", ["χαιρειν"], "the letter greeting χαίρειν (Acts' embedded letters)"),
    F("rom_ou_thelo_agnoein", "romans_control", ["ου θελω υμασ αγνοειν", "ου θελω δε υμασ αγνοειν",
                                                 "ου γαρ θελω υμασ αγνοειν"], "Romans' disclosure"),
    F("rom_parakalo", "romans_control", ["παρακαλω"], "Romans' appeal verb"),
    F("rom_elthein_pros_hymas", "romans_control", ["ελθειν προσ υμασ"], "Romans' travel notice"),
    F("rom_synistemi", "romans_control", ["συνιστημι"], "Romans' commendation"),
    F("rom_aspasasthe", "romans_control", ["ασπασασθε"], "Romans' greeting"),
    F("rom_grace_benediction", "romans_control", ["η χαρισ του κυριου"], "Romans' grace benediction"),
    F("rom_theos_tes_eirenes", "romans_control", ["ο θεοσ τησ ειρηνησ"], "Romans' peace benediction"),
    F("rom_ara_oun", "romans_control", ["αρα ουν"], "Romans' inferential"),
    F("rom_dia_touto", "romans_control", ["δια τουτο"], "Romans' inferential"),
    F("rom_nyni_de", "romans_control", ["νυνι δε"], "Romans' transition"),
    F("rom_nyn_de", "romans_control", ["νυν δε"], "Romans' transition control"),
    F("rom_ou_monon_de", "romans_control", ["ου μονον δε"], "Romans' transition"),
    F("rom_amen", "romans_control", ["αμην"], "Romans' doxology amen"),
    F("rom_eis_tous_aionas", "romans_control", ["εισ τουσ αιωνασ"], "Romans' doxology"),
]
FSPEC = {f["name"]: f for f in FORMULAE}

CONST_FAMILIES = [
    ("SPEECH_ADDRESS", "onset_candidate", ["andres_adelphoi", "andres_israelitai", "andres_ioudaioi",
                                           "andres_galilaioi", "andres_athenaioi", "andres_ephesioi", "akousate_mou"]),
    ("GROWTH_NOTICE", "closing_candidate", ["logos_euxanen"]),
    ("SUMMARY_NOTICE", "closing_candidate", ["hai_men_oun_ekklesiai", "he_men_oun_ekklesia", "prosetethesan",
                                             "prosetithento", "prosetethe", "eplethuneto", "eplethunonto",
                                             "eperisseuon"]),
    ("NARRATIVE_TRANSITION", "onset_candidate", ["egeneto_de", "en_de_tais_hemerais_tautais",
                                                 "men_oun_verse_initial", "tauta_eipon", "te_epiouse",
                                                 "te_epaurion"]),
    ("CITATION", "onset_candidate", ["kathos_gegraptai", "gegraptai_gar", "to_eiremenon_dia_tou_prophetou",
                                     "dabid_gar_legei", "kalos_to_pneuma_elalesen", "kathos_ho_prophetes_legei",
                                     "legei_de_autos", "en_heteroi_legei"]),
    ("SPIRIT_FILLING", "evidence", ["plestheis_pneumatos_hagiou", "eplesthesan_pneumatos_hagiou"]),
    ("WITNESS", "evidence", ["martyres"]),
    ("RESURRECTION_KERYGMA", "evidence", ["hon_ho_theos_egeiren", "hon_de_ho_theos_egeiren", "ho_theos_egeiren",
                                          "hon_ho_theos_anestesen", "anestesen_ho_theos"]),
    ("VISION", "evidence", ["en_horamati"]),
    ("ANGEL", "evidence", ["angelos_kyriou", "angelos_tou_theou"]),
]
WEB_TRIGGERS = {"SPEECH_ADDRESS": ["Brothers", "Men of Israel", "men of Israel", "men of Judea", "men of Galilee",
                                   "men of Athens", "men of Ephesus", "listen to me"],
                "GROWTH_NOTICE": ["word of God increased", "word of God grew", "word of the Lord was growing",
                                  "word of the Lord grew"],
                "SUMMARY_NOTICE": ["were added", "multiplied", "increased in number"],
                "NARRATIVE_TRANSITION": ["It happened", "In these days", "in these days", "When he had said this",
                                         "When he had said these things", "next day", "following day"],
                "CITATION": ["it is written", "It is written", "spoken through the prophet", "David says",
                             "spoke rightly"],
                "SPIRIT_FILLING": ["filled with the Holy Spirit"], "WITNESS": ["witnesses"],
                "RESURRECTION_KERYGMA": ["God raised"], "VISION": ["in a vision"],
                "ANGEL": ["angel of the Lord", "angel of God"]}

# the orchestrator's reading candidates (classified, not trusted): family, label, refs, member formulae, WEB keywords
CANDIDATES = [
    ("SPEECH_ADDRESS", "ἄνδρες ἀδελφοί", "1:16 2:29 2:37 7:2 13:15 13:26 13:38 15:7 15:13 22:1 23:1 23:6 28:17",
     ["andres_adelphoi"], ["Brothers", "brothers"]),
    ("SPEECH_ADDRESS", "ἄνδρες Ἰσραηλῖται", "2:22 3:12 5:35 13:16 21:28", ["andres_israelitai"], ["Israel"]),
    ("GROWTH_NOTICE", "the growth notice", "6:7 12:24 19:20", ["logos_euxanen"], ["word of"]),
    ("SUMMARY_NOTICE", "the summary notices", "2:41-47 4:32-35 5:12-16 9:31 16:5 28:30-31",
     ["hai_men_oun_ekklesiai", "he_men_oun_ekklesia", "prosetethesan", "prosetithento", "prosetethe", "eplethuneto",
      "eplethunonto", "eperisseuon", "logos_euxanen"], ["added", "multiplied", "increased"]),
    ("NARRATIVE_TRANSITION", "ἐν δὲ ταῖς ἡμέραις ταύταις", "1:15 6:1 11:27", ["en_de_tais_hemerais_tautais"],
     ["these days"]),
    ("RESURRECTION_KERYGMA", "ὃν ὁ θεὸς ἤγειρεν", "2:24 2:32 3:15 4:10 5:30 10:40 13:30 13:37",
     ["hon_ho_theos_egeiren"], ["raised"]),
    ("WITNESS", "μάρτυρες", "1:8 2:32 3:15 5:32 10:39 10:41 13:31", ["martyres"], ["witnesses"]),
    ("VISION", "ἐν ὁράματι", "9:10 9:12 10:3 11:5 16:9 18:9", ["en_horamati"], ["vision"]),
    ("CITATION", "the citation formulae", "1:20 2:16 2:25 2:34 7:42 13:33 15:15 28:25",
     ["kathos_gegraptai", "gegraptai_gar", "to_eiremenon_dia_tou_prophetou", "dabid_gar_legei",
      "kalos_to_pneuma_elalesen", "kathos_ho_prophetes_legei", "legei_de_autos", "en_heteroi_legei"],
     ["written", "spoken", "says", "spoke"]),
]
WE_SECTIONS = ["Acts.16.10-17", "Acts.20.5-15", "Acts.21.1-18", "Acts.27.1-28.16"]

ROM_TOP = [("book", "book", "same"), ("produced_by", "produced_by", "same shape"),
           ("witness", "witness", "same: RP primary, SBLGNT secondary (OW-31), WEB the English face"),
           ("numbering", "numbering", "nine zones of five kinds replace Romans' four"),
           ("numbering_face", "numbering_face", "WEB"),
           ("numbering_face_obligation_on_consumers", "numbering_face_obligation_on_consumers", "same role"),
           ("method", "method", "same role"), ("inputs", "inputs", "Acts' sibling files"),
           ("web_format", "web_format", "three empty markers"), ("totals", "totals", "adds every zone kind"),
           ("position_census", "position_census", "same classes, per witness"),
           ("formulae", "formulae", "Acts' own formula set"),
           ("paragraph_marks", "paragraph_marks", "adds the RP mid-verse stored-text positions (G7)"),
           ("citation_sweep_constants", "citation_sweep_constants", "same consumer contract"),
           ("reading_candidates", "reading_candidates", "same classes plus present_sbl_only"),
           ("how_these_are_used", "how_these_are_used", "same role"),
           ("john_key_crosswalk", "romans_key_crosswalk", "the predecessor book is Romans"),
           ("for_fable_end_review", "for_fable_end_review", "same shape"),
           ("gaps", "gaps", "Acts' own gaps G3-G7"), ("logic_changes", "logic_changes", "same shape"),
           ("attribution", "attribution", "same"), ("self_assertions", "self_assertions", "same shape")]
ROM_FAMILIES = [
    ("diatribe_question", None, ["rom_ti_oun_eroumen"]), ("diatribe_question_control", None, ["rom_ti_oun_eroumen"]),
    ("diatribe_objector", None, ["rom_ereis_oun"]), ("diatribe_answer", None, ["rom_me_genoito"]),
    ("apostrophe", None, ["rom_o_anthrope"]), ("apostrophe_control", None, ["rom_o_anthrope"]),
    ("epistolary_frame", None, ["rom_paulos_doulos", "rom_charis_hymin", "rom_eucharisto", "rom_chairein"]),
    ("epistolary_frame_control", None, ["rom_eucharisto"]), ("disclosure", None, ["rom_ou_thelo_agnoein"]),
    ("appeal", None, ["rom_parakalo"]), ("appeal_control", None, ["rom_parakalo"]),
    ("travel_notice", None, ["rom_elthein_pros_hymas"]), ("commendation", None, ["rom_synistemi"]),
    ("greeting", None, ["rom_aspasasthe"]), ("benediction", None, ["rom_grace_benediction", "rom_theos_tes_eirenes"]),
    ("benediction_control", None, ["rom_theos_tes_eirenes"]),
    ("citation", "citation", ["kathos_gegraptai", "gegraptai_gar"]),
    ("citation_control", "citation_control", ["gegraptai_any"]),
    ("inferential", None, ["rom_ara_oun", "rom_dia_touto"]),
    ("transition", "narrative_transition", ["rom_nyni_de", "rom_ou_monon_de"]),
    ("transition_control", "narrative_transition_control", ["rom_nyn_de"]),
    ("vocative", "speech_address", ["andres_adelphoi", "adelphoi_any"]),
    ("doxology_amen", None, ["rom_amen"]), ("doxology", None, ["rom_eis_tous_aionas"]),
    ("doxology_control", None, ["rom_eis_tous_aionas"]), ("john_control", None, []), ("cor_control", None, []),
]
ROM_CSC_FAMILIES = {"DIATRIBE_QUESTION": None, "DIATRIBE_OBJECTOR": None, "ME_GENOITO": None, "APOSTROPHE": None,
                    "APPEAL": None, "DISCLOSURE": None, "VOCATIVE": "SPEECH_ADDRESS", "CITATION": "CITATION",
                    "INFERENTIAL": None, "NYNI_DE": None, "OU_MONON_DE": None, "PRESCRIPT": None,
                    "THANKSGIVING": None, "TRAVEL": None, "COMMENDATION": None, "GREETING": None,
                    "GRACE_BENEDICTION": None, "PEACE_BENEDICTION": None, "DOXOLOGY": None, "DOXOLOGY_AMEN": None}
ROM_CSC_META = ["face", "face_equals_rp", "face_equals_sbl", "face_basis", "pairs_taken_from",
                "family_membership_notes", "family_members", "family_role", "family_role_statement",
                "DEVICE_NO_ONSET", "DEVICE_NO_ONSET_statement", "claim_arm_evidence",
                "claim_arm_candidates_measured_clean", "claim_arm_statement"]
ROM_FIELDS = [("family", "family"), ("gloss", "gloss"), ("pattern", "pattern"), ("constraints", "constraints"),
              ("count_rp", "count_rp"), ("verses_rp", "verses_rp"), ("count_sbl", "count_sbl"),
              ("verses_sbl", "verses_sbl"), ("witness_disagreements", "witness_disagreements"),
              ("sbl_absent_hits", "in_zones"), ("in_doxology", "in_zones"), ("positions_rp", "positions_rp"),
              ("positions_sbl", "positions_sbl"), ("quotes_rp", "quotes_rp"), ("quotes_sbl", "quotes_sbl"),
              ("substring_reading", "substring_reading"), ("paragraph_overlay", "marks_rp")]


# ------------------------------------------------------------------ tokens and matching
def vk(r):
    _, c, v = r.split(".")
    return (int(c), int(v))


def ref(k):
    return "%s.%d.%d" % (BOOK, k[0], k[1])


def _sep(ch):
    return ch not in ELISION and unicodedata.category(ch)[0] in "PSZ"


def tokens(text):
    """[(start, end, skeleton_word)] over the witness text; the skeleton words join to greek_lib.skeleton(text)."""
    out, i, n = [], 0, len(text)
    while i < n:
        if _sep(text[i]):
            i += 1
            continue
        j = i
        while j < n and not _sep(text[j]):
            j += 1
        for w in G.skeleton(text[i:j]).split():
            out.append((i, j, w))
        i = j
    return out


def prep(texts, glued=False):
    out = {}
    for k, t in texts.items():
        tt = t.translate(GLUE_MAP) if glued else t
        out[k] = (tt, tokens(tt))
    return out


def words(p):
    return [w for _, _, w in p[1]]


def segs(alt):
    out, cur = [], []
    for w in alt.split():
        if w == "…":
            out.append(cur)
            cur = []
        else:
            cur.append(w)
    out.append(cur)
    return out


def match_at(ws, i, sg):
    first = sg[0]
    if ws[i:i + len(first)] != first:
        return None
    end = i + len(first)
    for seg in sg[1:]:
        found = None
        for k in range(end, min(end + GAP, len(ws) - len(seg)) + 1):
            if ws[k:k + len(seg)] == seg:
                found = k
                break
        if found is None:
            return None
        end = found + len(seg)
    return end


def _no_punct_before(text, cs):
    return not any(unicodedata.category(c)[0] == "P" and c not in ELISION and c not in SIGNS for c in text[:cs])


def find_hits(spec, text, toks):
    ws = [w for _, _, w in toks]
    hits = set()
    for alt in spec["alts"]:
        sg = segs(alt)
        for i in range(len(ws)):
            e = match_at(ws, i, sg)
            if e is None:
                continue
            if spec.get("verse_initial") and not (i <= VI_MAX and _no_punct_before(text, toks[i][0])):
                continue
            hits.add((i, e, toks[i][0], toks[e - 1][1]))
    return sorted(hits)


def run(spec, P):
    out = {}
    for k in sorted(P):
        h = find_hits(spec, P[k][0], P[k][1])
        if h:
            out[k] = h
    return out


def evaluate(spec, PR, PS, PSG, ctx):
    hr, hs, hg = run(spec, PR), run(spec, PS), run(spec, PSG)
    rp_face = set(hr)
    sbl_face, straddle, host_part = {}, [], []
    for k, h in hs.items():
        if k in ctx["renum"]:
            seam, moved = ctx["renum"][k]
            for (i, e, _, _) in h:
                if i >= seam:
                    sbl_face.setdefault(moved, k)
                else:
                    sbl_face.setdefault(k, k)
                    host_part.append(k)
                    if e > seam:
                        straddle.append(k)
        else:
            sbl_face.setdefault(k, k)
    dis, absent = [], []
    for r in sorted(rp_face | set(sbl_face)):
        a, b = r in rp_face, r in sbl_face
        if a == b:
            continue
        if a and r in ctx["sbl_absent"]:
            absent.append(r)
            continue
        dis.append(r)
    return {"hr": hr, "hs": hs, "hg": hg, "rp_face": rp_face, "sbl_face": sbl_face, "dis": dis, "absent": absent,
            "straddle": sorted(set(straddle)), "host_part": sorted(set(host_part))}


def quote(text, hit):
    return text[hit[2]:hit[3]]


def hit_position(text, hit):
    i, _, cs, _ = hit
    if i == 0:
        return "verse_initial"
    j = cs - 1
    while j >= 0 and (text[j] == " " or text[j] in SIGNS):
        j -= 1
    if j >= 0 and unicodedata.category(text[j])[0] == "P" and text[j] not in ELISION:
        return "after_punctuation"
    return "internal"


def pos_census(h, P):
    c = {"verse_initial": 0, "after_punctuation": 0, "internal": 0}
    for k, hits in h.items():
        for hit in hits:
            c[hit_position(P[k][0], hit)] += 1
    return c


def substring_hits(spec, P):
    alts = [a for a in spec["alts"] if "…" not in a]
    if len(alts) != len(spec["alts"]):
        return None
    return {k for k, p in P.items() if any(a in " ".join(words(p)) for a in alts)}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ------------------------------------------------------------------ WEB raw lines (for byte-exact WEB quotations)
def parse_web_raw(raw, web_empty):
    lines_of, ch, last = {}, None, None
    st = {"verse_lines": 0, "empty_marker_lines": [], "continuation_lines": 0, "pilcrow_lines": 0,
          "chapter_banners": 0, "blank_lines": 0, "v_lines_total": 0}
    for line in raw.split("\n"):
        if line.startswith("===== ACTS "):
            ch = int(line.split()[2])
            st["chapter_banners"] += 1
        elif line.startswith("[v] "):
            st["v_lines_total"] += 1
            n, text = (line[4:].split(" ", 1) + [""])[:2]
            k = (ch, int(n))
            if k in web_empty:
                st["empty_marker_lines"].append({"verse": ref(k), "line": line})
                last = None
                continue
            st["verse_lines"] += 1
            last = k
            lines_of[k] = [text]
        elif line == "":
            st["blank_lines"] += 1
        elif line == "¶":
            st["pilcrow_lines"] += 1
        else:
            st["continuation_lines"] += 1
            lines_of[last].append(line)
    return lines_of, st


def web_quote(lines, keys):
    for line in lines:
        for kw in keys:
            i = line.find(kw)
            if i >= 0:
                s = max(0, i - 30)
                if s > 0:
                    s = line.index(" ", s) + 1 if " " in line[s:i] else i
                e = min(len(line), i + len(kw) + 30)
                if e < len(line):
                    sp = line.rfind(" ", i + len(kw), e)
                    e = sp if sp > 0 else i + len(kw)
                return line[s:e].strip(), kw
    line = lines[0]
    e = min(len(line), 60)
    if e < len(line):
        sp = line.rfind(" ", 0, e)
        e = sp if sp > 0 else e
    return line[:e].strip(), None


# ------------------------------------------------------------------ the build
def _json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def build(root):
    A = bind(root)
    S = []

    def check(name, cond):
        S.append({"assertion": name, "result": bool(cond)})
        return bool(cond)

    W = A.load_witnesses()
    rp, sbl, web = W["rp"], W["sbl"], W["web"]
    pm = A.load_pmarks()
    om = _json(root / "web_greek_offset_map.json")
    vi = _json(root / "verse_inventory.json")
    vc = _json(root / "web_greek_verse_check.json")
    raw = (root / "Acts_web_clean.txt").read_text(encoding="utf-8")
    WEBV, RPV, SBLV = A.WEB_VERSES, A.RP_VERSES, A.SBL_VERSES
    chapters = sorted({c for c, _ in RPV})

    # ---------------- numbering
    check("28 chapters on every face (acts_lib.VERSE_COUNT, RP, SBLGNT, WEB)",
          chapters == list(range(1, 29)) and sorted(A.VERSE_COUNT) == chapters
          and sorted({c for c, _ in SBLV}) == chapters and sorted({c for c, _ in WEBV}) == chapters)
    check("1004 WEB verses, 1005 RP verses, 1002 SBLGNT verses (acts_lib.WEB_VERSES, RP_VERSES, SBL_VERSES)",
          (len(WEBV), len(RPV), len(SBLV)) == (1004, 1005, 1002))
    check("the loaded witnesses equal acts_lib's verse sets (web = WEB_VERSES, rp = RP_VERSES, sbl = SBL_VERSES)",
          set(web) == WEBV and set(rp) == RPV and set(sbl) == SBLV)
    check("NONE_PRINTS is {8:37, 15:34} and no witness prints either",
          A.NONE_PRINTS == {(8, 37), (15, 34)} and not (A.NONE_PRINTS & (WEBV | RPV | SBLV)))
    check("RP_SEPARATE_ONLY is {24:7}: RP prints it, WEB and SBLGNT do not",
          A.RP_SEPARATE_ONLY == {(24, 7)} and (24, 7) in RPV and (24, 7) not in WEBV and (24, 7) not in SBLV)
    check("SBL_ABSENT is {24:7, 28:29}; SBL_RENUMBERED is {19:41: 19:40}; WEB_EMPTY is {8:37, 15:34, 24:7}; "
          "RP_SEPARATE_DIFFERS is {24:6, 24:8}",
          A.SBL_ABSENT == {(24, 7), (28, 29)} and A.SBL_RENUMBERED == {(19, 41): (19, 40)}
          and A.WEB_EMPTY == {(8, 37), (15, 34), (24, 7)} and A.RP_SEPARATE_DIFFERS == {(24, 6), (24, 8)})
    kinds = {}
    zone_of = {k: set() for k in ZONE_KINDS}
    for z in om["zones"]:
        kinds[z["kind"]] = kinds.get(z["kind"], 0) + 1
        zone_of[z["kind"]].add(vk(z["ref"]))
    check("offset map: identity_throughout false, ref_offset_zero_throughout true, 9 zones of five kinds "
          "(web_empty_marker 3, absent_in_sbl 2, rp_separate_file_only 1, rp_alternate_file_differs 2, "
          "sbl_renumbered 1), each equal to acts_lib's set",
          om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True and len(om["zones"]) == 9
          and kinds == {"web_empty_marker": 3, "absent_in_sbl": 2, "rp_separate_file_only": 1,
                        "rp_alternate_file_differs": 2, "sbl_renumbered": 1}
          and zone_of["web_empty_marker"] == A.WEB_EMPTY and zone_of["absent_in_sbl"] == A.SBL_ABSENT
          and zone_of["rp_separate_file_only"] == A.RP_SEPARATE_ONLY
          and zone_of["rp_alternate_file_differs"] == A.RP_SEPARATE_DIFFERS
          and zone_of["sbl_renumbered"] == set(A.SBL_RENUMBERED))
    short = sorted(c for c in A.VERSE_COUNT if A.VERSE_COUNT[c] != A.LAST_VERSE[c])
    check("verse_inventory.json: numbering_face WEB, 1004 verses, each chapter count equal to the WEB verses printed "
          "in it; the count is one less than the last verse number in chapters 8, 15 and 24 and nowhere else",
          vi["numbering_face"] == "WEB" and vi["total_verses"] == 1004
          and all(A.VERSE_COUNT[c] == sum(1 for cc, _ in WEBV if cc == c) for c in chapters)
          and short == [8, 15, 24] and all(A.LAST_VERSE[c] - A.VERSE_COUNT[c] == 1 for c in short))
    check("web_greek_verse_check.json per-chapter web/rp/sbl counts equal the witness sets",
          all(vc["per_chapter"][str(c)].get("web") == sum(1 for cc, _ in WEBV if cc == c)
              and vc["per_chapter"][str(c)].get("rp") == sum(1 for cc, _ in RPV if cc == c)
              and vc["per_chapter"][str(c)].get("sbl") == sum(1 for cc, _ in SBLV if cc == c) for c in chapters))

    # ---------------- marks and the measured facts the brief states
    rp_start = {vk(r) for r in pm["rp_paragraph_starts"]}
    rp_mid = {vk(r): off for r, off in pm["rp_paragraph_midverse"].items()}
    web_start_all = {vk(r) for r in pm["web_paragraph_starts"]}
    web_mid_all = [vk(r) for r in pm["web_paragraph_midverse"]]
    web_marks_on_empty = sorted(ref(k) for k in (web_start_all | set(web_mid_all)) if k not in WEBV)
    web_start = {k for k in web_start_all if k in WEBV}
    web_mid = sorted({k for k in web_mid_all if k in WEBV})
    check("pmarks: 100 RP verse-start pilcrows and 10 mid-verse ones at 7:2, 9:19, 10:23, 10:34, 13:16, 15:7, "
          "15:13, 20:18, 24:2, 24:10",
          len(pm["rp_paragraph_starts"]) == len(rp_start) == 100
          and sorted(rp_mid) == sorted([(7, 2), (9, 19), (10, 23), (10, 34), (13, 16), (15, 7), (15, 13), (20, 18),
                                        (24, 2), (24, 10)]))
    check("pmarks: 271 WEB paragraph starts and 22 mid-verse starts",
          len(pm["web_paragraph_starts"]) == len(web_start_all) == 271 and len(web_mid_all) == 22)
    check("pmarks: 60 WEB footnote verses, the 3 empty markers among them",
          len(pm["web_footnote_verses"]) == 60 and A.WEB_EMPTY <= {vk(r) for r in pm["web_footnote_verses"]})
    check("RP and WEB agree on 81 verse-start paragraph marks (recomputed; equal to the pmarks tally)",
          len(rp_start & web_start_all) == 81 == pm["tally"]["rp_and_web_agree_on_start"]
          and len(rp_start & web_start) == 81)
    sign_verses = {k for k, t in sbl.items() if any(c in SIGNS for c in t)}
    n_signs = sum(1 for t in sbl.values() for c in t if c in SIGNS)
    check("677 SBLGNT verses carry a critical sign U+2E00-U+2E03, the same set as pmarks sbl_variant_sites",
          len(sign_verses) == 677 and sign_verses == {vk(r) for r in pm["sbl_variant_sites"]})
    diff = set()
    for k in sorted(RPV):
        if k in A.SBL_RENUMBERED or k in A.SBL_ABSENT:
            continue
        a = A.skeleton(rp[k])
        for mk, host in sorted(A.SBL_RENUMBERED.items()):
            if host == k:
                a = a + " " + A.skeleton(rp[mk])
        if a != A.skeleton(sbl[k]):
            diff.add(k)
    pm_diff = {vk(r) for r in pm["rp_sbl_differences"]}
    check("689 verses where RP and SBLGNT differ at skeleton (19:40 compared as RP 19:40 + 19:41), the same set as "
          "pmarks rp_sbl_differences", len(diff) == 689 and diff == pm_diff)

    # ---------------- tokens
    PR, PS, PSG = prep(rp), prep(sbl), prep(sbl, glued=True)
    bad_join = [("rp", ref(k)) for k, p in PR.items() if " ".join(words(p)) != A.skeleton(p[0])]
    bad_join += [("sbl", ref(k)) for k, p in PS.items() if " ".join(words(p)) != A.skeleton(p[0])]
    check("token skeletons join to greek_lib.skeleton(verse) in all 1005 RP and 1002 SBLGNT verses", not bad_join)
    renum = {}
    g5 = {}
    for mk, host in sorted(A.SBL_RENUMBERED.items()):
        rh, rm, sh = words(PR[host]), words(PR[mk]), words(PS[host])
        tail_ok = sh[-len(rm):] == rm
        seam = len(sh) - len(rm)
        renum[host] = (seam, mk)
        info = pm["sbl_renumbered"][ref(mk)]
        check("SBLGNT %s ends with the skeleton words of RP %s (the moved words); word counts equal pmarks "
              "(rp host %d, moved %d, SBLGNT host %d)" % (ref(host), ref(mk), info["rp_host_words"],
                                                          info["rp_moved_words"], info["sbl_host_words"]),
              tail_ok and (len(rh), len(rm), len(sh)) == (info["rp_host_words"], info["rp_moved_words"],
                                                          info["sbl_host_words"]))
        sm = difflib.SequenceMatcher(None, rh + rm, sh, autojunk=False)
        ops = [{"op": t, "rp_words": (rh + rm)[i1:i2], "sbl_words": sh[j1:j2], "rp_index": [i1, i2],
                "sbl_index": [j1, j2]} for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal"]
        g5 = {"moved_verse": ref(mk), "sbl_host": "sbl:" + ref(host), "rp_host_words": len(rh),
              "rp_moved_words": len(rm), "sbl_host_words": len(sh), "seam_sbl_word_index": seam,
              "sbl_tail_equals_rp_moved_words": tail_ok,
              "sbl_host_equals_rp_host_plus_moved": rh + rm == sh,
              "pmarks_says_equal": info["sbl_host_equals_rp_host_plus_moved_at_skeleton"],
              "where_they_part": ops,
              "moved_words_rp_quote": rp[mk],
              "moved_words_sbl_quote": PS[host][0][PS[host][1][seam][0]:]}
    ctx = {"sbl_absent": A.SBL_ABSENT, "renum": renum}

    # ---------------- formulae
    E = {f["name"]: evaluate(f, PR, PS, PSG, ctx) for f in FORMULAE}
    mid_pos = {}
    for k, off in sorted(rp_mid.items()):
        pos = off - (1 if k in rp_start else 0)
        mid_pos[k] = pos
    check("each RP mid-verse pilcrow offset, less the verse-start pilcrow removed before it (24:10 only), falls at a "
          "word start in Acts_rp.txt",
          all(0 < p < len(rp[k]) and rp[k][p - 1] == " " and unicodedata.category(rp[k][p])[0] == "L"
              for k, p in mid_pos.items()))
    bounded_bad, collate_bad, formulae = [], [], {}
    for f in FORMULAE:
        e = E[f["name"]]
        hr, hs = e["hr"], e["hs"]
        for P, h, tag in ((PR, hr, "rp"), (PS, hs, "sbl")):
            for k, hits in h.items():
                sk = A.skeleton(P[k][0])
                for hit in hits:
                    if not A.bounded_in(" ".join(words(P[k])[hit[0]:hit[1]]), sk):
                        bounded_bad.append((f["name"], tag, ref(k)))
        qr = {ref(k): quote(rp[k], h[0]) for k, h in hr.items()}
        qs = {ref(k): quote(sbl[k], h[0]) for k, h in hs.items()}
        for qd, wit in ((qr, rp), (qs, sbl)):
            for r, q in qd.items():
                if A.collate(q, wit[vk(r)]) != "byte":
                    collate_bad.append((f["name"], r))
        sr, ss = substring_hits(f, PR), substring_hits(f, PS)
        sub = None
        if sr is not None:
            sub = {"count_rp": len(sr), "count_sbl": len(ss),
                   "rp_substring_only": [ref(k) for k in sorted(sr - set(hr))],
                   "sbl_substring_only": [ref(k) for k in sorted(ss - set(hs))],
                   "differs_from_word_bounded": sr != set(hr) or ss != set(hs),
                   "note": "a plain substring of the verse skeleton; constraints are not applied"}
        rpz = {kind: [ref(k) for k in sorted(set(hr) & zone_of[kind])] for kind in ZONE_KINDS}
        formulae[f["name"]] = {
            "family": f["family"], "gloss": f["gloss"], "pattern": f["alts"],
            "constraints": ({"verse_initial": "the hit starts at word 0, 1 or 2 of the verse with no punctuation "
                                              "before it"} if f.get("verse_initial") else None),
            "count_rp": len(hr), "verses_rp": [ref(k) for k in sorted(hr)],
            "count_sbl": len(hs), "verses_sbl": [ref(k) for k in sorted(hs)],
            "sbl_web_face_attribution": {ref(fc): "sbl:" + ref(k) for fc, k in sorted(e["sbl_face"].items())
                                         if fc != k},
            "witness_disagreements": [{"verse": ref(r), "rp_hits": r in e["rp_face"], "sbl_hits": r in e["sbl_face"],
                                       "sbl_ref": ("sbl:" + ref(A.sbl_ref(*r))) if A.sbl_ref(*r) else None}
                                      for r in e["dis"]],
            "in_zones": {"rp": rpz,
                         "sbl": {"sbl_renumbered_moved_words": ["sbl:%s -> %s" % (ref(k), ref(fc)) for fc, k in
                                                                sorted(e["sbl_face"].items()) if fc != k],
                                 "sbl_renumbered_host_words": ["sbl:" + ref(k) for k in e["host_part"]],
                                 "seam_straddling": ["sbl:" + ref(k) for k in e["straddle"]],
                                 "absent_in_sbl": "SBLGNT prints no text at %s: an RP hit there is absence, not a "
                                                  "disagreement" % ", ".join(ref(k) for k in sorted(A.SBL_ABSENT))},
                         "web_empty_marker": []},
            "rp_hits_where_sbl_absent": [ref(k) for k in e["absent"]],
            "positions_rp": pos_census(hr, PR), "positions_sbl": pos_census(hs, PS),
            "substring_reading": sub,
            "marks_rp": {"at_rp_pilcrow_verse_start": [ref(k) for k in sorted(set(hr) & rp_start)],
                         "at_web_paragraph_start": [ref(k) for k in sorted(set(hr) & web_start)],
                         "after_rp_midverse_pilcrow": [ref(k) for k in sorted(hr) if k in mid_pos
                                                       and any(h[2] >= mid_pos[k] for h in hr[k])]},
            "sbl_signs": {"hits_with_a_sign_inside_the_span": [ref(k) for k in sorted(hs) if any(
                              any(c in SIGNS for c in sbl[k][h[2]:h[3]]) for h in hs[k])],
                          "missed_if_signs_were_glued": [ref(k) for k in sorted(set(hs) - set(e["hg"]))]},
            "quotes_rp": qr, "quotes_sbl": qs}
    check("every hit of every pattern is found word-bounded (acts_lib.bounded_in) in its witness's skeleton",
          not bounded_bad)
    check("every Greek quotation in formulae collates at tier byte (acts_lib.collate) in its witness verse",
          not collate_bad)
    sign_span = sum(len(v["sbl_signs"]["hits_with_a_sign_inside_the_span"]) for v in formulae.values())
    sign_missed = sum(len(v["sbl_signs"]["missed_if_signs_were_glued"]) for v in formulae.values())
    check("no SBLGNT hit is lost to a critical sign: signs are separators in greek_lib.skeleton; every hit lost when "
          "signs are glued has a sign inside or at the edge of its span",
          all(set(v["sbl_signs"]["missed_if_signs_were_glued"]) <= set(v["verses_sbl"]) for v in formulae.values()))

    # ---------------- WEB raw lines, triggers, quotes
    lines_of, wst = parse_web_raw(raw, A.WEB_EMPTY)
    check("Acts_web_clean.txt: 1007 [v] lines = 1004 verse lines + 3 empty markers `[v] N [fn]`; the folded-line "
          "parse covers WEB_VERSES",
          wst["v_lines_total"] == 1007 and wst["verse_lines"] == 1004 and len(wst["empty_marker_lines"]) == 3
          and all(re.fullmatch(r"\[v\] \d+ \[fn\]", x["line"]) for x in wst["empty_marker_lines"])
          and set(lines_of) == WEBV)
    web_norm = {k: A.norm_english(t) for k, t in web.items()}

    # ---------------- constants
    csc = {"face": "WEB",
           "face_equals_rp": True,
           "face_equals_rp_statement": "offset zero: the WEB face equals the RP face in every verse both print (1004); "
                                       "RP adds 24:7 from its separate file ACT24.csv, which stands on no *_PAIRS list "
                                       "(rp_separate_file_hits)",
           "face_equals_sbl": "SBLGNT prints 1002 of the 1004 WEB verses under the same number; it prints no 28:29, "
                              "and the words WEB and RP number 19:41 stand at the end of its 19:40",
           "face_basis": "citation_sweep.py (Romans) reads every *_PAIRS key from the inventory at run time (lines "
                         "322-350); its DEVICE_FAMILIES are the *_PAIRS keys not ending _SBL_ONLY_PAIRS or _PA_PAIRS; "
                         "its onset arm converts a row's opening ref with web_to_greek before the DEVICE_NO_ONSET "
                         "membership test (lines 571-577); its claim arms compare named verse numbers with "
                         "<FAMILY>_PAIRS (lines 739-756, 798-820). The face it compares in is therefore the WEB face "
                         "(equal to RP), and these pairs are on that face",
           "pairs_taken_from": "the RP hits (verses_rp) of the family's member formulae, restricted to the WEB face; "
                               "<FAMILY>_SBL_ONLY_PAIRS are SBLGNT hits, attributed to the WEB face through the 19:41 "
                               "seam, at verses where no member hits in RP",
           "family_members": {fam: m for fam, _, m in CONST_FAMILIES},
           "family_role": {fam: role for fam, role, _ in CONST_FAMILIES},
           "family_role_statement": "onset_candidate, closing_candidate and evidence are hypotheses for the writer "
                                    "to test, never rulings. The brief names the growth notice among the onset-"
                                    "candidate constant families; it is recorded here as closing_candidate because "
                                    "the campaign rule is that a refrain closes a unit. Which role it plays in Acts "
                                    "is a for_fable_end_review question"}
    zone_hits, rp_sep_hits, cae, clean = {}, {}, {}, []
    rp_union = {}
    for fam, role, members in CONST_FAMILIES:
        rpf = set().union(*(E[m]["rp_face"] for m in members))
        sbf = set().union(*(set(E[m]["sbl_face"]) for m in members))
        rp_union[fam] = rpf
        pairs = sorted(rpf & WEBV)
        sbl_only = sorted((sbf - rpf) & WEBV)
        csc[fam + "_PAIRS"] = [list(p) for p in pairs]
        csc[fam + "_SBL_ONLY_PAIRS"] = [list(p) for p in sbl_only]
        member_dis = sorted({r for m in members for r in E[m]["dis"]})
        fam_dis = sorted(r for r in (rpf ^ sbf) if not (r in rpf and r in A.SBL_ABSENT))
        zp = sorted(p for p in pairs if any(p in zone_of[kd] for kd in ZONE_KINDS))
        rp_sep_hits[fam] = [ref(k) for k in sorted(rpf - WEBV)]
        zone_hits[fam] = {"rp": {kd: [ref(k) for k in sorted(rpf & zone_of[kd])] for kd in ZONE_KINDS},
                          "sbl_moved_words": sorted({x for m in members
                                                     for x in formulae[m]["in_zones"]["sbl"]["sbl_renumbered_moved_words"]})}
        trig = WEB_TRIGGERS[fam]
        tv = {k for k, t in web_norm.items() if any(x in t for x in trig)}
        ok = not member_dis and not sbl_only and not zp and tv == set(pairs)
        cae[fam] = {"members": len(members), "rp_pairs": len(pairs), "sbl_only_pairs": len(sbl_only),
                    "rp_sbl_disagreements_member_level": [ref(r) for r in member_dis],
                    "rp_sbl_disagreements_family_level": [ref(r) for r in fam_dis],
                    "zone_pairs": [ref(p) for p in zp], "web_triggers": trig, "web_trigger_verses": len(tv),
                    "web_trigger_verses_not_in_pairs": [ref(k) for k in sorted(tv - set(pairs))],
                    "pairs_without_web_trigger": [ref(k) for k in sorted(set(pairs) - tv)],
                    "closed_formula_clean": ok}
        if ok:
            clean.append(fam)
    csc["zone_hits"] = zone_hits
    csc["zone_hits_statement"] = ("the family hits inside the nine numbering zones, per witness; a non-_PAIRS key so "
                                  "that the DEVICE_FAMILIES suffix filter does not read it as a family")
    csc["rp_separate_file_hits"] = rp_sep_hits
    csc["DEVICE_NO_ONSET"] = []
    csc["DEVICE_NO_ONSET_statement"] = ("empty: no Acts ruling restricts onsets at any device. Romans', John's and 1 "
                                        "Corinthians' DEVICE_NO_ONSET were empty too, and Ezekiel's came from that "
                                        "book's own ruling; none carries over. These constants record facts only "
                                        "(which verses carry which form), never an onset rule")
    csc["claim_arm_evidence"] = cae
    csc["claim_arm_candidates_measured_clean"] = clean
    csc["claim_arm_statement"] = ("measured, not decided: a family is clean when no member formula has an RP/SBLGNT "
                                  "disagreement, it has no SBLGNT-only pair and no pair in a numbering zone, and the "
                                  "WEB verses carrying its English triggers equal its pairs. Romans keyed every claim "
                                  "arm on a closed Greek formula, never on an English word; the WEB triggers here are "
                                  "a measurement of how the English face would behave, not a proposed key. The port "
                                  "lane decides")
    csc["consumer_keys_absent_in_acts"] = sorted(
        [k + suf for k, v in ROM_CSC_FAMILIES.items() if v is None for suf in ("_PAIRS", "_SBL_ONLY_PAIRS")]
        + ["doxology_hits", "doxology_hits_statement"])
    csc["consumer_keys_absent_statement"] = ("Romans constants an Acts port must not read; Romans' eight claim-arm "
                                             "families (ME_GENOITO, APOSTROPHE, APPEAL, OU_MONON_DE, PRESCRIPT, "
                                             "COMMENDATION, GRACE_BENEDICTION, PEACE_BENEDICTION) have no Acts family")

    # ---------------- paragraph marks
    pmk = {"gloss": "RP pilcrows and WEB paragraph starts from pmarks_Acts.json; edition evidence that informs a "
                    "boundary and never decides one (E-23)",
           "rp_pilcrow": {"count": len(rp_start), "verses": [ref(k) for k in sorted(rp_start)]},
           "rp_pilcrow_midverse": {"count": len(rp_mid), "verses": [ref(k) for k in sorted(rp_mid)],
                                   "char_offsets": {ref(k): rp_mid[k] for k in sorted(rp_mid)},
                                   "offset_unit": "Python str index (Unicode code points, the text as stored, NFC) in "
                                                  "the RP verse body before pilcrow removal",
                                   "stored_text_positions": {ref(k): mid_pos[k] for k in sorted(mid_pos)},
                                   "conversion": "position in Acts_rp.txt = recorded offset minus the pilcrow "
                                                 "characters removed earlier in the verse (1 at 24:10, which also "
                                                 "carries a verse-start pilcrow; 0 elsewhere); each position is "
                                                 "asserted to be a word start",
                                   "also_verse_start": [ref(k) for k in sorted(rp_mid) if k in rp_start]},
           "web_paragraph_start": {"count": len(web_start), "verses": [ref(k) for k in sorted(web_start)]},
           "web_paragraph_midverse": {"count": len(web_mid), "entries": len(web_mid_all),
                                      "verses": [ref(k) for k in web_mid]},
           "web_marks_on_empty_markers": web_marks_on_empty,
           "web_marks_on_empty_markers_statement": "pmarks_Acts.json records a WEB paragraph mark at these WEB empty "
                                                   "markers; no witness prints a verse there, so the mark is kept off "
                                                   "every verse list (web_paragraph_start counts the WEB-face verses "
                                                   "only) and disclosed here; the RP/WEB overlap of 81 is unchanged",
           "overlap": {"count": len(rp_start & web_start), "verses": [ref(k) for k in sorted(rp_start & web_start)]},
           "rp_only": {"count": len(rp_start - web_start), "verses": [ref(k) for k in sorted(rp_start - web_start)]},
           "web_only": {"count": len(web_start - rp_start), "verses": [ref(k) for k in sorted(web_start - rp_start)]},
           "rp_midverse_on_web_midverse": [ref(k) for k in sorted(set(rp_mid) & set(web_mid))],
           "rp_midverse_on_web_start": [ref(k) for k in sorted(set(rp_mid) & web_start)]}
    check("paragraph_marks: every count equals its verse list; RP lists hold RP verses, WEB lists hold WEB verses",
          all(v["count"] == len(v["verses"]) for v in (pmk["rp_pilcrow"], pmk["rp_pilcrow_midverse"],
                                                       pmk["web_paragraph_start"], pmk["web_paragraph_midverse"],
                                                       pmk["overlap"], pmk["rp_only"], pmk["web_only"]))
          and rp_start <= RPV and set(rp_mid) <= RPV and web_start <= WEBV and set(web_mid) <= WEBV)

    # ---------------- reading candidates
    def cls(r, members):
        rh = any(r in E[m]["rp_face"] for m in members)
        sh = any(r in E[m]["sbl_face"] for m in members)
        if r not in RPV:
            return "not_a_verse"
        printed = A.sbl_ref(*r) is not None
        if rh and sh:
            return "present_both_witnesses"
        if rh:
            return "present_rp_only" if printed else "present_rp_only_sbl_absent"
        if sh:
            return "present_sbl_only"
        return "absent_both_witnesses" if printed else "absent_rp_sbl_absent"

    web_quotes = []
    gq = []

    def cand_entry(fam, label, r, members, kws, listed):
        sr = A.sbl_ref(*r)
        qrp = next((quote(rp[r], E[m]["hr"][r][0]) for m in members if r in E[m]["hr"]), None)
        qsb = None
        if sr:
            for m in members:
                for h in E[m]["hs"].get(sr, []):
                    face = renum[sr][1] if (sr in renum and h[0] >= renum[sr][0]) else sr
                    if face == r and qsb is None:
                        qsb = quote(sbl[sr], h)
        if qrp:
            gq.append((qrp, rp[r]))
        if qsb:
            gq.append((qsb, sbl[sr]))
        we, kw = (web_quote(lines_of[r], kws) if r in lines_of else (None, None))
        if we:
            web_quotes.append(we)
        return {"family": fam, "candidate": label, "verse": ref(r), "on_orchestrator_list": listed,
                "class": cls(r, members),
                "formulae_hit_rp": [f["name"] for f in FORMULAE if f["family"] != "romans_control"
                                    and r in E[f["name"]]["rp_face"]],
                "formulae_hit_sbl": [f["name"] for f in FORMULAE if f["family"] != "romans_control"
                                     and r in E[f["name"]]["sbl_face"]],
                "sbl_ref": ("sbl:" + ref(sr)) if sr else None,
                "quote_rp": qrp, "quote_sbl": qsb,
                "rp_pilcrow": r in rp_start, "rp_midverse_pilcrow": r in rp_mid, "web_paragraph_start": r in web_start,
                "rp_sbl_wording_differs": r in diff or (r in A.SBL_RENUMBERED and A.SBL_RENUMBERED[r] in diff),
                "web_evidence": we, "web_keyword": kw}

    cands = []
    for fam, label, refs, members, kws in CANDIDATES:
        listed = []
        for tok in refs.split():
            c, rest = tok.split(":")
            listed += A.expand_ref_token("Acts.%s.%s" % (c, rest))
        for r in listed:
            cands.append(cand_entry(fam, label, r, members, kws, True))
        hitset = set().union(*(E[m]["rp_face"] | set(E[m]["sbl_face"]) for m in members))
        for r in sorted(hitset - set(listed)):
            cands.append(cand_entry(fam, label, r, members, kws, False))
    check("every Greek quotation in reading_candidates collates at tier byte in its witness verse",
          all(A.collate(q, t) == "byte" for q, t in gq))
    check("every WEB quotation is found byte-exact in Acts_web_clean.txt", all(q and q in raw for q in web_quotes))

    we_overlay = []
    for tok in WE_SECTIONS:
        vs = set(A.expand_ref_token(tok))
        we_overlay.append({"range": tok, "verses": len(vs),
                           "family_hits_rp": {fam: [ref(k) for k in sorted(rp_union[fam] & vs)]
                                              for fam, _, _ in CONST_FAMILIES}})

    # ---------------- gaps
    def census(texts):
        c = {}
        for t in texts.values():
            for ch in t:
                cat = unicodedata.category(ch)
                if cat[0] == "L" or cat == "Mn" or ch == " ":
                    continue
                c[ch] = c.get(ch, 0) + 1
        return {"U+%04X %s" % (ord(ch), unicodedata.name(ch, "?")): n for ch, n in sorted(c.items())}

    def editorial(texts):
        c = {}
        for t in texts.values():
            for ch in t:
                cat = unicodedata.category(ch)
                if ch in SIGNS:
                    continue
                if cat in ("Ps", "Pe", "Sm", "So", "Sk", "Co") or 0x2E00 <= ord(ch) <= 0x2E7F or ch in "⟦⟧*†‡":
                    c["U+%04X %s" % (ord(ch), unicodedata.name(ch, "?"))] = c.get(
                        "U+%04X %s" % (ord(ch), unicodedata.name(ch, "?")), 0) + 1
        return c

    ed_rp, ed_sbl = editorial(rp), editorial(sbl)
    dbl = {"rp": sum(t.count("⟦") + t.count("⟧") for t in rp.values()),
           "sbl": sum(t.count("⟦") + t.count("⟧") for t in sbl.values())}
    gaps = {}
    gaps["G3"] = {"measured": {"census_rp": census(rp), "census_sbl": census(sbl),
                               "editorial_class_outside_U2E00_2E03": {"rp": ed_rp, "sbl": ed_sbl},
                               "editorial_class_outside_count": {"rp": sum(ed_rp.values()), "sbl": sum(ed_sbl.values())},
                               "double_brackets_U27E6_U27E7": dbl,
                               "sbl_signs_U2E00_2E03": {"signs": n_signs, "verses": len(sign_verses)}},
                  "statement": "a full character census of both Greek witnesses (every character that is not a "
                               "letter, a combining mark or a space). The editorial class counted outside U+2E00-"
                               "U+2E03 is every bracket (Ps/Pe), math, other or modifier symbol (Sm/So/Sk), private-"
                               "use character, any other U+2E00-block sign, U+27E6/7, * and the daggers: RP %d, "
                               "SBLGNT %d; double brackets RP %d, SBLGNT %d" % (
                                   sum(ed_rp.values()), sum(ed_sbl.values()), dbl["rp"], dbl["sbl"])}
    naive = {(int(x["verse"].split(".")[1]), int(x["verse"].split(".")[2])):
             x["line"].split(" ", 2)[2] for x in wst["empty_marker_lines"]}
    PN = prep(naive)
    naive_hits = sum(len(run(f, PN)) for f in FORMULAE)
    lists_none = []
    for name, sec in (("formulae", formulae), ("constants", {k: v for k, v in csc.items() if k.endswith("_PAIRS")}),
                      ("paragraph_marks", {k: v for k, v in pmk.items() if k != "web_marks_on_empty_markers"}),
                      ("reading_candidates", cands)):
        blob = json.dumps(sec, ensure_ascii=False)
        for r in sorted(A.NONE_PRINTS):
            if ('"%s"' % ref(r)) in blob or ("[%d, %d]" % r) in blob:
                lists_none.append((name, ref(r)))
    sep_off_rp = []
    for fname, v in formulae.items():
        if ref((24, 7)) in v["verses_sbl"]:
            sep_off_rp.append((fname, "verses_sbl"))
    for k, v in csc.items():
        if k.endswith("_PAIRS") and [24, 7] in v:
            sep_off_rp.append((k, "pairs"))
    if "Acts.24.7" in json.dumps({"w": pmk["web_paragraph_start"], "m": pmk["web_paragraph_midverse"]}):
        sep_off_rp.append(("paragraph_marks", "web"))
    check("no verse printed by no witness (8:37, 15:34) stands in any list of formulae, constants, paragraph marks "
          "or reading candidates", not lists_none)
    check("RP's separate-file verse 24:7 stands in RP lists only (no verses_sbl, no *_PAIRS, no WEB mark list)",
          not sep_off_rp)
    check("no pattern hits the text of a WEB empty marker (a naive parse that took `[v] N [fn]` as a verse)",
          naive_hits == 0)
    sbl_bad = [(n, r) for n, v in formulae.items() for r in v["verses_sbl"]
               if vk(r) in A.SBL_ABSENT or vk(r) in A.SBL_RENUMBERED]
    sbl_bad += [(k, p) for k, v in csc.items() if k.endswith("_SBL_ONLY_PAIRS") for p in v
                if tuple(p) in A.SBL_ABSENT or tuple(p) in A.SBL_RENUMBERED]
    check("no SBLGNT list (verses_sbl, *_SBL_ONLY_PAIRS) holds a verse in SBL_ABSENT or a key of SBL_RENUMBERED",
          not sbl_bad)
    listed_ok = all(set(map(vk, v["verses_rp"])) <= RPV and set(map(vk, v["verses_sbl"])) <= SBLV
                    for v in formulae.values())
    listed_ok = listed_ok and all({tuple(p) for p in v} <= WEBV for k, v in csc.items() if k.endswith("_PAIRS"))
    check("every verse listed exists in the witness it is listed for (verses_rp in RP, verses_sbl in SBLGNT, every "
          "*_PAIRS on the WEB face)", listed_ok)
    check("every count equals the length of its verse list",
          all(v["count_rp"] == len(v["verses_rp"]) and v["count_sbl"] == len(v["verses_sbl"])
              for v in formulae.values()))
    gaps["G4"] = {"measured": {"web_v_lines": wst["v_lines_total"], "web_verse_lines": wst["verse_lines"],
                               "empty_marker_lines": wst["empty_marker_lines"],
                               "naive_parse_verses": wst["v_lines_total"],
                               "naive_parse_extra_verses": sorted(ref(k) for k in naive),
                               "pattern_hits_on_empty_marker_text": naive_hits,
                               "none_prints_in_lists": lists_none, "rp_separate_off_rp_lists": sep_off_rp,
                               "web_marks_on_empty_markers": web_marks_on_empty,
                               "rp_24_7_quote": rp[(24, 7)]},
                  "statement": "acts_lib.load_web_clean skips the three `[v] N [fn]` markers, so the WEB face has 1004 "
                               "verses; a naive parse would add 8:37, 15:34 and 24:7 with the text `[fn]`, which no "
                               "pattern can hit (it carries no Greek). 8:37 and 15:34 are printed by no witness and "
                               "stand in no list; 24:7 stands only in RP lists (RP prints it from its separate file) "
                               "and never on the WEB face"}
    g5["moved_word_hits"] = {
        "rp": {n: v["verses_rp"] for n, v in formulae.items() if any(vk(r) in A.SBL_RENUMBERED for r in v["verses_rp"])},
        "sbl": {n: v["in_zones"]["sbl"]["sbl_renumbered_moved_words"] for n, v in formulae.items()
                if v["in_zones"]["sbl"]["sbl_renumbered_moved_words"]},
        "sbl_host_part": {n: v["in_zones"]["sbl"]["sbl_renumbered_host_words"] for n, v in formulae.items()
                          if v["in_zones"]["sbl"]["sbl_renumbered_host_words"]},
        "seam_straddling": {n: v["in_zones"]["sbl"]["seam_straddling"] for n, v in formulae.items()
                            if v["in_zones"]["sbl"]["seam_straddling"]}}
    gaps["G5"] = {"measured": g5,
                  "statement": "SBLGNT 19:40 = 27 skeleton words; its last 6 equal RP 19:41, so the seam is at SBLGNT "
                               "word index %d. The two part before the seam, where SBLGNT's 19:40 differs from RP's "
                               "(where_they_part). Attribution: a hit whose first word is at or after the seam is "
                               "SBLGNT's reading of WEB/RP 19:41; it is listed in verses_sbl under SBLGNT's own number "
                               "(sbl:Acts.19.40), counted once there, and compared with RP 19:41 on the WEB face "
                               "(sbl_web_face_attribution)" % g5["seam_sbl_word_index"]}
    g6 = {"rp_hits_in_sbl_absent_verses": {n: v["rp_hits_where_sbl_absent"] for n, v in formulae.items()
                                           if v["rp_hits_where_sbl_absent"]},
          "rp_hits_in_rp_separate_file_verse": {n: v["in_zones"]["rp"]["rp_separate_file_only"]
                                                for n, v in formulae.items()
                                                if v["in_zones"]["rp"]["rp_separate_file_only"]},
          "rp_hits_in_rp_alternate_file_differs_verses": {n: v["in_zones"]["rp"]["rp_alternate_file_differs"]
                                                          for n, v in formulae.items()
                                                          if v["in_zones"]["rp"]["rp_alternate_file_differs"]},
          "sbl": "SBLGNT prints no text at 24:7 or 28:29: its zero there is absence, not a disagreement",
          "rp_text_counted": "Acts_rp.txt as merged by greek_lib: 24:7 from ACT24.csv, 24:6 and 24:8 from the main "
                             "file ACT.csv (the separate file's own 24:6 and 24:8 are not read)"}
    gaps["G6"] = {"measured": g6,
                  "statement": "RP hits in SBLGNT-absent verses: %d formula-verse pairs; in RP's separate-file verse "
                               "24:7: %d" % (sum(len(v) for v in g6["rp_hits_in_sbl_absent_verses"].values()),
                                             sum(len(v) for v in g6["rp_hits_in_rp_separate_file_verse"].values()))}
    g7 = []
    for k in sorted(mid_pos):
        pos = mid_pos[k]
        after, before = [], []
        for f in FORMULAE:
            for h in E[f["name"]]["hr"].get(k, []):
                (after if h[2] >= pos else before).append({"formula": f["name"], "char": h[2],
                                                           "quote": quote(rp[k], h)})
        g7.append({"verse": ref(k), "recorded_offset": rp_mid[k], "stored_text_position": pos,
                   "also_verse_start_pilcrow": k in rp_start, "rp_text_after_pilcrow": rp[k][pos:pos + 40],
                   "hits_after": after, "hits_before": before})
    gaps["G7"] = {"measured": g7,
                  "statement": "positions are RP character positions (Python str index, code points) in Acts_rp.txt; "
                               "a hit at or after the pilcrow position stands in the paragraph the pilcrow opens. "
                               "RP only: the pilcrow is RP's"}

    # ---------------- crosswalk, review items, how
    def mcount(names):
        return "; ".join("%s RP %d / SBLGNT %d" % (n, formulae[n]["count_rp"], formulae[n]["count_sbl"])
                         for n in names) or "not measured"

    xw = {"source": "Romans' rom_device_inventory.json (sha256 ef8e4df71166858fa7c27a32c0f9df62a99557932bc6adeaf6706a9cc5c4efea), "
                    "its keys read by lane D's own script; each Romans family measured on Acts by the romans_control "
                    "set or by an Acts formula",
          "top_level": {r: [a, why] for r, a, why in ROM_TOP},
          "acts_only_top_level": {"we_section_overlay": "where the families' RP hits fall against the conventional "
                                                        "\"we\" ranges (no pattern counts pronouns or verb endings)"},
          "formula_families": {}, "citation_sweep_constants": {}, "formula_entry_fields": {}}
    for rf, af, names in ROM_FAMILIES:
        why = "measured on Acts: " + mcount(names)
        if af is None:
            why += ("; no Acts family: the form is absent from Acts" if all(
                formulae[n]["count_rp"] == 0 and formulae[n]["count_sbl"] == 0 for n in names) and names else
                    "; no Acts family: where the form stands in Acts it is not Romans' device (a lineage or "
                    "epistolary/argumentative form, not a narrative signal)")
        xw["formula_families"][rf] = [af, why]
    for k in ROM_CSC_META:
        xw["citation_sweep_constants"][k] = [k, "same role"]
    for rfam, afam in ROM_CSC_FAMILIES.items():
        for suf in ("_PAIRS", "_SBL_ONLY_PAIRS"):
            xw["citation_sweep_constants"][rfam + suf] = [(afam + suf) if afam else None,
                                                          "Acts family" if afam else "no Acts counterpart "
                                                          "(consumer_keys_absent_in_acts)"]
    xw["citation_sweep_constants"]["doxology_hits"] = ["zone_hits", "the numbering zones replace the doxology"]
    xw["citation_sweep_constants"]["doxology_hits_statement"] = ["zone_hits_statement", "same"]
    xw["citation_sweep_constants"]["consumer_keys_absent_in_rom"] = ["consumer_keys_absent_in_acts", "same role"]
    for rk, ak in ROM_FIELDS:
        xw["formula_entry_fields"][rk] = [ak, "same" if rk == ak else "replaced (zones / marks)"]

    fable = []
    gp = csc["GROWTH_NOTICE_PAIRS"]
    if gp:
        nxt = []
        order = sorted(WEBV)
        for p in gp:
            i = order.index(tuple(p))
            n = order[i + 1] if i + 1 < len(order) else None
            nxt.append({"pair": ref(tuple(p)), "next_verse": ref(n) if n else None,
                        "next_has_rp_pilcrow": bool(n and n in rp_start),
                        "pair_has_rp_pilcrow": tuple(p) in rp_start})
        fable.append({"item": "GROWTH_NOTICE role: the brief lists the growth notice among the onset-candidate "
                              "families and the campaign rule says a refrain closes a unit; which is its class in Acts?",
                      "measurement": {"pairs": [ref(tuple(p)) for p in gp], "against_rp_pilcrows": nxt}})
    if formulae["logos_euxanen"]["witness_disagreements"]:
        fable.append({"item": "GROWTH_NOTICE witness split: at a growth-notice verse SBLGNT's word order falls outside "
                              "the fixed formula; is the gapped control (λόγος … ηὔξανεν) the device?",
                      "measurement": {"disagreements": formulae["logos_euxanen"]["witness_disagreements"],
                                      "control_rp": formulae["logos_gap_euxanen"]["verses_rp"],
                                      "control_sbl": formulae["logos_gap_euxanen"]["verses_sbl"]}})
    if set(formulae["he_men_oun_ekklesia"]["verses_sbl"]) & set(formulae["hai_men_oun_ekklesiai"]["verses_rp"]):
        fable.append({"item": "SUMMARY_NOTICE number: RP αἱ μὲν οὖν ἐκκλησίαι and SBLGNT ἡ μὲν οὖν ἐκκλησία stand at "
                              "the same verse; one device or two?",
                      "measurement": {"rp_plural": formulae["hai_men_oun_ekklesiai"]["verses_rp"],
                                      "sbl_plural": formulae["hai_men_oun_ekklesiai"]["verses_sbl"],
                                      "rp_singular": formulae["he_men_oun_ekklesia"]["verses_rp"],
                                      "sbl_singular": formulae["he_men_oun_ekklesia"]["verses_sbl"]}})
    sa_mid = sorted({r for m in CONST_FAMILIES[0][2] for r in formulae[m]["marks_rp"]["after_rp_midverse_pilcrow"]})
    if sa_mid:
        fable.append({"item": "SPEECH_ADDRESS mid-verse: a speech address stands after an RP mid-verse pilcrow; may "
                              "a unit open inside a verse?",
                      "measurement": {"verses": sa_mid,
                                      "positions": {r: mid_pos[vk(r)] for r in sa_mid}}})
    if g5["moved_word_hits"]["sbl"]:
        fable.append({"item": "19:41 attribution: an SBLGNT hit in the words SBLGNT prints at the end of its 19:40 is "
                              "attributed to WEB 19:41 and counted once, under sbl:Acts.19.40; is that the right class?",
                      "measurement": g5["moved_word_hits"]})

    how = [
        "These constants record which verses carry which form, per witness; they decide no boundary. No Acts ruling "
        "makes any device a unit onset, so DEVICE_NO_ONSET is empty.",
        "A refrain closes a unit: a GROWTH_NOTICE or SUMMARY_NOTICE verse is a hypothesis for the LAST verse of a unit, "
        "to be tested from both sides of the seam it would make.",
        "A SPEECH_ADDRESS verse is a hypothesis for the opening of a speech unit. Where the address stands after an RP "
        "mid-verse pilcrow (G7), the paragraph opens inside the verse; the row grammar decides whether a verse may be "
        "cut.",
        "A NARRATIVE_TRANSITION verse is a hypothesis for an opening; ταῦτα εἰπών can as well close a speech scene, so "
        "assess every such seam from both sides.",
        "A CITATION formula marks a quotation inside a speech; it is evidence for a sub-unit, never an opening alone.",
        "SPIRIT_FILLING, WITNESS, RESURRECTION_KERYGMA, VISION and ANGEL are content evidence for a unit's coherence, "
        "not boundary signals.",
        "Paragraph marks (RP pilcrows, WEB paragraphs) are edition evidence (E-23): they inform a boundary and never "
        "decide one; WEB paragraphing is translation formatting.",
        "Where RP and SBLGNT disagree on a hit, quote RP (primary) and disclose SBLGNT; neither is preferred, and "
        "neither is a Western text.",
        "Refs are on the WEB face (equal to RP). SBLGNT prints no 19:41 (its words close SBLGNT 19:40), no 24:7 and no "
        "28:29; map sbl: refs through acts_lib.sbl_ref.",
        "24:7 is RP's separate file only (WEB prints an empty marker); a row spanning 24:6-8 discloses it, and no "
        "WEB-face constant holds it.",
        "The \"we\" sections are not a pattern family; we_section_overlay only reports where family hits fall against "
        "their conventional ranges.",
        "A control formula (family *_control) bounds a device from outside; it is never a constant.",
    ]

    # ---------------- assemble
    pos_c = {"rp": {"verse_initial": 0, "after_punctuation": 0, "internal": 0},
             "sbl": {"verse_initial": 0, "after_punctuation": 0, "internal": 0}}
    for fam, _, members in CONST_FAMILIES:
        for m in members:
            for w in ("rp", "sbl"):
                for kk, vv in formulae[m]["positions_" + w].items():
                    pos_c[w][kk] += vv
    inv = {
        "book": BOOK, "produced_by": PRODUCED_BY,
        "witness": {"primary": "Robinson-Pierpont Byzantine Textform (RP), Acts_rp.txt",
                    "secondary": "SBLGNT, Acts_sbl.txt (inline critical signs kept)",
                    "english_face": "World English Bible (WEB), Acts_web_clean.txt",
                    "ruling": "OW-31",
                    "western_text": "out of scope: neither staged witness is a Western text; this inventory counts "
                                    "what RP and SBLGNT print"},
        "numbering": {"statement": "offset zero in every verse, not identity (identity_throughout false). WEB and RP "
                                   "print 1004 verses in common in 28 chapters; RP prints 1005 (adding 24:7 from its "
                                   "separate file); SBLGNT prints 1002. A WEB ref is the RP ref; it is the SBLGNT ref "
                                   "wherever SBLGNT prints the verse under that number. No dual is written.",
                      "zones": om["zones"],
                      "where_faces_part": {"web_vs_rp": ["Acts.24.7: RP prints it (separate file ACT24.csv); WEB "
                                                         "prints an empty marker"],
                                           "web_vs_sbl": ["Acts.19.41: SBLGNT prints its words at the end of its "
                                                          "19:40", "Acts.28.29: SBLGNT prints no such verse"],
                                           "rp_vs_sbl": ["Acts.19.41 (renumbered)", "Acts.24.7 (RP only)",
                                                         "Acts.28.29 (absent in SBLGNT)"],
                                           "printed_by_none": ["Acts.8.37", "Acts.15.34"],
                                           "rp_main_vs_separate_file": ["Acts.24.6", "Acts.24.8"]}},
        "numbering_face": "WEB",
        "numbering_face_obligation_on_consumers": "every ref here is a WEB ref (equal to RP) except verses_sbl, "
                                                  "quotes_sbl keys and the sbl: refs, which are SBLGNT's own numbers "
                                                  "(equal to WEB except that SBLGNT 19:40 also carries WEB 19:41). "
                                                  "Iterate acts_lib.WEB_VERSES / RP_VERSES / SBL_VERSES, never "
                                                  "range(1, count + 1): in chapters 8, 15 and 24 the count is one less "
                                                  "than the last verse number. Assert identity_throughout false and "
                                                  "map sbl: refs through acts_lib.sbl_ref",
        "method": "skeleton match (greek_lib.skeleton through acts_lib: accents, breathings, case and punctuation "
                  "removed, final sigma read as sigma) of skeleton-word patterns, word-bounded, over each verse of RP "
                  "and of SBLGNT; counts are of VERSES carrying a form, per witness. Critical signs are separators in "
                  "the skeleton (measured against a glued reading). SBLGNT hits reach the WEB face through the 19:41 "
                  "seam. Nothing is ruled",
        "inputs": {p: sha(root / p) for p in INPUTS},
        "web_format": {"verse_lines": wst["verse_lines"], "empty_marker_lines": wst["empty_marker_lines"],
                       "continuation_lines": wst["continuation_lines"], "pilcrow_lines": wst["pilcrow_lines"],
                       "chapter_banners": wst["chapter_banners"],
                       "note": "the empty markers open no verse and take no continuation (acts_lib.load_web_clean)"},
        "totals": {"verses": {"rp": len(RPV), "sbl": len(SBLV), "web": len(WEBV)}, "chapters": len(chapters),
                   "rp_sbl_differing_verses": len(diff),
                   "zones": {kd: {"count": len(zone_of[kd]), "verses": [ref(k) for k in sorted(zone_of[kd])]}
                             for kd in ZONE_KINDS},
                   "printed_by_none": [ref(k) for k in sorted(A.NONE_PRINTS)],
                   "sbl_critical_signs": {"signs": n_signs, "verses": len(sign_verses)},
                   "sbl_hits_with_a_sign_inside_the_span": {"formula_verse_pairs": sign_span,
                                                            "would_be_missed_if_signs_were_glued": sign_missed},
                   "formulae": len(FORMULAE)},
        "position_census": pos_c,
        "formulae": formulae,
        "paragraph_marks": pmk,
        "citation_sweep_constants": csc,
        "reading_candidates": cands,
        "we_section_overlay": we_overlay,
        "how_these_are_used": how,
        "romans_key_crosswalk": xw,
        "for_fable_end_review": fable,
        "gaps": gaps,
        "logic_changes": LOGIC_CHANGES,
        "attribution": {"greek": "Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT "
                                 "(CC BY 4.0), secondary; their attribution terms travel with any quotation",
                        "english": "World English Bible (WEB); its attribution terms travel with any quotation"},
        "self_assertions": S,
    }
    diag = {"bad_join": bad_join[:5], "bounded_bad": bounded_bad[:5], "collate_bad": collate_bad[:5],
            "diff_minus_pm": sorted(ref(k) for k in diff - pm_diff)[:5],
            "pm_minus_diff": sorted(ref(k) for k in pm_diff - diff)[:5], "lists_none": lists_none,
            "sep_off_rp": sep_off_rp, "sbl_bad": sbl_bad[:5]}
    return inv, [a for a in S if not a["result"]], diag


# ------------------------------------------------------------------ selftest (synthetic lines)
def selftest():
    T = []

    def t(name, cond):
        T.append((name, bool(cond)))

    rp = {(1, 1): "Ἄνδρες ἀδελφοί, ἀκούσατέ μου.", (1, 2): "Καὶ ὁ λόγος τοῦ θεοῦ ηὔξανεν, καὶ ἐπληθύνετο.",
          (1, 3): "καθὼς γέγραπται ἐν βίβλῳ.", (1, 4): "Τῇ δὲ ἐπιούσῃ ἐξῆλθεν.", (1, 5): "Ἄνδρες ἀδελφοί, ὁ λόγος.",
          (1, 6): "Ἐγένετο δὲ ἐν τῷ πορεύεσθαι.", (1, 7): "Τῇ ἐπαύριον ἦλθον.", (1, 8): "Καὶ γὰρ κινδυνεύομεν.",
          (1, 9): "Καὶ ταῦτα εἰπών, ἀπέλυσεν τὴν ἐκκλησίαν.", (1, 10): "ψευδομάρτυρες ἔστησαν.",
          (1, 11): "Οἱ μὲν οὖν ἀπελύθησαν.", (1, 12): "ἔλεγον, οἱ μὲν οὖν ἐπορεύοντο.",
          (1, 13): "ὁ δὲ λόγος τοῦ κυρίου ηὔξανεν", (1, 14): "λόγος α β γ δ ε ηὔξανεν"}
    sbl = {(1, 1): "Ἄνδρες ἀδελφοί, ἀκούσατέ μου·", (1, 2): "καὶ ὁ λόγος τοῦ θεοῦ ηὔξανεν καὶ ἐπληθύνετο",
           (1, 3): "καθὼς γέγραπται ἐν βίβλῳ", (1, 4): "τῇ δὲ ἐπιούσῃ ἐξῆλθεν", (1, 5): "Ἄνδρες ⸀ἀδελφοί, ὁ λόγος",
           (1, 6): "καὶ ἐγένετο ἐν τῷ πορεύεσθαι",
           (1, 8): "καὶ γὰρ κινδυνεύομεν. καὶ ταῦτα εἰπὼν ἀπέλυσεν τὴν ἐκκλησίαν.",
           (1, 10): "ψευδομάρτυρες ἔστησαν", (1, 11): "οἱ μὲν οὖν ἀπελύθησαν", (1, 12): "ἔλεγον, οἱ μὲν οὖν ἐπορεύοντο",
           (1, 13): "τοῦ κυρίου ὁ λόγος ηὔξανεν", (1, 14): "λόγος α β γ δ ε ηὔξανεν"}
    PR, PS, PSG = prep(rp), prep(sbl), prep(sbl, glued=True)
    t("token skeletons join to greek_lib.skeleton on every synthetic line",
      all(" ".join(words(p)) == G.skeleton(p[0]) for P in (PR, PS) for p in P.values()))
    rm, sh = words(PR[(1, 9)]), words(PS[(1, 8)])
    seam = len(sh) - len(rm)
    t("renumbered pair: the SBLGNT host ends with the moved words", sh[-len(rm):] == rm and seam == 3)
    ctx = {"sbl_absent": {(1, 7)}, "renum": {(1, 8): (seam, (1, 9))}}

    def ev(n):
        return evaluate(FSPEC[n], PR, PS, PSG, ctx)

    e = ev("andres_adelphoi")
    t("speech address: ανδρεσ αδελφοι hits 1:1 and 1:5 in both witnesses",
      set(e["hr"]) == {(1, 1), (1, 5)} and set(e["hs"]) == {(1, 1), (1, 5)} and not e["dis"])
    t("critical sign inside the pattern: SBLGNT 1:5 hits with the sign as a separator and is lost when glued",
      set(e["hg"]) == {(1, 1)} and any(c in SIGNS for c in quote(sbl[(1, 5)], e["hs"][(1, 5)][0])))
    t("a quotation spanning a sign collates at byte tier",
      G.collate(quote(sbl[(1, 5)], e["hs"][(1, 5)][0]), sbl[(1, 5)]) == "byte")
    t("speech address: ακουσατε μου hits 1:1 in both", set(ev("akousate_mou")["hr"]) == {(1, 1)}
      and set(ev("akousate_mou")["hs"]) == {(1, 1)})
    e = ev("logos_euxanen")
    t("growth notice: ο λογοσ του θεου ηυξανεν hits 1:2 in both; the δέ + κυρίου form hits RP 1:13; SBLGNT 1:13's "
      "order is a disagreement", set(e["hr"]) == {(1, 2), (1, 13)} and set(e["hs"]) == {(1, 2)} and e["dis"] == [(1, 13)])
    e = ev("logos_gap_euxanen")
    t("gapped control: λογοσ … ηυξανεν takes up to 4 words between, not 5",
      (1, 13) in e["hs"] and (1, 2) in e["hr"] and (1, 14) not in e["hr"] and (1, 14) not in e["hs"])
    t("summary notice: επληθυνετο hits 1:2", set(ev("eplethuneto")["hr"]) == {(1, 2)})
    t("citation formula: καθωσ γεγραπται hits 1:3 in both", set(ev("kathos_gegraptai")["hr"]) == {(1, 3)}
      and set(ev("kathos_gegraptai")["hs"]) == {(1, 3)})
    t("time notice: τη δε επιουση hits 1:4 in both", set(ev("te_epiouse")["hr"]) == {(1, 4)}
      and set(ev("te_epiouse")["hs"]) == {(1, 4)})
    e = ev("egeneto_de")
    t("one witness hits: RP εγενετο δε at 1:6, SBLGNT και εγενετο: a disagreement",
      set(e["hr"]) == {(1, 6)} and not e["hs"] and e["dis"] == [(1, 6)])
    e = ev("te_epaurion")
    t("an RP verse with no SBLGNT counterpart: 1:7 is absence, not a disagreement",
      set(e["hr"]) == {(1, 7)} and e["absent"] == [(1, 7)] and not e["dis"])
    e = ev("tauta_eipon")
    t("renumbered pair: SBLGNT host 1:8 hits in the moved words, attributed to 1:9, counted once, no disagreement",
      set(e["hr"]) == {(1, 9)} and set(e["hs"]) == {(1, 8)} and e["sbl_face"] == {(1, 9): (1, 8)} and not e["dis"])
    e = ev("martyres")
    t("word-bounded: ψευδομάρτυρες is no μαρτυρεσ hit, though a substring reading finds it",
      not e["hr"] and substring_hits(FSPEC["martyres"], PR) == {(1, 10)})
    t("verse_initial: μεν ουν at 1:11 (word 1) hits; at 1:12 (after punctuation) it does not",
      set(ev("men_oun_verse_initial")["hr"]) == {(1, 11)} and set(ev("men_oun_any")["hr"]) == {(1, 11), (1, 12)})
    for name, ok in T:
        print(("PASS " if ok else "FAIL ") + name)
    print("selftest %d/%d" % (sum(ok for _, ok in T), len(T)))
    return 0 if all(ok for _, ok in T) else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(HERE))
    ap.add_argument("--out", default=None)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    if a.selftest:
        bind(root)
        return selftest()
    out = Path(a.out) if a.out else root / "acts_device_inventory.json"
    inv, fails, diag = build(root)
    if fails:
        for f in fails:
            print("FAIL", f["assertion"])
        print("DIAG", json.dumps(diag, ensure_ascii=False))
        print("nothing written")
        return 1
    data = (json.dumps(inv, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    out.write_bytes(data)
    print("wrote %s sha256 %s assertions %d/%d formulae %d" % (out.name, hashlib.sha256(data).hexdigest(),
                                                              len(inv["self_assertions"]), len(inv["self_assertions"]),
                                                              len(inv["formulae"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
