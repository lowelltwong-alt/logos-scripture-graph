#!/usr/bin/env python3
"""REVELATION device inventory - the Apocalypse's own structural signals, counted from Greek witness bytes. Ported in
form (not content) from Romans' _build_device_inventory_rom.py (sha256 d829b6e5...); every difference beyond book
tokens is listed in LOGIC_CHANGES.

Built by lane rev_p0_device_inventory_a1#e1 on claude-opus-5-5 (grader_fallback, OW-25): a recorded downgrade, not an
equivalence.

WHAT THIS IS. It COUNTS recurring forms of Revelation (the letter formulae, vision and audition formulae, the septet
formulae, hymnic and liturgical formulae, the beatitude, the recurring catalogues, self-declaration and closure, the
epistolary frame) and records where they stand. It decides no boundary and rules on nothing. The campaign rules stand:
a refrain CLOSES a unit, and a seam is assessed from BOTH sides. Numerals and the word ἑπτά are not pattern families.

EVERY COUNT IS A SKELETON MATCH. greek_lib.skeleton (through rev_lib): NFD, combining marks removed, casefold, final
sigma -> σ, elision deleted; punctuation, symbols and the SBLGNT critical signs U+2E00-U+2E03 become separators. A
sequence pattern is a list of alternative skeleton word sequences, matched by token equality and re-checked with
greek_lib.bounded_find; an alternative may carry ' ... ', a gap of 0 to GAP words inside the verse. An all_of pattern
is a set of word groups that must all (or min_groups of them) stand in one verse, in any order. Counts are of VERSES
containing a form, per witness.

TWO WITNESSES, ONE LANGUAGE. Robinson-Pierpont (RP, primary) and SBLGNT (secondary), OW-31.

REFS. Offset zero, NOT identity: WEB and RP print the same 404 verses; SBLGNT prints 405. 2 zones in
web_greek_offset_map.json: 12:18 sbl_only_verse (SBLGNT alone numbers it: the standing clause, third person) and 13:1
sbl_split_remainder (SBLGNT's 13:1 lacks the standing clause that WEB and RP print at its head, first person). The
standing clause is ONE clause under two numberings: a hit inside it is a zone hit, never an SBLGNT-only hit, and a
disagreement only where the two wordings differ inside the pattern.

USAGE. Installed at SP/Rev it reads its sibling inputs, imports tools/rev_lib.py beside them (by exact path; sys.path
is never changed), and writes rev_device_inventory.json beside itself.
  --root DIR --out FILE   redirect the inputs (and the rev_lib import) and the output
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
BOOK = "Rev"
INPUTS = ["Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt", "pmarks_Rev.json", "web_greek_offset_map.json",
          "verse_inventory.json", "web_greek_verse_check.json", "tools/rev_lib.py",
          "../../greek_substrate/tools/greek_lib.py"]
PRODUCED_BY = {"attempt_id": "rev_p0_device_inventory_a1", "execution_id": "rev_p0_device_inventory_a1#e1",
               "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25)",
               "statement": "a recorded downgrade, not an equivalence: this lane ran on claude-opus-5-5 under OW-25",
               "corrected_by": "rev_p0_d_ruling_db_a1#e1 (Fable BOSS ruling, OW-42): web_slice strips the stage "
                               "file's continuation markers; the count and WEB-quotation assertions made tests; "
                               "self_assertions carry kind; STOPS and GLUE written as escapes"}
STOPS = {"\u002e": "full_stop", "\u003b": "question", "\u037e": "question", "\u00b7": "ano_teleia",
         "\u0387": "ano_teleia", "\u0021": "exclamation"}
SIGLA4 = "⸀⸁⸂⸃"            # the SBLGNT critical signs the brief names
BRACKETS = "⟦⟧"
GLUE = "\ue000"                                 # private-use, non-separator: what a sign would be if it glued
GAP = 4
CLAUSE_WORDS = 7                                # RP 13:1's standing clause, in skeleton words (asserted)
SENT = ["sentence_start"]
ROM_INVENTORY_SHA = "ef8e4df71166858fa7c27a32c0f9df62a99557932bc6adeaf6706a9cc5c4efea"
ROM_BUILDER_SHA = "d829b6e501e8617aa69d302742f82c590c934e449ad3197244090d9bfd9f24be"
G = None  # rev_lib, bound by bind()

LOGIC_CHANGES = [
    {"change": "rev_lib is bound in place of rom_lib (by exact path, importlib), and greek_lib is checked to be the "
               "one at root/../../greek_substrate/tools",
     "reason": "book library; same no-sys.path rule"},
    {"change": "the doxology handling (DOXOLOGY, sbl_absent_hits, in_doxology, doxology_hits) is removed; the "
               "standing-clause zone takes its place: RP 13:1's first 7 skeleton words and SBLGNT 12:18 are one "
               "clause, every hit inside it is reported per witness (in_split_zone), counted as ONE zone hit, never "
               "as an SBLGNT-only hit, and as a disagreement only where the wording differs inside the pattern",
     "reason": "Revelation has no verse SBLGNT omits (SBL_ABSENT is empty); its numbering zone is a clause SBLGNT "
               "numbers 12:18 and WEB/RP print at the head of 13:1"},
    {"change": "numbering assertions replaced: 2 zones (12:18 sbl_only_verse, 13:1 sbl_split_remainder), SBLGNT 405 "
               "of RP/WEB 404, chapter 12 the only divergent chapter; the clause structure is asserted (SBLGNT 12:18 "
               "has 7 skeleton words; RP 13:1's first 7 equal them except ἐστάθην/ἐστάθη; SBLGNT 13:1 opens at the "
               "word RP 13:1 carries 8th)",
     "reason": "Revelation's offset map"},
    {"change": "a second pattern kind, all_of (word groups in one verse, any order, optional min_groups), beside the "
               "word-sequence pattern; its quote is the span from the first to the last matched word (shortened to "
               "first … last past 160 characters)",
     "reason": "the brief asks for the storm catalogue and the φυλή/γλῶσσα/λαός/ἔθνος list 'in any order'; a word "
               "sequence cannot express it"},
    {"change": "the WEB parser has no empty-marker branch and records every mid-verse ¶ line (with the segment it "
               "precedes); the parse is compared with pmarks_Rev.json, not asserted",
     "reason": "Revelation's WEB has no empty marker (WEB_EMPTY empty); G2 needs the WEB text on each side of the "
               "letters' mid-verse marks"},
    {"change": "found_if_signs_were_glued replaces each critical sign by U+E000 (written as an escape) and compares "
               "skeleton TOKENS (no bounded_find), so the measure isolates the sign; it is reported for every SBLGNT "
               "hit whose span carries a sign",
     "reason": "a private-use character is not a letter, so a bounded_find re-check would treat it as a boundary "
               "and could not show what a gluing sign would break"},
    {"change": "G6 is Romans' G3 census (every non-letter, non-mark character of both witnesses, by class), with the "
               "em dash, U+037E and U+0387 classed, and U+2E04-U+2E7F named apart from U+2E00-U+2E03",
     "reason": "the brief asks whether either witness carries any editorial sign or bracket outside greek_lib's "
               "U+2E00 scan, U+27E6/7 included"},
    {"change": "new gap measures G2 (the letters' mid-verse marks against the commission formula and Τάδε λέγει) and "
               "G3 (7:5-8's two mid-verse pilcrows per verse); paragraph_overlay counts VERSES, not mark sites",
     "reason": "pmarks_Rev.json carries 15 mid-verse pilcrow sites in 11 verses; Romans had one mid-verse entry"},
    {"change": "citation_sweep_constants carry no doxology_hits; split_zone_hits (no _PAIRS suffix, so the inherited "
               "DEVICE_FAMILIES filter, citation_sweep lines 337-338, does not read it as a family) names each "
               "family's standing-clause hits; consumer_keys_absent_in_rev names the Romans keys a port must not read",
     "reason": "the zone replaces the doxology; a *_ZONE_PAIRS key would be taken as a family"},
    {"change": "the Romans formula set is not run; a rom_control set measures Romans' families (and the forms of its "
               "eight DEVICE_CLAIM_RX families) on Revelation for the crosswalk",
     "reason": "the brief asks for the measurement that shows a Romans family has no Revelation counterpart"},
    {"change": "reading candidates carry secondary member formulae (also_measured) that explain a listed verse the "
               "primary formula does not hit; classes are listed_/unlisted_ hit_both / hit_rp_only / hit_sbl_only / "
               "not_hit, plus zone_hit_sbl_12_18",
     "reason": "several candidate lists name verses whose wording differs from the conventional formula (6:1's "
               "σφραγίδων, 10:11 and 17:15 without φυλή)"},
    {"change": "a global assertion that 12:18 stands in no RP or WEB list (formula RP lists, _PAIRS, paragraph marks, "
               "listed candidates) and in no _SBL_ONLY_PAIRS",
     "reason": "a bare, web: or rp: citation of 12:18 names no verse; an SBLGNT 12:18 hit belongs to RP pair 13:1"},
    {"change": "STOPS are written as escapes (U+002E, U+003B, U+037E, U+00B7, U+0387, U+0021)",
     "reason": "the Romans literal set showed visually identical characters twice; escapes make the set auditable"},
]


def bind(root):
    global G
    path = (root / "tools" / "rev_lib.py").resolve()
    have = sys.modules.get("rev_lib")
    if have is not None and Path(have.__file__).resolve() != path:
        raise SystemExit("rev_lib already bound to %s, not %s" % (have.__file__, path))
    if have is None:
        spec = importlib.util.spec_from_file_location("rev_lib", path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["rev_lib"] = mod
        spec.loader.exec_module(mod)
        have = mod
    want_g = (root / ".." / ".." / "greek_substrate" / "tools" / "greek_lib.py").resolve()
    if Path(have.g.__file__).resolve() != want_g:
        raise SystemExit("greek_lib bound to %s, not %s" % (have.g.__file__, want_g))
    G = have
    return have


def F(name, family, alts, gloss, **opt):
    return {"name": name, "family": family, "alts": alts, "gloss": gloss, **opt}


def A(name, family, groups, gloss, **opt):
    return {"name": name, "family": family, "all_of": groups, "gloss": gloss, **opt}


PHYLE = ["φυλη", "φυλησ", "φυλην", "φυλαι", "φυλων", "φυλαισ", "φυλασ"]
GLOSSA = ["γλωσσα", "γλωσσησ", "γλωσσαν", "γλωσσαι", "γλωσσων", "γλωσσαισ", "γλωσσασ"]
LAOS = ["λαοσ", "λαου", "λαω", "λαον", "λαοι", "λαων", "λαοισ", "λαουσ"]
ETHNOS = ["εθνοσ", "εθνουσ", "εθνει", "εθνη", "εθνων", "εθνεσιν", "εθνεσι"]

# ---------------------------------------------------------------- formulae (skeleton words; alternatives listed)
FORMULAE = [
    # the letter formulae
    F("letter_commission_tes", "letter", ["τω αγγελω τησ εν ... εκκλησιασ γραψον"],
      "τῷ ἀγγέλῳ τῆς ἐν ... ἐκκλησίας γράψον (the commission, τῆς form)"),
    F("letter_commission_to", "letter", ["τω αγγελω τω εν ... εκκλησιασ γραψον"],
      "τῷ ἀγγέλῳ τῷ ἐν ... ἐκκλησίας γράψον (the commission, τῷ form)"),
    F("letter_commission_any", "letter", ["αγγελω ... εκκλησιασ γραψον"],
      "ἀγγέλῳ ... ἐκκλησίας γράψον, either article (umbrella)"),
    F("letter_tade_legei", "letter", ["ταδε λεγει"], "Τάδε λέγει 'thus says'"),
    F("letter_oida_ta_erga_sou", "letter", ["οιδα τα εργα σου"], "Οἶδα τὰ ἔργα σου"),
    F("letter_oida_sou", "letter", ["οιδα σου"], "Οἶδά σου"),
    F("letter_oida_any", "letter", ["οιδα"], "οἶδα, any (umbrella)"),
    F("letter_hearing_full", "letter", ["ο εχων ουσ ακουσατω τι το πνευμα λεγει ταισ εκκλησιαισ"],
      "ὁ ἔχων οὖς ἀκουσάτω τί τὸ πνεῦμα λέγει ταῖς ἐκκλησίαις (full)"),
    F("letter_hearing_short", "letter", ["ο εχων ουσ ακουσατω"], "ὁ ἔχων οὖς ἀκουσάτω"),
    F("hearing_variant_ei_tis", "letter", ["ει τισ εχει ουσ ακουσατω"], "εἴ τις ἔχει οὖς ἀκουσάτω (the variant form)"),
    F("hearing_any", "letter", ["ο εχων ουσ ακουσατω", "ει τισ εχει ουσ ακουσατω"],
      "either hearing form (umbrella)"),
    F("akousato_any", "letter_control", ["ακουσατω"], "ἀκουσάτω, any (control)"),
    F("victor_to_nikonti", "letter", ["τω νικωντι"], "τῷ νικῶντι 'to the one who conquers'"),
    F("victor_ho_nikon", "letter", ["ο νικων"], "ὁ νικῶν 'the one who conquers'"),
    F("victor_any", "letter", ["τω νικωντι", "ο νικων"], "either victor form (umbrella)"),
    F("nikon_any", "letter_control", ["νικων", "νικωντι"], "νικῶν / νικῶντι, any (control)"),
    F("letter_alla_echo_kata_sou", "letter", ["αλλα εχω κατα σου", "αλλ εχω κατα σου"],
      "ἀλλὰ (ἀλλ᾽) ἔχω κατὰ σοῦ"),
    F("echo_kata_sou", "letter_control", ["εχω κατα σου"], "ἔχω κατὰ σοῦ, any (control)"),
    F("letter_metanoeson", "letter", ["μετανοησον"], "μετανόησον 'repent'"),
    # vision and audition formulae
    F("kai_eidon", "vision", ["και ειδον"], "καὶ εἶδον 'and I saw'"),
    F("kai_eidon_sentence_start", "vision", ["και ειδον"], "καὶ εἶδον at a sentence start", positions=SENT),
    F("kai_eidon_kai_idou", "vision", ["και ειδον και ιδου"], "καὶ εἶδον καὶ ἰδού"),
    F("meta_tauta_eidon", "vision", ["μετα ταυτα ειδον"], "μετὰ ταῦτα εἶδον"),
    F("meta_touto_eidon", "vision", ["μετα τουτο ειδον"], "μετὰ τοῦτο εἶδον"),
    F("meta_tauta_ekousa", "audition", ["μετα ταυτα ηκουσα"], "μετὰ ταῦτα ἤκουσα"),
    F("meta_tauta_any", "vision", ["μετα ταυτα"], "μετὰ ταῦτα, any continuation"),
    F("meta_touto_any", "vision_control", ["μετα τουτο"], "μετὰ τοῦτο, any (control)"),
    F("kai_idou", "vision", ["και ιδου"], "καὶ ἰδού"),
    F("idou_any", "vision_control", ["ιδου"], "ἰδού, any (control)"),
    F("kai_ekousa", "audition", ["και ηκουσα"], "καὶ ἤκουσα 'and I heard'"),
    F("eidon_any", "vision_control", ["ειδον"], "εἶδον, any (control)"),
    F("en_pneumati", "vision", ["εν πνευματι"], "ἐν πνεύματι 'in the Spirit'"),
    F("deuro_deixo_soi", "vision", ["δευρο δειξω σοι"], "δεῦρο, δείξω σοι 'come, I will show you'"),
    F("deixo_soi", "vision_control", ["δειξω σοι"], "δείξω σοι, any (control)"),
    F("kai_edothe", "vision", ["και εδοθη"], "καὶ ἐδόθη 'and there was given'"),
    F("semeion_ophthe", "vision", ["σημειον ... ωφθη", "ωφθη ... σημειον"],
      "σημεῖον ... ὤφθη / ὤφθη ... σημεῖον (gapped, either order)"),
    # septet formulae
    F("seal_hote_enoixen", "septet_seal", ["οτε ηνοιξεν", "οτε ηνοιξε"], "ὅτε ἤνοιξεν / ἤνοιξε 'when he opened'"),
    F("seal_enoixen_sphragida", "septet_seal", ["ηνοιξεν ... σφραγιδα", "ηνοιξε ... σφραγιδα"],
      "ἤνοιξεν ... σφραγῖδα (gapped)"),
    F("seal_opening_any", "septet_seal", ["οτε ηνοιξεν", "οτε ηνοιξε", "οταν ηνοιξεν", "οταν ηνοιξε", "οτι ηνοιξεν",
                                          "οτι ηνοιξε"],
      "ὅτε / ὅταν / ὅτι + ἤνοιξεν (umbrella: the witnesses differ in the conjunction)"),
    F("enoixen_any", "septet_seal_control", ["ηνοιξεν", "ηνοιξε"], "ἤνοιξεν / ἤνοιξε, any (control)"),
    F("seal_erchou", "septet_seal", ["ερχου"], "ἔρχου 'come'"),
    F("trumpet_esalpisen", "septet_trumpet", ["εσαλπισεν", "εσαλπισε"], "ἐσάλπισεν 'sounded (the trumpet)'"),
    F("bowl_execheen_phialen", "septet_bowl", ["εξεχεεν την φιαλην", "εξεχεε την φιαλην"],
      "ἐξέχεεν τὴν φιάλην 'poured out the bowl'"),
    F("execheen_any", "septet_bowl_control", ["εξεχεεν", "εξεχεε"], "ἐξέχεεν, any (control)"),
    F("woe_ouai", "septet_woe", ["ουαι"], "οὐαί 'woe'"),
    F("woe_triple", "septet_woe", ["ουαι ουαι ουαι"], "οὐαὶ οὐαὶ οὐαί"),
    F("woe_apelthen", "septet_woe", ["η ουαι ... απηλθεν"], "ἡ οὐαὶ ... ἀπῆλθεν 'the woe has passed' (gapped)"),
    # hymnic and liturgical formulae
    F("hymn_axios_ei", "hymn", ["αξιοσ ει"], "ἄξιος εἶ 'worthy are you'"),
    F("hymn_axion_estin", "hymn", ["αξιον εστιν"], "ἄξιόν ἐστιν 'worthy is'"),
    F("axios_any", "hymn_control", ["αξιοσ", "αξιον", "αξιοι"], "ἄξιος / ἄξιον / ἄξιοι, any (control)"),
    F("trisagion", "hymn", ["αγιοσ αγιοσ αγιοσ"], "ἅγιος ἅγιος ἅγιος"),
    F("alleluia", "hymn", ["αλληλουια"], "ἀλληλουϊά"),
    F("amen", "hymn", ["αμην"], "ἀμήν"),
    F("doxa_kai_kratos", "hymn", ["η δοξα και το κρατοσ"], "ἡ δόξα καὶ τὸ κράτος"),
    F("eis_tous_aionas_ton_aionon", "hymn", ["εισ τουσ αιωνασ των αιωνων"], "εἰς τοὺς αἰῶνας τῶν αἰώνων"),
    F("ho_on_kai_ho_en_kai_ho_erchomenos", "hymn",
      ["ο ων και ο ην και ο ερχομενοσ", "ο ην και ο ων και ο ερχομενοσ"],
      "ὁ ὢν καὶ ὁ ἦν καὶ ὁ ἐρχόμενος (either order of the first two)"),
    F("ho_on_kai_ho_en_short", "hymn_control", ["ο ων και ο ην", "ο ην και ο ων"],
      "ὁ ὢν καὶ ὁ ἦν, with or without ὁ ἐρχόμενος (control)"),
    F("kyrie_ho_theos_ho_pantokrator", "hymn", ["κυριε ο θεοσ ο παντοκρατωρ"], "κύριε ὁ θεὸς ὁ παντοκράτωρ (vocative)"),
    F("kyrios_ho_theos_ho_pantokrator", "hymn", ["κυριοσ ο θεοσ ο παντοκρατωρ"],
      "κύριος ὁ θεὸς ὁ παντοκράτωρ (nominative)"),
    F("pantokrator_any", "hymn_control", ["παντοκρατωρ", "παντοκρατοροσ"], "παντοκράτωρ, any case (control)"),
    # the beatitude
    F("beatitude_makarios", "beatitude", ["μακαριοσ"], "μακάριος"),
    F("beatitude_makarioi", "beatitude", ["μακαριοι"], "μακάριοι"),
    F("beatitude_any", "beatitude", ["μακαριοσ", "μακαριοι"], "μακάριος / μακάριοι (umbrella)"),
    # recurring catalogues
    F("theophany_sequence", "catalogue", ["αστραπαι και φωναι και βρονται"], "ἀστραπαὶ καὶ φωναὶ καὶ βρονταί, in that "
      "order"),
    A("theophany_any_order", "catalogue", [["αστραπαι"], ["φωναι"], ["βρονται"]],
      "ἀστραπαί, φωναί and βρονταί in one verse, any order"),
    A("theophany_with_seismos", "catalogue", [["αστραπαι"], ["φωναι"], ["βρονται"], ["σεισμοσ"]],
      "the storm catalogue with σεισμός, any order"),
    A("theophany_with_chalaza", "catalogue", [["αστραπαι"], ["φωναι"], ["βρονται"], ["χαλαζα"]],
      "the storm catalogue with χάλαζα, any order"),
    A("fourfold_list_any_order", "catalogue", [PHYLE, GLOSSA, LAOS, ETHNOS],
      "a form of φυλή, γλῶσσα, λαός and ἔθνος in one verse, any order"),
    A("nations_list_three_of_four", "catalogue_control", [PHYLE, GLOSSA, LAOS, ETHNOS],
      "at least three of φυλή, γλῶσσα, λαός, ἔθνος in one verse (control)", min_groups=3),
    # self-declaration and closure
    F("alpha_omega", "closure", ["το αλφα και το ω"], "τὸ ἄλφα καὶ τὸ ὦ"),
    F("ego_eimi_to_alpha", "closure", ["εγω ειμι το αλφα"], "ἐγώ εἰμι τὸ ἄλφα"),
    F("ego_to_alpha", "closure", ["εγω το αλφα"], "ἐγὼ τὸ ἄλφα (without εἰμι)"),
    F("coming_soon_erchomai_tachy", "closure", ["ερχομαι ταχυ"], "ἔρχομαι ταχύ"),
    F("coming_soon_any", "closure", ["ερχομαι ... ταχυ"], "ἔρχομαι ... ταχύ (gapped: includes ἔρχομαί σοι ταχύ)"),
    F("true_words_pistoi_kai_alethinoi", "closure", ["ουτοι οι λογοι πιστοι και αληθινοι"],
      "οὗτοι οἱ λόγοι πιστοὶ καὶ ἀληθινοί"),
    F("true_words_alethinoi_kai_pistoi", "closure", ["ουτοι οι λογοι αληθινοι και πιστοι"],
      "οὗτοι οἱ λόγοι ἀληθινοὶ καὶ πιστοί (reversed)"),
    F("houtoi_hoi_logoi", "closure_control", ["ουτοι οι λογοι"], "οὗτοι οἱ λόγοι, any (control)"),
    F("kago_ioannes", "closure", ["καγω ιωαννησ"], "κἀγὼ Ἰωάννης"),
    F("ego_ioannes", "closure", ["εγω ιωαννησ"], "ἐγὼ Ἰωάννης"),
    F("grapson", "closure", ["γραψον"], "γράψον 'write'"),
    # the epistolary frame
    F("prescript_ioannes", "epistolary_frame", ["ιωαννησ ταισ επτα εκκλησιαισ"], "Ἰωάννης ταῖς ἑπτὰ ἐκκλησίαις"),
    F("salutation_charis_hymin", "epistolary_frame", ["χαρισ υμιν και ειρηνη"], "χάρις ὑμῖν καὶ εἰρήνη"),
    F("grace_benediction", "epistolary_frame", ["η χαρισ του κυριου"], "ἡ χάρις τοῦ κυρίου (the grace benediction)"),
    # Romans families measured on Revelation (crosswalk controls)
    F("rom_me_genoito", "rom_control", ["μη γενοιτο"], "Romans ME_GENOITO (claim family)"),
    F("rom_o_anthrope", "rom_control", ["ω ανθρωπε"], "Romans APOSTROPHE (claim family)"),
    F("rom_appeal", "rom_control", ["παρακαλω ουν υμασ", "παρακαλω δε υμασ"], "Romans APPEAL (claim family)"),
    F("rom_ou_monon_de", "rom_control", ["ου μονον δε"], "Romans OU_MONON_DE (claim family)"),
    F("rom_paulos_doulos", "rom_control", ["παυλοσ δουλοσ"], "Romans PRESCRIPT (claim family)"),
    F("rom_synistemi_de_hymin", "rom_control", ["συνιστημι δε υμιν"], "Romans COMMENDATION (claim family)"),
    F("rom_grace_hemon", "rom_control", ["η χαρισ του κυριου ημων"], "Romans GRACE_BENEDICTION claim form (with ἡμῶν)"),
    F("rom_peace", "rom_control", ["ο θεοσ τησ ειρηνησ", "ο δε θεοσ τησ ειρηνησ"], "Romans PEACE_BENEDICTION (claim "
      "family)"),
    F("rom_ti_oun", "rom_control", ["τι ουν"], "Romans DIATRIBE_QUESTION (τί οὖν)"),
    F("rom_ereis_oun", "rom_control", ["ερεισ ουν"], "Romans DIATRIBE_OBJECTOR"),
    F("rom_disclosure", "rom_control", ["ου θελω ... υμασ αγνοειν"], "Romans DISCLOSURE"),
    F("rom_adelphoi", "rom_control", ["αδελφοι"], "Romans VOCATIVE (ἀδελφοί)"),
    F("rom_kathos_gegraptai", "rom_control", ["καθωσ γεγραπται"], "Romans CITATION (καθὼς γέγραπται)"),
    F("rom_gegraptai", "rom_control", ["γεγραπται"], "Romans citation_control (γέγραπται)"),
    F("rom_ara_oun", "rom_control", ["αρα ουν"], "Romans INFERENTIAL (ἄρα οὖν)"),
    F("rom_dia_touto", "rom_control", ["δια τουτο"], "Romans INFERENTIAL (διὰ τοῦτο)"),
    F("rom_nyni_de", "rom_control", ["νυνι δε"], "Romans NYNI_DE"),
    F("rom_eucharisto", "rom_control", ["ευχαριστω", "πρωτον μεν ευχαριστω"], "Romans THANKSGIVING"),
    F("rom_travel", "rom_control", ["ελθειν προσ υμασ", "σπανιαν", "πορευομαι"], "Romans TRAVEL"),
    F("rom_aspasasthe", "rom_control", ["ασπασασθε", "ασπαζονται", "ασπαζεται", "ασπαζομαι"], "Romans GREETING"),
    F("rom_doxa", "rom_control", ["ω η δοξα", "αυτω η δοξα", "ευλογητοσ εισ τουσ αιωνασ"], "Romans DOXOLOGY forms"),
    F("rom_amen_amen", "rom_control", ["αμην αμην"], "John DOUBLE_AMEN (Romans' consumer_keys_absent)"),
    F("rom_ego_eimi", "rom_control", ["εγω ειμι"], "John ego eimi (a Romans john_control)"),
]

# citation_sweep families: (FAMILY, role, members, WEB triggers measured for the claim-arm evidence)
CONST_FAMILIES = [
    ("LETTER_COMMISSION", "onset_candidate", ["letter_commission_any"], ["To the angel of the assembly"]),
    ("LETTER_OPENING", "onset_candidate", ["letter_commission_any", "letter_tade_legei"], ["says these things"]),
    ("TADE_LEGEI", "onset_candidate", ["letter_tade_legei"], ["says these things"]),
    ("OIDA", "evidence", ["letter_oida_any"], ["I know"]),
    ("ALLA_ECHO", "evidence", ["letter_alla_echo_kata_sou"], ["against you"]),
    ("REPENT", "evidence", ["letter_metanoeson"], ["Repent"]),
    ("VICTOR", "evidence", ["victor_any"], ["overcomes"]),
    ("HEARING", "closing_candidate", ["hearing_any"], ["has an ear"]),
    ("VISION", "onset_candidate", ["kai_eidon", "meta_tauta_eidon", "meta_touto_eidon"], ["I saw"]),
    ("VISION_META_TAUTA", "onset_candidate", ["meta_tauta_eidon", "meta_touto_eidon", "meta_tauta_ekousa"],
     ["After these things", "After this"]),
    ("AUDITION", "evidence", ["kai_ekousa"], ["I heard"]),
    ("KAI_IDOU", "evidence", ["kai_idou"], ["behold", "Behold"]),
    ("EN_PNEUMATI", "onset_candidate", ["en_pneumati"], ["in the Spirit"]),
    ("DEURO_DEIXO", "onset_candidate", ["deuro_deixo_soi"], ["I will show you"]),
    ("SIGN_OPHTHE", "onset_candidate", ["semeion_ophthe"], ["sign was seen"]),
    ("KAI_EDOTHE", "evidence", ["kai_edothe"], ["was given"]),
    ("SEAL", "onset_candidate", ["seal_opening_any"], ["opened"]),
    ("SEAL_ERCHOU", "evidence", ["seal_erchou"], ["Come"]),
    ("TRUMPET", "onset_candidate", ["trumpet_esalpisen"], ["sounded"]),
    ("BOWL", "onset_candidate", ["bowl_execheen_phialen"], ["poured out his bowl"]),
    ("WOE", "evidence", ["woe_ouai"], ["Woe"]),
    ("WOE_DEPARTED", "closing_candidate", ["woe_apelthen"], ["is past"]),
    ("HYMN_AXIOS", "evidence", ["hymn_axios_ei", "hymn_axion_estin"], ["worthy"]),
    ("TRISAGION", "evidence", ["trisagion"], ["Holy, holy, holy"]),
    ("ALLELUIA", "evidence", ["alleluia"], ["Hallelujah"]),
    ("AMEN", "closing_candidate", ["amen"], ["Amen"]),
    ("DOXOLOGY", "closing_candidate", ["doxa_kai_kratos", "eis_tous_aionas_ton_aionon"], ["forever and ever"]),
    ("DIVINE_TITLE_HO_ON", "evidence", ["ho_on_kai_ho_en_kai_ho_erchomenos"], ["who is and who was"]),
    ("PANTOKRATOR_TITLE", "evidence", ["kyrie_ho_theos_ho_pantokrator", "kyrios_ho_theos_ho_pantokrator"],
     ["the Almighty"]),
    ("BEATITUDE", "onset_candidate", ["beatitude_any"], ["Blessed"]),
    ("THEOPHANY_CATALOGUE", "evidence", ["theophany_any_order"], ["lightnings"]),
    ("NATIONS_LIST", "evidence", ["fourfold_list_any_order"], ["language"]),
    ("ALPHA_OMEGA", "evidence", ["alpha_omega"], ["Alpha"]),
    ("COMING_SOON", "evidence", ["coming_soon_any"], ["quickly"]),
    ("TRUE_WORDS", "closing_candidate", ["true_words_pistoi_kai_alethinoi", "true_words_alethinoi_kai_pistoi"],
     ["faithful and true"]),
    ("KAGO_IOANNES", "onset_candidate", ["kago_ioannes", "ego_ioannes"], ["I, John", "I John"]),
    ("GRAPSON", "evidence", ["grapson"], ["Write", "write"]),
    ("EPISTOLARY_FRAME", "onset_candidate", ["prescript_ioannes", "salutation_charis_hymin"],
     ["John, to the seven assemblies", "Grace to you and peace"]),
    ("GRACE_BENEDICTION", "closing_candidate", ["grace_benediction"], ["The grace of the Lord"]),
]
# Romans' eight DEVICE_CLAIM_RX families and the rom_control formula that measures each form on Revelation
ROM_CLAIM_FAMILIES = {"ME_GENOITO": "rom_me_genoito", "APOSTROPHE": "rom_o_anthrope", "APPEAL": "rom_appeal",
                      "OU_MONON_DE": "rom_ou_monon_de", "PRESCRIPT": "rom_paulos_doulos",
                      "COMMENDATION": "rom_synistemi_de_hymin", "GRACE_BENEDICTION": "rom_grace_hemon",
                      "PEACE_BENEDICTION": "rom_peace"}

# the orchestrator's reading candidates (classified, not trusted):
# family, label, listed verses, primary member formulae, secondary formulae (also_measured), WEB keywords
CANDIDATES = [
    ("tade_legei", "Τάδε λέγει", ["2.1", "2.8", "2.12", "2.18", "3.1", "3.7", "3.14"], ["letter_tade_legei"],
     ["letter_commission_any"], ["says these things"]),
    ("hearing", "ὁ ἔχων οὖς ἀκουσάτω (and the variant form at 13:9)",
     ["2.7", "2.11", "2.17", "2.29", "3.6", "3.13", "3.22", "13.9"], ["hearing_any"],
     ["letter_hearing_full", "letter_hearing_short", "hearing_variant_ei_tis", "akousato_any"], ["has an ear"]),
    ("grapson", "γράψον", ["1.11", "1.19", "2.1", "2.8", "2.12", "2.18", "3.1", "3.7", "3.14", "14.13", "19.9",
                          "21.5"], ["grapson"], [], ["Write", "write"]),
    ("meta_tauta", "μετὰ ταῦτα (εἶδον / ἤκουσα)", ["4.1", "7.1", "7.9", "15.5", "18.1", "19.1"],
     ["meta_tauta_eidon", "meta_touto_eidon", "meta_tauta_ekousa"], ["meta_tauta_any", "meta_touto_any"],
     ["After these things", "After this"]),
    ("en_pneumati", "ἐν πνεύματι", ["1.10", "4.2", "17.3", "21.10"], ["en_pneumati"], [], ["in the Spirit"]),
    ("seals", "the seals (ἤνοιξεν ... σφραγῖδα; ἔρχου)", ["6.1", "6.3", "6.5", "6.7", "6.9", "6.12", "8.1"],
     ["seal_opening_any"], ["seal_hote_enoixen", "seal_enoixen_sphragida", "enoixen_any", "seal_erchou"],
     ["opened"]),
    ("trumpets", "the trumpets (ἐσάλπισεν)", ["8.7", "8.8", "8.10", "8.12", "9.1", "9.13", "11.15"],
     ["trumpet_esalpisen"], [], ["sounded"]),
    ("bowls", "the bowls (ἐξέχεεν τὴν φιάλην)", ["16.2", "16.3", "16.4", "16.8", "16.10", "16.12", "16.17"],
     ["bowl_execheen_phialen"], ["execheen_any"], ["poured out"]),
    ("makarios", "μακάριος / μακάριοι", ["1.3", "14.13", "16.15", "19.9", "20.6", "22.7", "22.14"],
     ["beatitude_any"], [], ["Blessed"]),
    ("theophany", "ἀστραπαὶ καὶ φωναὶ καὶ βρονταί", ["4.5", "8.5", "11.19", "16.18"], ["theophany_any_order"],
     ["theophany_sequence", "theophany_with_seismos", "theophany_with_chalaza"], ["lightnings"]),
    ("nations", "φυλή / γλῶσσα / λαός / ἔθνος", ["5.9", "7.9", "10.11", "11.9", "13.7", "14.6", "17.15"],
     ["fourfold_list_any_order"], ["nations_list_three_of_four"], ["language", "nation"]),
    ("ouai", "οὐαί", ["8.13", "9.12", "11.14", "12.12", "18.10", "18.16", "18.19"], ["woe_ouai"],
     ["woe_triple", "woe_apelthen"], ["Woe"]),
    ("alleluia", "ἀλληλουϊά", ["19.1", "19.3", "19.4", "19.6"], ["alleluia"], [], ["Hallelujah"]),
    ("erchomai_tachy", "ἔρχομαι ταχύ", ["2.16", "3.11", "22.7", "22.12", "22.20"], ["coming_soon_any"],
     ["coming_soon_erchomai_tachy"], ["quickly"]),
    ("alpha_omega", "τὸ ἄλφα καὶ τὸ ὦ", ["1.8", "21.6", "22.13"], ["alpha_omega"],
     ["ego_eimi_to_alpha", "ego_to_alpha"], ["Alpha"]),
    ("ho_on", "ὁ ὢν καὶ ὁ ἦν καὶ ὁ ἐρχόμενος", ["1.4", "1.8", "4.8"], ["ho_on_kai_ho_en_kai_ho_erchomenos"],
     ["ho_on_kai_ho_en_short"], ["who is and who was", "who was and who is"]),
]


# ---------------------------------------------------------------- the measuring core (used by selftest too)
def vk(s):
    c, v = s.split(".")[-2:]
    return (int(c), int(v))


def ref(k):
    return "%s.%d.%d" % (BOOK, k[0], k[1])


def zone_refs():
    (s,), (o,) = tuple(G.SBL_SPLIT_REMAINDER), tuple(G.SBL_ONLY)
    return s, o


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
    return unicodedata.category(c)[0] == "P" and c not in G.SIGLA + BRACKETS


def end_class(raw):
    t = raw.rstrip()
    while t and (t[-1] in G.SIGLA + BRACKETS or t[-1] in "”\"')]" or t[-1].isspace()):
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


def match_tokens(sks, spec):
    """[(i, j, alt)] over a token list, constraints not applied. all_of: one hit, first to last matched word."""
    if "all_of" in spec:
        idx = []
        for grp in spec["all_of"]:
            hit = next((i for i, s in enumerate(sks) if s in grp), None)
            if hit is not None:
                idx.append(hit)
        if len(idx) >= spec.get("min_groups", len(spec["all_of"])):
            idx.sort()
            return [(idx[0], idx[-1] + 1, " + ".join(sks[i] for i in idx))]
        return []
    out = []
    for i in range(len(sks)):
        for alt in spec["alts"]:
            j = match_alt(sks, i, segs(alt))
            if j is None:
                continue
            out.append((i, j, alt))
            break
    return out


def match(p, spec):
    out = []
    for i, j, alt in match_tokens([w["sk"] for w in p["ws"]], spec):
        if spec.get("positions") and p["pos"][i] not in spec["positions"]:
            continue
        out.append((i, j, alt))
    return out


def quote_span(text, ws, i, j):
    q = text[ws[i]["s"]:ws[j - 1]["e"]]
    if len(q) > 160:
        q = text[ws[i]["s"]:ws[i]["e"]] + " … " + text[ws[j - 1]["s"]:ws[j - 1]["e"]]
    return q


def glued_hit(spec, raw):
    """would the pattern still hit if each critical sign glued to its neighbour (U+E000 is kept by skeleton)?"""
    return bool(match_tokens(G.skeleton("".join(GLUE if c in G.SIGLA else c for c in raw)).split(), spec))


def substring_in(alt, sk):
    pos = 0
    for s in alt.split(" ... "):
        i = sk.find(s, pos)
        if i < 0:
            return False
        pos = i + len(s)
    return True


def bounded_in_alt(alt, sk):
    if " + " in alt:
        return all(G.bounded_find(sk, w, 0, False) >= 0 for w in alt.split(" + "))
    pos = 0
    for s in alt.split(" ... "):
        i = G.bounded_find(sk, s, pos, False)
        if i < 0:
            return False
        pos = i + len(s)
    return True


def groups_ok(spec, sk, finder):
    return sum(1 for g in spec["all_of"] if any(finder(w, sk) for w in g)) >= spec.get("min_groups",
                                                                                        len(spec["all_of"]))


def run_formula(spec, texts, order, prep):
    verses, positions, quotes, matched, signed, spans = [], {}, {}, {}, [], {}
    for k in order:
        h = match(prep[k], spec)
        if not h:
            continue
        r = ref(k)
        verses.append(r)
        ws = prep[k]["ws"]
        positions[r] = [prep[k]["pos"][i] for i, _, _ in h]
        spans[r] = [(i, j) for i, j, _ in h]
        i, j, alt = h[0]
        q = quote_span(texts[k], ws, i, j)
        quotes[r] = q
        matched[r] = sorted({a for _, _, a in h})
        if any(c in G.SIGLA for c in texts[k][ws[i]["s"]:ws[j - 1]["e"]]):
            signed.append({"verse": r, "quote": q, "found_if_signs_were_glued": glued_hit(spec, texts[k])})
    if "all_of" in spec:
        sub = [ref(k) for k in order if groups_ok(spec, prep[k]["sk"], lambda w, sk: w in sk)]
        bnd = [ref(k) for k in order if groups_ok(spec, prep[k]["sk"],
                                                  lambda w, sk: G.bounded_find(sk, w, 0, False) >= 0)]
    else:
        sub = [ref(k) for k in order if any(substring_in(a, prep[k]["sk"]) for a in spec["alts"])]
        bnd = [ref(k) for k in order if any(bounded_in_alt(a, prep[k]["sk"]) for a in spec["alts"])]
    return {"verses": verses, "positions": positions, "quotes": quotes, "matched": matched, "signed": signed,
            "spans": spans, "substring": sub, "bounded_unconstrained": bnd}


def evaluate(wit, diff_verses, formulas):
    """wit = {'rp': {k: raw}, 'sbl': {k: raw}} -> {name: entry}, {name: {w: run}}, prepared"""
    prepd = {w: prepare(t) for w, t in wit.items()}
    sk13, sk1218 = zone_refs()
    z13, z1218 = ref(sk13), ref(sk1218)
    runs, out = {}, {}
    for spec in formulas:
        rr = {w: run_formula(spec, wit[w], *prepd[w]) for w in ("rp", "sbl")}
        runs[spec["name"]] = rr
        rsp = rr["rp"]["spans"].get(z13, [])
        clause = [s for s in rsp if s[1] <= CLAUSE_WORDS]
        straddle = [s for s in rsp if s[0] < CLAUSE_WORDS < s[1]]
        remainder = [s for s in rsp if s[0] >= CLAUSE_WORDS]
        sbl_cl = rr["sbl"]["spans"].get(z1218, [])
        a, b = set(rr["rp"]["verses"]), set(rr["sbl"]["verses"])
        a_main = a - ({z13} if (rsp and not remainder) else set())
        b_main = b - {z1218}
        dis = []
        for r in sorted(a_main ^ b_main, key=vk):
            dis.append({"verse": r, "rp": r in a, "sbl": r in b,
                        "rp_quote": rr["rp"]["quotes"].get(r), "sbl_quote": rr["sbl"]["quotes"].get(r),
                        "cause": ("wording (RP and SBLGNT skeletons differ in this verse)" if r in diff_verses else
                                  "position class only (same skeleton; the editions punctuate differently)")})
        rp_zone, sbl_zone = bool(clause or straddle), bool(sbl_cl)
        zq_rp = [quote_span(wit["rp"][sk13], prepd["rp"][1][sk13]["ws"], i, j) for i, j in clause + straddle]
        zq_sbl = [quote_span(wit["sbl"][sk1218], prepd["sbl"][1][sk1218]["ws"], i, j) for i, j in sbl_cl]
        if rp_zone != sbl_zone:
            dis.append({"verse": z13, "sbl_verse": z1218, "zone": "standing_clause", "rp": rp_zone, "sbl": sbl_zone,
                        "rp_quote": zq_rp[0] if zq_rp else None, "sbl_quote": zq_sbl[0] if zq_sbl else None,
                        "cause": "zone: the pattern hits the standing clause in one witness only (RP 13:1 head, "
                                 "first person; SBLGNT 12:18, third person): the wording differs inside the pattern. "
                                 "Never an SBLGNT-only hit"})
        cons = {k: spec[k] for k in ("positions", "min_groups") if spec.get(k)}
        e = {"family": spec["family"], "gloss": spec["gloss"],
             "pattern": spec["alts"] if "alts" in spec else spec["all_of"],
             "pattern_kind": "all_of (word groups, any order, one verse)" if "all_of" in spec else "word sequence",
             "constraints": cons or None,
             "count_rp": len(rr["rp"]["verses"]), "verses_rp": rr["rp"]["verses"],
             "count_sbl": len(rr["sbl"]["verses"]), "verses_sbl": rr["sbl"]["verses"],
             "witness_disagreements": dis,
             "in_split_zone": {"rp_13_1_clause_hits": zq_rp, "sbl_12_18_hits": zq_sbl,
                               "rp_13_1_straddling_hits": len(straddle), "rp_13_1_remainder_hits": len(remainder),
                               "zone_hit_count": 1 if (rp_zone or sbl_zone) else 0,
                               "both_witnesses": rp_zone and sbl_zone, "disagreement": rp_zone != sbl_zone},
             "sbl_only_verse_hits": [z1218] if sbl_cl else [],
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


def constants(f, families):
    """pairs, SBLGNT-only pairs and standing-clause hits per family (pairs from the RP lists)."""
    sk13, sk1218 = zone_refs()
    z13, z1218 = ref(sk13), ref(sk1218)
    csc, zone, members = {}, {}, {}
    for fam, role, mem, *_ in families:
        rp = set().union(*(f[m]["verses_rp"] for m in mem))
        sb = set().union(*(f[m]["verses_sbl"] for m in mem))
        csc[fam + "_PAIRS"] = [list(vk(r)) for r in sorted(rp, key=vk)]
        csc[fam + "_SBL_ONLY_PAIRS"] = [list(vk(r)) for r in sorted(sb - rp - {z1218}, key=vk)]
        zh = {m: f[m]["in_split_zone"] for m in mem if f[m]["in_split_zone"]["zone_hit_count"]}
        if zh:
            zone[fam] = {"home_pair": list(sk13), "sbl_ref": z1218,
                         "home_pair_in_pairs": z13 in rp,
                         "rp_clause_hit": any(z["rp_13_1_clause_hits"] for z in zh.values()),
                         "sbl_12_18_hit": any(z["sbl_12_18_hits"] for z in zh.values()),
                         "by_member": zh}
        members[fam] = {"role": role, "members": mem}
    return csc, zone, members


# ---------------------------------------------------------------- G2 (letters' mid-verse marks)
def g2_measure(rp, sbl, offsets, rp_starts, web_mid, webseg, verses):
    fm = {s["name"]: s for s in FORMULAE}
    rows = []
    for r in verses:
        k = vk(r)
        row = {"verse": r}
        for w, txt in (("rp", rp.get(k)), ("sbl", sbl.get(k))):
            if txt is None:
                continue
            ws = tokenize(txt)
            sks = [x["sk"] for x in ws]
            c = match_tokens(sks, fm["letter_commission_tes"]) or match_tokens(sks, fm["letter_commission_any"])
            t = match_tokens(sks, fm["letter_tade_legei"])
            row[w] = {"commission_char_span": [ws[c[0][0]]["s"], ws[c[0][1] - 1]["e"]] if c else None,
                      "commission_word_index": c[0][0] if c else None,
                      "tade_legei_char_start": ws[t[0][0]]["s"] if t else None,
                      "tade_legei_word_index": t[0][0] if t else None,
                      "commission_quote": quote_span(txt, ws, c[0][0], c[0][1]) if c else None,
                      "tade_legei_quote": quote_span(txt, ws, t[0][0], t[0][1]) if t else None}
        start = r in rp_starts
        offs = offsets.get(r, [])
        rr = row.get("rp", {})
        ce, ts = (rr.get("commission_char_span") or [None, None])[1], rr.get("tade_legei_char_start")
        tests = {}
        for adj in (0, 1, 2):
            tests["offset_minus_%d" % adj] = [bool(ce is not None and ts is not None and ce <= o - adj <= ts)
                                              for o in offs]
        aligned = [o - (1 if start else 0) - n for n, o in enumerate(offs)]
        tests["offset_minus_preceding_pilcrows"] = [bool(ce is not None and ts is not None and ce <= o <= ts)
                                                    for o in aligned]
        row["rp_pilcrow"] = {"verse_start_pilcrow": start, "midverse_offsets_pre_removal": offs,
                             "aligned_offsets": aligned,
                             "aligned_offset_equals_tade_legei_start": [o == ts for o in aligned],
                             "mark_between_commission_end_and_tade_legei": tests}
        row["web_midverse_paragraph"] = r in web_mid
        if webseg is not None and k in webseg:
            segs_ = webseg[k]
            row["web_text_before_mark"] = segs_[0][:60]
            row["web_segments"] = len(segs_)
        rows.append(row)
    return rows


# ---------------------------------------------------------------- selftest over synthetic lines
def selftest():
    rp = {
        (1, 3): "Μακάριος ὁ ἀναγινώσκων.",
        (1, 4): "Ἰωάννης ταῖς ἑπτὰ ἐκκλησίαις ταῖς ἐν τῇ Ἀσίᾳ· χάρις ὑμῖν καὶ εἰρήνη ἀπὸ θεοῦ.",
        (2, 1): "Τῷ ἀγγέλῳ τῆς ἐν Ἐφέσῳ ἐκκλησίας γράψον, Τάδε λέγει ὁ κρατῶν τοὺς ἑπτὰ ἀστέρας.",
        (2, 7): "Ὁ ἔχων οὖς ἀκουσάτω τί τὸ πνεῦμα λέγει ταῖς ἐκκλησίαις.",
        (4, 1): "Μετὰ ταῦτα εἶδον, καὶ ἰδοὺ θύρα ἠνεῳγμένη ἐν τῷ οὐρανῷ.",
        (5, 1): "Καὶ εἶδον ἐπὶ τὴν δεξιὰν τοῦ καθημένου βιβλίον.",
        (6, 3): "Καὶ ὅτε ἤνοιξεν τὴν σφραγῖδα τὴν δευτέραν, ἤκουσα τοῦ δευτέρου ζῴου λέγοντος, Ἔρχου.",
        (8, 7): "Καὶ ὁ πρῶτος ἐσάλπισεν, καὶ ἐγένετο χάλαζα.",
        (12, 17): "Καὶ ὠργίσθη ὁ δράκων ἐπὶ τῇ γυναικί.",
        (13, 1): "Καὶ ἐστάθην ἐπὶ τὴν ἄμμον τῆς θαλάσσης· καὶ εἶδον ἐκ τῆς θαλάσσης θηρίον ἀναβαῖνον.",
        (19, 1): "Μετὰ ταῦτα ἤκουσα φωνὴν μεγάλην λεγόντων, Ἀλληλουϊά·",
        (19, 4): "καὶ προσεκύνησαν τῷ θεῷ.",
        (20, 6): "τοῖς μακαρίοις.",
    }
    sbl = dict(rp)
    sbl[(1, 4)] = "Ἰωάννης ταῖς ἑπτὰ ἐκκλησίαις ταῖς ἐν τῇ Ἀσίᾳ· χάρις ὑμῖν καὶ ⸀εἰρήνη ἀπὸ θεοῦ."
    sbl[(19, 1)] = "Μετὰ ταῦτα ἤκουσα ὡς φωνὴν μεγάλην."
    sbl[(19, 4)] = "καὶ προσεκύνησαν τῷ θεῷ λέγοντες, Ἀμὴν ἀλληλουϊά."
    sbl[(12, 18)] = "καὶ ⸀ἐστάθη ἐπὶ τὴν ἄμμον τῆς θαλάσσης."
    sbl[(13, 1)] = "Καὶ εἶδον ἐκ τῆς θαλάσσης θηρίον ἀναβαῖνον."
    probes = [F("zt_zone_both", "selftest", ["επι την αμμον τησ θαλασσησ"], "the clause, both wordings"),
              F("zt_rp_person", "selftest", ["εσταθην επι"], "first person (RP wording)"),
              F("zt_sbl_person", "selftest", ["εσταθη επι"], "third person (SBLGNT wording)")]
    diff = {ref(k) for k in rp if k in sbl and G.skeleton(rp[k]) != G.skeleton(sbl[k])}
    out, runs, prepd = evaluate({"rp": rp, "sbl": sbl}, diff, FORMULAE + probes)
    V = lambda n, w="rp": out[n]["verses_" + w]
    R = lambda *vs: ["Rev.%d.%d" % v for v in vs]
    tok_ok = all([w["sk"] for w in prepd[x][1][k]["ws"]] == G.skeleton(t[k]).split()
                 for x, t in (("rp", rp), ("sbl", sbl)) for k in t)
    quotes_ok = all(G.collate(q, (rp if w == "rp" else sbl)[vk(r)]) == "byte"
                    for e in out.values() for w in ("rp", "sbl") for r, q in e["quotes_" + w].items())
    bounded_ok = all(bounded_in_alt(a, G.skeleton((rp if w == "rp" else sbl)[vk(r)]))
                     for n in out for w in ("rp", "sbl") for r, alts in runs[n][w]["matched"].items() for a in alts)
    tade = rp[(2, 1)].index("Τάδε")
    g2 = g2_measure(rp, sbl, {"Rev.2.1": [tade]}, set(), set(), None, ["Rev.2.1"])[0]
    csc, zone, _ = constants(out, [("ZT", "selftest", ["zt_zone_both"]), ("ZS", "selftest", ["zt_sbl_person"]),
                                   ("ZR", "selftest", ["zt_rp_person"]), ("ALLELUIA", "evidence", ["alleluia"])])
    sg = out["salutation_charis_hymin"].get("sbl_hits_with_a_critical_sign_inside", [])
    zb = out["zt_zone_both"]
    return [
        ("tokenisation equals greek_lib.skeleton(verse).split() (critical signs included)", tok_ok),
        ("letter opening: commission at 2.1 and Τάδε λέγει after a synthetic mid-verse mark; the mark sits between "
         "the commission's end and Τάδε λέγει",
         V("letter_commission_any") == R((2, 1)) and V("letter_tade_legei") == R((2, 1))
         and g2["rp_pilcrow"]["mark_between_commission_end_and_tade_legei"]["offset_minus_0"] == [True]
         and g2["rp"]["tade_legei_char_start"] == tade),
        ("hearing formula ὁ ἔχων οὖς ἀκουσάτω (full form) at 2.7",
         V("hearing_any") == R((2, 7)) and V("letter_hearing_full") == R((2, 7))),
        ("vision formula καὶ εἶδον at 5.1 and 13.1 (13.1 outside the clause: no zone hit); μετὰ ταῦτα εἶδον and καὶ "
         "ἰδού at 4.1",
         V("kai_eidon") == R((5, 1), (13, 1)) and V("kai_eidon", "sbl") == R((5, 1), (13, 1))
         and out["kai_eidon"]["in_split_zone"]["zone_hit_count"] == 0
         and out["kai_eidon"]["witness_disagreements"] == []
         and V("meta_tauta_eidon") == R((4, 1)) and V("kai_idou") == R((4, 1))),
        ("septet formulae: seal ὅτε ἤνοιξεν / ἤνοιξεν ... σφραγῖδα / ἔρχου at 6.3; trumpet ἐσάλπισεν at 8.7",
         V("seal_hote_enoixen") == R((6, 3)) and V("seal_enoixen_sphragida") == R((6, 3))
         and V("seal_erchou") == R((6, 3)) and V("trumpet_esalpisen") == R((8, 7))),
        ("beatitude μακάριος at 1.3; μακαριοι inside μακαρίοις (20.6) is substring-only",
         V("beatitude_any") == R((1, 3))
         and out["beatitude_makarioi"]["substring_reading"]["rp"]["substring_only_verses"] == R((20, 6))),
        ("SBLGNT critical sign inside a pattern (1.4): the skeleton match hits; a glued sign would not",
         V("salutation_charis_hymin", "sbl") == R((1, 4)) and len(sg) == 1 and sg[0]["verse"] == "Rev.1.4"
         and sg[0]["found_if_signs_were_glued"] is False and "⸀" in sg[0]["quote"]),
        ("RP/SBLGNT pair where only one witness hits: ἀλληλουϊά RP-only at 19.1 and SBLGNT-only at 19.4, both "
         "disclosed as wording; the SBLGNT-only hit is ALLELUIA_SBL_ONLY_PAIRS",
         V("alleluia") == R((19, 1)) and V("alleluia", "sbl") == R((19, 4))
         and [d["verse"] for d in out["alleluia"]["witness_disagreements"]] == R((19, 1), (19, 4))
         and all(d["cause"].startswith("wording") for d in out["alleluia"]["witness_disagreements"])
         and csc["ALLELUIA_PAIRS"] == [[19, 1]] and csc["ALLELUIA_SBL_ONLY_PAIRS"] == [[19, 4]]),
        ("an SBLGNT verse with no RP counterpart (12.18) is never an SBLGNT-only pair and never a disagreement when "
         "the clause hits in both witnesses",
         (12, 18) not in rp and V("zt_zone_both", "sbl") == R((12, 18)) and csc["ZT_SBL_ONLY_PAIRS"] == []
         and zb["witness_disagreements"] == [] and zb["sbl_only_verse_hits"] == R((12, 18))),
        ("the standing clause hit at RP 13.1 and at SBLGNT 12.18 is ONE zone hit, not two; its home pair is 13:1",
         V("zt_zone_both") == R((13, 1)) and zb["in_split_zone"]["zone_hit_count"] == 1
         and zb["in_split_zone"]["both_witnesses"] is True and csc["ZT_PAIRS"] == [[13, 1]]
         and zone["ZT"]["home_pair"] == [13, 1] and zone["ZT"]["home_pair_in_pairs"] is True),
        ("a clause hit in one wording only (ἐστάθην RP / ἐστάθη SBLGNT) is a zone disagreement, never an SBLGNT-only "
         "pair",
         [d.get("zone") for d in out["zt_rp_person"]["witness_disagreements"]] == ["standing_clause"]
         and [d.get("zone") for d in out["zt_sbl_person"]["witness_disagreements"]] == ["standing_clause"]
         and csc["ZS_SBL_ONLY_PAIRS"] == [] and csc["ZS_PAIRS"] == [] and zone["ZS"]["home_pair_in_pairs"] is False
         and csc["ZR_PAIRS"] == [[13, 1]]),
        ("every synthetic hit is found word-bounded in its witness", bounded_ok),
        ("every synthetic Greek quotation collates at tier byte in its witness", quotes_ok),
    ]


# ---------------------------------------------------------------- web text
def parse_web(raw):
    """{(c, v): [raw segments]} from Rev_web_clean.txt, the mid-verse ¶ entries, and line counts."""
    verses, mids, ch, cur = {}, [], 0, None
    lines = raw.split("\n")
    counts = {"verse_lines": 0, "continuation_lines": 0, "paragraph_lines": 0, "chapter_banners": 0}
    for n, line in enumerate(lines):
        if line.startswith("===== REVELATION ") and line.endswith(" ====="):
            ch, cur = int(line.split()[2]), None
            counts["chapter_banners"] += 1
            continue
        if line.startswith("[v] "):
            num, text = line[4:].split(" ", 1)
            cur = (ch, int(num))
            verses[cur] = [text]
            counts["verse_lines"] += 1
            continue
        s = line.strip()
        if not s:
            continue
        if s == "¶" or s.startswith("¶ "):
            counts["paragraph_lines"] += 1
            nxt = next((x for x in lines[n + 1:] if x.strip()), "")
            if s == "¶" and (nxt.startswith("[v] ") or nxt.startswith("=====") or not nxt):
                continue
            if cur is not None:
                mids.append({"verse": ref(cur), "before_segment": len(verses[cur])})
            if s == "¶":
                continue
        if cur is not None:
            verses[cur].append(line)
            counts["continuation_lines"] += 1
    return verses, mids, counts


def web_slice(segments, kws, pad=25):
    for kw in kws:
        for seg in segments:
            seg = seg.strip()
            for mark in ("|q1", "|q2", "|nb", "|m", "\u00b6"):
                if seg.startswith(mark):
                    seg = seg[len(mark):].strip()
            i = seg.find(kw)
            if i >= 0:
                lo = seg.rfind(" ", 0, max(0, i - pad)) + 1 if i > pad else 0
                hi = seg.find(" ", i + len(kw) + pad)
                return seg[lo:hi if hi >= 0 else len(seg)], kw
    seg = segments[0]
    hi = seg.find(" ", 50)
    return seg[:hi if hi >= 0 else len(seg)], None


def census_class(ch):
    if ch in ",.;!;··":
        return "sentence punctuation"
    if ch in G.g.ELISION:
        return "elision mark (deleted by skeleton)"
    if ch in "-‐‑‒–—―":
        return "dash (a separator to skeleton)"
    if "⸀" <= ch <= "⸃":
        return "SBLGNT critical sign (U+2E00-U+2E03)"
    if "⸄" <= ch <= "⹿":
        return "editorial sign: other U+2E00-block character"
    if ch in BRACKETS + "[](){}<>⟨⟩†‡*§〈〉":
        return "editorial bracket or sign"
    cat = unicodedata.category(ch)
    if cat[0] == "N":
        return "digit"
    if cat[0] == "Z" or ch.isspace():
        return "whitespace other than U+0020"
    return "unclassified"


def census(texts):
    out = {}
    for k in sorted(texts):
        for ch in texts[k]:
            if unicodedata.category(ch)[0] in "LM" or ch == " ":
                continue
            e = out.setdefault("U+%04X" % ord(ch), {"name": unicodedata.name(ch, "?"),
                                                    "category": unicodedata.category(ch),
                                                    "class": census_class(ch), "count": 0, "v": set()})
            e["count"] += 1
            e["v"].add(k)
    res = {}
    for cp in sorted(out):
        e = out[cp]
        vs = sorted(e.pop("v"))
        e["verse_count"] = len(vs)
        if len(vs) <= 12:
            e["verses"] = [ref(k) for k in vs]
        res[cp] = e
    return res


# ---------------------------------------------------------------- main
def build(root):
    bind(root)
    raw = {n: (root / n).read_bytes() for n in INPUTS}
    inputs = {n: hashlib.sha256(b).hexdigest() for n, b in raw.items()}
    J = lambda n: json.loads(raw[n].decode("utf-8"))
    pm, omap, vinv, vchk = J("pmarks_Rev.json"), J("web_greek_offset_map.json"), J("verse_inventory.json"), \
        J("web_greek_verse_check.json")
    wit = {}
    for w, n in (("rp", "Rev_rp.txt"), ("sbl", "Rev_sbl.txt")):
        d = {}
        for line in raw[n].decode("utf-8").splitlines():
            key, text = line.split("\t", 1)
            assert key.split(".")[0] == BOOK
            d[vk(key)] = text
        wit[w] = d
    wtext = raw["Rev_web_clean.txt"].decode("utf-8")
    webseg, web_mids_parsed, web_counts = parse_web(wtext)
    webf = G.load_web_clean()
    rpk, sbk, wbk = set(wit["rp"]), set(wit["sbl"]), set(webseg)
    sk13, sk1218 = zone_refs()
    z13, z1218 = ref(sk13), ref(sk1218)
    A_ = []

    def chk(name, ok):
        A_.append((name, bool(ok)))

    # --- counts and numbering
    per = lambda keys: {str(c): sum(1 for k in keys if k[0] == c) for c in sorted({k[0] for k in keys})}
    pr, ps, pw = per(rpk), per(sbk), per(wbk)
    chk("22 chapters; 404 verses in RP and in the WEB; 405 in SBLGNT, the extra verse being 12:18; 12:18 in no RP or "
        "WEB list", len(pr) == 22 and len(ps) == 22 and len(pw) == 22 and len(rpk) == 404 and len(wbk) == 404
        and len(sbk) == 405 and sbk - rpk == {sk1218} and rpk == wbk and sk1218 not in rpk and sk1218 not in wbk)
    chk("per-chapter counts: RP = WEB = verse_inventory.json; SBLGNT = RP plus one in chapter 12; equal "
        "web_greek_verse_check.json; chapter 12 the only divergent chapter",
        pr == pw == {c: n for c, n in vinv["chapters"].items()}
        and all(vchk["per_chapter"][c].get(x) == n_ for c in pr
                for x, n_ in (("web", pw[c]), ("rp", pr[c]), ("sbl", ps[c])))
        and [c for c in pr if pr[c] != ps[c]] == ["12"] and ps["12"] == pr["12"] + 1)
    zones = omap["zones"]
    chk("numbering is offset zero, not identity: identity_throughout false, ref_offset_zero_throughout true, 2 zones "
        "(12:18 sbl_only_verse, 13:1 sbl_split_remainder), both offset 0; verse_inventory numbering_face WEB; rev_lib "
        "agrees (web_to_greek(12, 18) is None, sbl_prints(12, 18) True, SBL_ONLY {12:18}, SBL_SPLIT_REMAINDER {13:1}, "
        "SBL_ABSENT and WEB_EMPTY empty)",
        omap["identity_throughout"] is False and omap["ref_offset_zero_throughout"] is True
        and [(z["ref"], z["kind"], z["offset"]) for z in zones] == [(z1218, "sbl_only_verse", 0),
                                                                     (z13, "sbl_split_remainder", 0)]
        and vinv["numbering_face"] == "WEB" and G.web_to_greek(12, 18) is None and G.sbl_prints(12, 18) is True
        and G.SBL_ONLY == {(12, 18)} and G.SBL_SPLIT_REMAINDER == {(13, 1)} and not G.SBL_ABSENT
        and not G.WEB_EMPTY and all(G.web_to_greek(*k) == k for k in wbk))
    s1218 = G.skeleton(wit["sbl"][sk1218]).split()
    r131 = G.skeleton(wit["rp"][sk13]).split()
    s131 = G.skeleton(wit["sbl"][sk13]).split()
    clause_ok = (len(s1218) == CLAUSE_WORDS and [i for i in range(CLAUSE_WORDS) if r131[i] != s1218[i]] == [1]
                 and r131[1] == "εσταθην" and s1218[1] == "εσταθη" and s131[:5] == r131[CLAUSE_WORDS:CLAUSE_WORDS + 5])
    chk("the standing clause: SBLGNT 12:18 has 7 skeleton words; RP 13:1's first 7 equal them except the verb "
        "(ἐστάθην RP, first person; ἐστάθη SBLGNT, third person); SBLGNT 13:1 opens with RP 13:1's 8th-12th words "
        "(καὶ εἶδον ἐκ τῆς θαλάσσης)", clause_ok)
    chk("rev_lib.load_web_clean() and this lane's raw-segment WEB parse carry the same 404 verse keys",
        set(webf) == wbk)
    # --- RP/SBLGNT differences and SBLGNT signs, recomputed
    diff = {ref(k) for k in rpk if G.skeleton(wit["rp"][k]) != G.skeleton(wit["sbl"][k])}
    chk("RP/SBLGNT skeleton differences recomputed from the witness texts: 262 verses, the same set as "
        "pmarks_Rev.json rp_sbl_differences", len(diff) == 262 and diff == set(pm["rp_sbl_differences"]))
    signed_verses = {ref(k) for k, t in wit["sbl"].items() if any(c in G.SIGLA for c in t)}
    chk("SBLGNT critical-sign verses recomputed: 264, the same set as pmarks_Rev.json sbl_variant_sites",
        len(signed_verses) == 264 and signed_verses == set(pm["sbl_variant_sites"]))
    sign_counts = {"U+%04X" % ord(c): sum(t.count(c) for t in wit["sbl"].values()) for c in G.SIGLA}
    # --- tokenisation
    chk("tokenisation equals greek_lib.skeleton(verse).split() in every verse of both witnesses (signs included)",
        all([w_["sk"] for w_ in tokenize(t)] == G.skeleton(t).split() for x in ("rp", "sbl") for t in wit[x].values()))
    # --- formulae
    f, runs, prepd = evaluate(wit, diff, FORMULAE)
    rp_starts = set(pm["rp_paragraph_starts"])
    rp_mid = set(pm["rp_paragraph_midverse_offsets"])
    web_starts = set(pm["web_paragraph_starts"])
    web_mid_list = pm["web_paragraph_midverse"]
    web_mid = set(web_mid_list)
    for n, e in f.items():
        rv = set(e["verses_rp"])
        e["paragraph_overlay"] = {
            "rp_hits_on_rp_pilcrow_verse_start": sorted(rv & rp_starts, key=vk),
            "rp_hits_on_rp_midverse_pilcrow_verse": sorted(rv & rp_mid, key=vk),
            "rp_hits_on_web_paragraph_start": sorted(rv & web_starts, key=vk),
            "rp_hits_on_web_midverse_paragraph_verse": sorted(rv & web_mid, key=vk)}
    chk("every count equals the length of its verse list (formulae, paragraph overlay inputs)",
        all(e["count_rp"] == len(e["verses_rp"]) and e["count_sbl"] == len(e["verses_sbl"]) for e in f.values())
        and all(e["count_" + w] == e["substring_reading"][w]["word_bounded_unconstrained_count"]
                for e in f.values() for w in ("rp", "sbl")
                if e["pattern_kind"] == "word sequence" and not e["constraints"]
                and not any(" ... " in a for a in e["pattern"])))
    chk("every hit of every pattern is found word-bounded (greek_lib.bounded_find on the verse skeleton) in its "
        "witness", all(bounded_in_alt(a, G.skeleton(wit[w][vk(r)])) for n in runs for w in ("rp", "sbl")
                       for r, alts in runs[n][w]["matched"].items() for a in alts))
    # --- constants
    csc0, zone, fam_members = constants(f, CONST_FAMILIES)
    webn = {k: G.norm_english(t) for k, t in webf.items()}
    claim_ev, clean = {}, []
    for fam, role, mem, trig in CONST_FAMILIES:
        pairs = {tuple(p) for p in csc0[fam + "_PAIRS"]}
        tv = {k for k, t in webn.items() if any(x in t for x in trig)}
        ndis = sum(len(f[m]["witness_disagreements"]) for m in mem)
        ev = {"rp_sbl_disagreements": ndis, "sbl_only_pairs": len(csc0[fam + "_SBL_ONLY_PAIRS"]),
              "split_zone_hit": fam in zone, "web_triggers": trig,
              "web_trigger_verse_count": len(tv),
              "web_trigger_outside_pairs": [ref(k) for k in sorted(tv - pairs)][:20],
              "web_trigger_outside_pairs_count": len(tv - pairs),
              "pairs_without_web_trigger": [ref(k) for k in sorted(pairs - tv)]}
        ev["closed_formula_clean"] = bool(pairs) and ndis == 0 and not ev["sbl_only_pairs"] \
            and fam not in zone and tv == pairs
        claim_ev[fam] = ev
        if ev["closed_formula_clean"]:
            clean.append(fam)
    rom_claim = {fam: {"formula": nm, "pattern": f[nm]["pattern"], "count_rp": f[nm]["count_rp"],
                       "count_sbl": f[nm]["count_sbl"], "verses_rp": f[nm]["verses_rp"],
                       "verses_sbl": f[nm]["verses_sbl"]} for fam, nm in ROM_CLAIM_FAMILIES.items()}
    csc = {"face": "WEB", "face_equals_rp": True,
           "face_equals_sbl": "every WEB verse is the SBLGNT verse of the same number (offset zero), with two "
                              "partings: SBLGNT also prints 12:18 (the standing clause, third person; no WEB or RP "
                              "verse), and SBLGNT's 13:1 lacks the standing clause that WEB and RP print at its head",
           "face_basis": "Romans' citation_sweep.py reads every *_PAIRS key and DEVICE_NO_ONSET from "
                         "../rom_device_inventory.json citation_sweep_constants at run time (lines 322-350); its "
                         "docstring (lines 49-51) states the face as WEB, equal to RP verse for verse; its onset arm "
                         "maps a row's span start through web_to_greek before testing DEVICE_NO_ONSET (lines "
                         "571-577); its claim arms compare claimed chapter:verse numbers with <FAMILY>_PAIRS (lines "
                         "739-756, 798-820). The pairs here are on that face: WEB = RP in all 404 verses",
           "pairs_taken_from": "the RP (primary) verse lists; any SBLGNT-only hit is listed separately; an SBLGNT 12:18 "
                               "hit (the standing clause) is never an SBLGNT-only pair: it belongs to RP pair 13:1 and "
                               "is named in split_zone_hits",
           "family_members": {k: v["members"] for k, v in fam_members.items()},
           "family_role": {k: v["role"] for k, v in fam_members.items()},
           "family_role_statement": "onset_candidate / closing_candidate / evidence is this lane's label for the "
                                    "writer's hypotheses (a refrain CLOSES a unit; a seam is assessed from BOTH sides). "
                                    "It is not a ruling and restricts nothing"}
    csc.update(csc0)
    csc["split_zone_hits"] = zone
    csc["split_zone_hits_statement"] = ("each family whose member formulae hit inside the standing clause (RP 13:1's "
                                        "first 7 words; SBLGNT 12:18). Empty means no family formula hits the clause "
                                        "in either witness. The key does not end in _PAIRS, so the inherited "
                                        "DEVICE_FAMILIES filter does not read it as a family")
    csc["DEVICE_NO_ONSET"] = []
    csc["DEVICE_NO_ONSET_statement"] = ("empty: no Revelation ruling restricts onsets at any device. The lists above "
                                        "record which verses carry which form; none is a boundary. Romans', John's and "
                                        "1 Corinthians' DEVICE_NO_ONSET were also empty")
    csc["claim_arm_evidence"] = claim_ev
    csc["claim_arm_candidates_measured_clean"] = clean
    csc["claim_arm_statement"] = ("closed_formula_clean is this lane's mechanical test, as Romans': pairs non-empty, no "
                                  "RP/SBLGNT disagreement in any member formula, no SBLGNT-only pair, no standing-clause "
                                  "hit, and the WEB trigger verses (case-sensitive substrings of rev_lib.norm_english "
                                  "WEB text) equal to the pairs. It is not a grade; the port lane decides which families "
                                  "carry a claim arm")
    csc["rom_claim_families_measured_on_rev"] = rom_claim
    csc["rom_claim_families_absent_in_rev"] = sorted(k for k, v in rom_claim.items()
                                                     if v["count_rp"] == 0 and v["count_sbl"] == 0)
    csc["consumer_keys_absent_in_rev"] = {
        "doxology_hits": "Romans' doxology (14:24-26) has no Revelation counterpart; split_zone_hits takes its place",
        "<ROMANS_FAMILY>_PAIRS": "Romans' 20 families are not Revelation families; rom_key_crosswalk maps each",
        "<FAMILY>_PA_PAIRS": "no PA in Revelation",
        "note": "a port must read the Revelation family list from family_members, not from Romans' DEVICE_CLAIM_RX"}
    # --- constants checks
    pair_lists = {k: v for k, v in csc.items() if k.endswith("_PAIRS")}
    chk("every _PAIRS list is a list of RP (= WEB) verses; every _SBL_ONLY_PAIRS list holds SBLGNT verses only, none "
        "of them 12:18 and none in its family's _PAIRS",
        all(tuple(p) in rpk for k, v in pair_lists.items() if not k.endswith("_SBL_ONLY_PAIRS") for p in v)
        and all(tuple(p) in sbk and tuple(p) != sk1218 and p not in csc[k.replace("_SBL_ONLY_PAIRS", "_PAIRS")]
                for k, v in pair_lists.items() if k.endswith("_SBL_ONLY_PAIRS") for p in v))
    chk("DEVICE_NO_ONSET is empty", csc["DEVICE_NO_ONSET"] == [])
    # --- paragraph marks
    rp_mid_offsets = pm["rp_paragraph_midverse_offsets"]
    web_mid_distinct = sorted(web_mid, key=vk)
    overlap = sorted(rp_starts & web_starts, key=vk)
    parsed_mid = [m["verse"] for m in web_mids_parsed]
    pmk = {"gloss": "edition paragraphing from pmarks_Rom.json's Revelation counterpart pmarks_Rev.json: RP pilcrows "
                    "(removed from Rev_rp.txt) and WEB paragraph starts. Evidence, never a driver (E-23). Every ref "
                    "is WEB = RP. paragraph_overlay in each formula counts VERSES, not mark sites",
           "rp_pilcrow": {"count": len(rp_starts), "verses": sorted(rp_starts, key=vk)},
           "rp_pilcrow_midverse": {"count": len(rp_mid), "sites": sum(len(v) for v in rp_mid_offsets.values()),
                                   "verses": sorted(rp_mid, key=vk), "offsets": rp_mid_offsets,
                                   "offset_coordinates": "character offsets in the RP body BEFORE pilcrow removal "
                                                         "(pmarks_Rev.json rp_paragraph_midverse_note); Rev_rp.txt is "
                                                         "the body AFTER removal",
                                   "without_verse_start_pilcrow": pm["rp_paragraph_midverse_without_start"]},
           "web_paragraph_start": {"count": len(web_starts), "verses": sorted(web_starts, key=vk)},
           "web_paragraph_midverse": {"entries": len(web_mid_list), "distinct_verses": len(web_mid),
                                      "verses": web_mid_distinct,
                                      "repeated": sorted({r for r in web_mid_list if web_mid_list.count(r) > 1},
                                                         key=vk)},
           "overlap": {"count": len(overlap), "verses": overlap},
           "rp_only": sorted(rp_starts - web_starts, key=vk), "web_only": sorted(web_starts - rp_starts, key=vk),
           "rp_midverse_on_web_midverse": sorted(rp_mid & web_mid, key=vk),
           "web_midverse_parse": {"parsed_entries": parsed_mid, "agrees_with_pmarks": parsed_mid == web_mid_list}}
    chk("pmarks_Rev.json as the brief states it: 65 RP verse-start pilcrows; 15 mid-verse pilcrows in 11 verses (2:1 "
        "and 3:1 without a verse-start pilcrow; two in each of 7:5-8); 128 WEB paragraph starts plus 13 mid-verse "
        "entries; 264 SBLGNT sign-site verses; 262 differing verses; 49 WEB footnote verses; RP/WEB start overlap "
        "equals the tally (rp_and_web_agree_on_start)",
        len(rp_starts) == 65 and len(rp_mid) == 11 and pmk["rp_pilcrow_midverse"]["sites"] == 15
        and sorted(pm["rp_paragraph_midverse_without_start"], key=vk) == ["Rev.2.1", "Rev.3.1"]
        and all(len(rp_mid_offsets["Rev.7.%d" % v]) == 2 for v in (5, 6, 7, 8))
        and len(web_starts) == 128 and len(web_mid_list) == 13 and len(pm["sbl_variant_sites"]) == 264
        and len(pm["rp_sbl_differences"]) == 262 and len(pm["web_footnote_verses"]) == 49
        and len(overlap) == pm["tally"]["rp_and_web_agree_on_start"])
    chk("every paragraph-mark count equals the length of its verse list",
        pmk["rp_pilcrow"]["count"] == len(pmk["rp_pilcrow"]["verses"])
        and pmk["rp_pilcrow_midverse"]["count"] == len(pmk["rp_pilcrow_midverse"]["verses"])
        and pmk["web_paragraph_start"]["count"] == len(pmk["web_paragraph_start"]["verses"])
        and pmk["overlap"]["count"] == len(pmk["overlap"]["verses"]))
    # --- G2
    letters = ["Rev.2.1", "Rev.2.8", "Rev.2.12", "Rev.2.18", "Rev.3.1", "Rev.3.7", "Rev.3.14"]
    g2rows = g2_measure(wit["rp"], wit["sbl"], rp_mid_offsets, rp_starts, web_mid, webseg, letters)
    between = {a_: sum(all(r_["rp_pilcrow"]["mark_between_commission_end_and_tade_legei"][a_]) and
                       r_["rp_pilcrow"]["midverse_offsets_pre_removal"] != [] for r_ in g2rows)
               for a_ in ("offset_minus_0", "offset_minus_1", "offset_minus_2", "offset_minus_preceding_pilcrows")}
    at_tade = sum(1 for r_ in g2rows if r_["rp_pilcrow"]["aligned_offset_equals_tade_legei_start"] == [True])
    same_verse = sum(1 for r_ in g2rows if r_.get("rp", {}).get("commission_char_span")
                     and r_["rp"].get("tade_legei_char_start") is not None)
    pmk["g2"] = ("the seven letters open in verses carrying an RP mid-verse pilcrow (and a WEB mid-verse paragraph "
                 "start); the commission formula and Τάδε λέγει stand in the same verse in %d of 7 (RP). A "
                 "[chapter, verse] pair names the verse whole; it cannot say on which side of the mark a row opens. "
                 "See gaps.G2" % same_verse)
    # --- G3
    tribe = ["Rev.7.%d" % v for v in (5, 6, 7, 8)]
    g3_hits = {n: [r for r in tribe if r in e["verses_rp"] or r in e["verses_sbl"]] for n, e in f.items()}
    g3_hits = {n: v for n, v in g3_hits.items() if v}
    pmk["g3"] = ("7:5-8 carry a verse-start pilcrow and two mid-verse pilcrows each (8 sites); every list here counts "
                 "the verse once: rp_pilcrow counts each of the 4 verses once, rp_pilcrow_midverse counts each once "
                 "(11 verses, 15 sites), and paragraph_overlay counts a formula hit there once. See gaps.G3")
    # --- G6 census
    cen = {w: census(wit[w]) for w in ("rp", "sbl")}
    edit_classes = ("editorial bracket or sign", "editorial sign: other U+2E00-block character")
    other_edit = sum(e["count"] for w in cen for e in cen[w].values() if e["class"] in edit_classes)
    uncls = sum(e["count"] for w in cen for e in cen[w].values() if e["class"] == "unclassified")
    dbl = sum(t.count(c) for w in ("rp", "sbl") for t in wit[w].values() for c in BRACKETS)
    # --- totals
    sbl_signed_hits = sorted({h["verse"] for e in f.values() for h in e.get("sbl_hits_with_a_critical_sign_inside",
                                                                             [])}, key=vk)
    totals = {"verses": {"rp": len(rpk), "sbl": len(sbk), "web": len(wbk)}, "chapters": len(pr),
              "verses_per_chapter": {"rp": pr, "sbl": ps, "web": pw},
              "rp_sbl_differing_verses": len(diff),
              "sbl_only": {"count": 1, "verses": [z1218],
                           "note": "SBLGNT alone numbers it: the standing clause, third person (ἐστάθη)"},
              "sbl_split_remainder": {"count": 1, "verses": [z13],
                                      "note": "SBLGNT's 13:1 opens at καὶ εἶδον; WEB and RP print the standing "
                                              "clause at its head, first person (RP ἐστάθην; WEB 'Then I stood')"},
              "sbl_critical_signs": {"chars": sign_counts, "site_verses": len(signed_verses)},
              "sbl_hits_with_a_sign_inside_the_span": {"count": len(sbl_signed_hits), "verses": sbl_signed_hits}}
    chk("every totals count equals the length of its verse list",
        totals["sbl_only"]["count"] == len(totals["sbl_only"]["verses"])
        and totals["sbl_split_remainder"]["count"] == len(totals["sbl_split_remainder"]["verses"])
        and totals["sbl_hits_with_a_sign_inside_the_span"]["count"] == len(sbl_signed_hits))
    chk("SBLGNT critical signs never break a skeleton match: every SBLGNT hit whose span carries a sign is a skeleton "
        "hit (by construction) and is reported with found_if_signs_were_glued",
        all("found_if_signs_were_glued" in h for e in f.values()
            for h in e.get("sbl_hits_with_a_critical_sign_inside", [])))
    # --- reading candidates
    cands = []
    for fam, label, listed, mem, also, kws in CANDIDATES:
        rp_ = set().union(*(f[m]["verses_rp"] for m in mem))
        sb_ = set().union(*(f[m]["verses_sbl"] for m in mem))
        lst = ["Rev." + v for v in listed]
        for r in lst + sorted((rp_ | sb_) - set(lst), key=vk):
            on, a, b = r in lst, r in rp_, r in sb_
            if r == z1218:
                cls = "zone_hit_sbl_12_18"
            elif a and b:
                cls = ("listed_" if on else "unlisted_") + "hit_both"
            elif a:
                cls = ("listed_" if on else "unlisted_") + "hit_rp_only"
            elif b:
                cls = ("listed_" if on else "unlisted_") + "hit_sbl_only"
            else:
                cls = "listed_not_hit"
            row = {"family": fam, "candidate": label, "verse": r, "on_orchestrator_list": on, "class": cls,
                   "rp_hit_by": [m for m in mem if r in f[m]["verses_rp"]],
                   "sbl_hit_by": [m for m in mem if r in f[m]["verses_sbl"]],
                   "rp_quote": next((f[m]["quotes_rp"][r] for m in mem if r in f[m]["quotes_rp"]), None),
                   "sbl_quote": next((f[m]["quotes_sbl"][r] for m in mem if r in f[m]["quotes_sbl"]), None)}
            if a != b and r != z1218:
                row["cause"] = ("wording (RP and SBLGNT skeletons differ in this verse)" if r in diff
                                else "position class only")
            if also and (not (a and b)):
                row["also_measured"] = {m: {"rp": r in f[m]["verses_rp"], "sbl": r in f[m]["verses_sbl"]}
                                        for m in also}
            if r == z1218:
                row["zone_note"] = "the standing clause as SBLGNT numbers it; its RP/WEB home is 13:1"
            if vk(r) in webseg:
                s, kw = web_slice(webseg[vk(r)], kws)
                row["web_slice"], row["web_keyword_found"] = s, kw
            cands.append(row)
    # --- quotations
    gq = [(w, r, q) for e in f.values() for w in ("rp", "sbl") for r, q in e["quotes_" + w].items()]
    gq += [("rp", z13, q) for e in f.values() for q in e["in_split_zone"]["rp_13_1_clause_hits"]]
    gq += [("sbl", z1218, q) for e in f.values() for q in e["in_split_zone"]["sbl_12_18_hits"]]
    gq += [(w, c["verse"], c[w + "_quote"]) for c in cands for w in ("rp", "sbl") if c[w + "_quote"]]
    for r_ in g2rows:
        for w in ("rp", "sbl"):
            for qk in ("commission_quote", "tade_legei_quote"):
                if r_.get(w, {}).get(qk):
                    gq.append((w, r_["verse"], r_[w][qk]))
    chk("every Greek quotation (%d) is found by rev_lib.collate at tier byte in its witness" % len(gq),
        all(G.collate(q, wit[w][vk(r)]) == "byte" for w, r, q in gq))
    wq = [(c["verse"], c["web_slice"]) for c in cands if "web_slice" in c] + [
        (r_["verse"], r_["web_text_before_mark"]) for r_ in g2rows if "web_text_before_mark" in r_]
    chk("every WEB quotation (%d) is found byte-exact in Rev_web_clean.txt" % len(wq),
        all(q in wtext and q in webf[vk(r)] and G.web_quote_found(q, [webf[vk(r)]]) for r, q in wq))
    # --- verse existence and 12:18
    exist = all(set(map(vk, e["verses_rp"])) <= rpk and set(map(vk, e["verses_sbl"])) <= sbk for e in f.values())
    exist = exist and all(vk(r) in rpk for k in ("rp_pilcrow", "rp_pilcrow_midverse") for r in pmk[k]["verses"])
    exist = exist and all(vk(r) in wbk for r in pmk["web_paragraph_start"]["verses"] + web_mid_distinct)
    exist = exist and all(vk(c["verse"]) in (wbk if c["verse"] != z1218 else sbk) for c in cands)
    exist = exist and all(vk(r) in (rpk if w == "rp" else sbk) for w in cen for e in cen[w].values()
                          for r in e.get("verses", []))
    chk("every verse listed exists in the witness it is listed for (formulae, paragraph marks, candidates, census)",
        exist)
    no1218 = all(z1218 not in e["verses_rp"] for e in f.values()) \
        and all([12, 18] not in v for k, v in pair_lists.items()) \
        and all(z1218 not in pmk[k]["verses"] for k in ("rp_pilcrow", "rp_pilcrow_midverse", "web_paragraph_start")) \
        and z1218 not in web_mid_distinct and all(not (c["on_orchestrator_list"] and c["verse"] == z1218)
                                                  for c in cands)
    chk("12:18 stands in no RP or WEB list (formula RP lists, every _PAIRS and _SBL_ONLY_PAIRS, paragraph marks, "
        "listed candidates)", no1218)
    st = selftest()
    chk("synthetic selftest: %d of %d checks pass" % (sum(ok for _, ok in st), len(st)), all(ok for _, ok in st))
    chk("each input's sha256 is recorded (%d inputs)" % len(inputs), len(inputs) == len(INPUTS))
    # --- gaps
    gaps = {
        "G2": {"question": "each of the seven letters opens in a verse that carries an RP mid-verse pilcrow before "
                           "Τάδε λέγει (and a WEB mid-verse paragraph start): where do the commission formula and "
                           "Τάδε λέγει fall against the verse start and the mark, and can a verse-level [chapter, verse] "
                           "pair represent a mid-verse mark?",
               "measured": {"letters": g2rows, "commission_and_tade_legei_in_one_verse_rp": same_verse,
                            "mark_between_commission_end_and_tade_legei_count": between,
                            "aligned_offset_equals_tade_legei_start_count": at_tade,
                            "coordinate_note": "pmarks offsets are pre-removal; the test is run with the offset "
                                               "unadjusted, less 1 and 2 characters, and less the number of pilcrows "
                                               "before it in the verse (offset_minus_preceding_pilcrows, the reading "
                                               "of 'before pilcrow removal' that removes one character per pilcrow): "
                                               "an INFERRED alignment, stated, not asserted",
                            "web_midverse_on_all_seven": all(r_["web_midverse_paragraph"] for r_ in g2rows)},
               "statement": "a [chapter, verse] pair names the whole verse: the commission formula (verse start) and "
                            "Τάδε λέγει (after the mark) share one pair, so a pair cannot say on which side of the mark "
                            "a unit opens. Representing the mark needs a sub-verse anchor (a character offset or a "
                            "clause name), which the current _PAIRS shape does not carry. Not ruled here"},
        "G3": {"question": "7:5-8 carry two RP mid-verse pilcrows each (the tribe list): how does each verse-level "
                           "count treat them?",
               "measured": {"verses": tribe, "sites": {r: rp_mid_offsets.get(r) for r in tribe},
                            "verse_start_pilcrow": {r: r in rp_starts for r in tribe},
                            "web_paragraph_start": {r: r in web_starts for r in tribe},
                            "formula_hits_in_7_5_8": g3_hits},
               "statement": "every count here is of verses: each of 7:5-8 counts once in rp_pilcrow, once in "
                            "rp_pilcrow_midverse (whatever its number of sites), and once in any formula's "
                            "paragraph_overlay. The 8 sites are kept, with offsets, in paragraph_marks"},
        "G6": {"question": "greek_lib's sigla scan covers only the U+2E00 block: does either Greek witness carry any "
                           "other editorial bracket or sign (U+27E6/7 included)?",
               "measured": {"other_editorial_sign_or_bracket_count": other_edit,
                            "double_brackets_U+27E6_U+27E7": dbl, "unclassified_characters": uncls,
                            "census": cen},
               "statement": "a full census of every non-letter, non-mark character other than U+0020, per witness; "
                            "the count above is zero or not as measured"},
        "G7": {"question": "the standing clause: every formula hit inside it, per witness (RP 13:1, SBLGNT 12:18)",
               "measured": {"clause_rp_13_1": wit["rp"][sk13][:prepd["rp"][1][sk13]["ws"][CLAUSE_WORDS - 1]["e"]],
                            "clause_sbl_12_18": wit["sbl"][sk1218],
                            "formula_hits": {n: e["in_split_zone"] for n, e in f.items()
                                             if e["in_split_zone"]["zone_hit_count"]
                                             or e["in_split_zone"]["rp_13_1_straddling_hits"]},
                            "formulae_hitting_the_clause": sorted(n for n, e in f.items()
                                                                  if e["in_split_zone"]["zone_hit_count"])},
               "statement": "SBLGNT's 12:18 and the head of RP's 13:1 carry one clause (third person ἐστάθη in "
                            "SBLGNT, first person ἐστάθην in RP; the WEB reads 'Then I stood' at 13:1). A hit there is "
                            "never an SBLGNT-only hit, and is a disagreement only where the two wordings differ inside "
                            "the pattern. This inventory counted RP's 13:1 (WEB/RP numbering) and SBLGNT's 12:18 "
                            "(SBLGNT numbering) as printed; it does not place the clause"},
    }
    gq7 = [("rp", z13, gaps["G7"]["measured"]["clause_rp_13_1"]), ("sbl", z1218, gaps["G7"]["measured"]
                                                                     ["clause_sbl_12_18"])]
    chk("the G7 clause quotations collate at tier byte", all(G.collate(q, wit[w][vk(r)]) == "byte"
                                                             for w, r, q in gq7))
    wfn = "NU reads he stood" in wtext
    gaps["G7"]["measured"]["web_footnote_text_NU_reads_he_stood_in_Rev_web_clean"] = wfn
    gaps["G7"]["measured"]["web_13_1_carries_fn_marker_after_Then_I_stood"] = "Then I stood[fn]" in wtext
    gaps["G7"]["measured"]["web_footnote_note"] = ("Rev_web_clean.txt keeps [fn] markers, not footnote text, so the "
                                                   "footnote wording the brief quotes is not verifiable from this "
                                                   "lane's inputs; the marker's presence is measured")
    position_census = {w: {"verse_end": {c: sum(1 for k in prepd[w][1] if end_class(wit[w][k]) == c)
                                         for c in ("stop", "no_stop")},
                           "verse_initial": {c: sum(1 for k in prepd[w][1] if prepd[w][1][k]["pos"]
                                                    and prepd[w][1][k]["pos"][0] == c)
                                             for c in ("sentence_start", "verse_initial_mid_sentence")}}
                       for w in ("rp", "sbl")}
    out = {
        "book": BOOK, "produced_by": PRODUCED_BY,
        "witness": {"primary": "Robinson-Pierpont Byzantine Textform (Rev_rp.txt)",
                    "secondary": "SBLGNT (Rev_sbl.txt)", "english_face": "World English Bible (Rev_web_clean.txt)",
                    "ruling": "OW-31: RP primary, SBLGNT secondary; every pattern measured on both"},
        "numbering": {"statement": "offset zero, NOT identity (web_greek_offset_map.json: identity_throughout false, "
                                   "ref_offset_zero_throughout true). A WEB ref is the RP ref in all 404 verses, and the "
                                   "SBLGNT ref for every WEB verse; SBLGNT also numbers 12:18. No dual is written",
                      "zones": [{"ref": z1218, "kind": "sbl_only_verse", "offset": 0, "web_rp_home": z13,
                                 "name": "the standing clause as SBLGNT numbers it (third person ἐστάθη); WEB and RP "
                                         "print it at the head of 13:1"},
                                {"ref": z13, "kind": "sbl_split_remainder", "offset": 0, "sbl_only_partner": z1218,
                                 "name": "SBLGNT's 13:1 lacks the standing clause and opens at καὶ εἶδον"}]},
        "numbering_face": "WEB",
        "numbering_face_obligation_on_consumers": (
            "every ref here is on the WEB face. The WEB face equals the RP face in every verse (404). The SBLGNT face "
            "parts from it twice: SBLGNT prints 12:18, which no WEB or RP verse is (rev_lib.web_to_greek(12, 18) is "
            "None; rev_lib.sbl_prints(12, 18) is True), and SBLGNT's 13:1 lacks the standing clause that opens WEB's "
            "and RP's 13:1. A bare, web: or rp: citation of 12:18 names no verse; an sbl: citation of 12:18 is real. "
            "Convert through the range-guarded rev_lib functions; never by arithmetic"),
        "method": "skeleton match (greek_lib.skeleton through rev_lib) of skeleton-Greek word sequences (or all_of word "
                  "groups) on word boundaries, re-checked with greek_lib.bounded_find; counts are of verses containing "
                  "a form, per witness; RP and SBLGNT measured separately and every disagreement reported; substring "
                  "counts reported beside the word-bounded counts",
        "inputs": inputs,
        "web_format": dict(web_counts, verses=len(webseg),
                           note="Rev_web_clean.txt: chapter banners, [v] N verse lines, ¶ paragraph lines and poetry "
                                "continuation lines; a ¶ line followed by a continuation line is a mid-verse paragraph"),
        "totals": totals,
        "position_census": position_census,
        "formulae": f,
        "paragraph_marks": pmk,
        "citation_sweep_constants": csc,
        "reading_candidates": cands,
        "how_these_are_used": HOW,
        "rom_key_crosswalk": crosswalk(f),
        "for_fable_end_review": None,
        "gaps": gaps,
        "logic_changes": LOGIC_CHANGES,
        "attribution": {"greek": "Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT "
                                 "(CC BY 4.0), secondary; their attribution terms travel with any quotation",
                        "english": "World English Bible (WEB); its attribution terms travel with any quotation"},
        "self_assertions": None,
    }
    out["for_fable_end_review"] = fable_items(f, csc, gaps)
    inv_ = ("every _PAIRS list is", "DEVICE_NO_ONSET is empty", "every paragraph-mark count equals",
            "every totals count equals", "SBLGNT critical signs never break", "each input's sha256 is recorded")
    out["self_assertions"] = [{"assertion": n, "result": ok,
                               "kind": "construction_invariant" if n.startswith(inv_) else "test"} for n, ok in A_]
    return out, A_, st


HOW = [
    "Every list is a fact (which verses carry which form, per witness). None is a boundary, and none is a ruling.",
    "A refrain CLOSES a unit, and a seam is assessed from BOTH sides: a closing_candidate family (the hearing formula, "
    "the woe-departed notice, amen, the doxologies, the true-words formula, the grace benediction) is tested as the "
    "last verse of a unit, never as an opening.",
    "Hypothesis to test, not a finding: the letter opening (commission formula plus Τάδε λέγει) may open each letter; "
    "the RP mark falls mid-verse, before Τάδε λέγει (G2), and a verse-level pair names the verse, not the side of the "
    "mark.",
    "Hypothesis to test: the hearing formula may close each letter; the victor saying stands near it, and their order "
    "is read in the verse lists (hearing_any, victor_any), not assumed.",
    "Hypothesis to test: each septet formula (ὅτε ἤνοιξεν for the seals, ἐσάλπισεν for the trumpets, ἐξέχεεν τὴν "
    "φιάλην for the bowls) may open a septet member. Numerals are not counted, so a member's ordinal is read in the "
    "text, not here; a septet member's end is assessed from the next member's side too.",
    "καὶ εἶδον is frequent and weak evidence alone; μετὰ ταῦτα εἶδον / ἤκουσα, ἐν πνεύματι and δεῦρο, δείξω σοι are rarer "
    "and are hypotheses for a larger seam, each tested from both sides.",
    "The storm catalogue and the nations list recur; they are evidence for an echo or a closing, never by themselves a "
    "boundary.",
    "Edition paragraphing (RP pilcrows, WEB starts) is evidence, never a driver; paragraph_overlay shows how each "
    "formula's RP hits fall against both, counted in verses (G3).",
    "Where RP and SBLGNT disagree on a hit, quote RP (primary) and disclose the SBLGNT reading; never prefer one.",
    "The standing clause is one clause under two numberings (RP/WEB 13:1 head, SBLGNT 12:18): a row there names the "
    "text it counted and discloses the other numbering; this inventory does not place the clause.",
    "Families tried with a count of 0 stay listed so that a later sweep does not try them again.",
    "A consumer reads citation_sweep_constants on the WEB face through rev_lib's range-guarded functions; 12:18 is "
    "never a pair.",
]


def crosswalk(f):
    c = lambda n: "%d RP / %d SBLGNT" % (f[n]["count_rp"], f[n]["count_sbl"])
    top = {
        "book": ["book", "same"], "produced_by": ["produced_by", "same shape; Revelation lane identity"],
        "witness": ["witness", "same witnesses (OW-31)"],
        "numbering": ["numbering", "2 Revelation zones (12:18 sbl_only_verse, 13:1 sbl_split_remainder) replace "
                                   "Romans' 4 (14:24-26 absent_in_sbl, 16:25 web_empty_marker)"],
        "numbering_face": ["numbering_face", "WEB, as in Romans"],
        "numbering_face_obligation_on_consumers": ["numbering_face_obligation_on_consumers", "Revelation faces"],
        "method": ["method", "same method, plus the all_of pattern kind"], "inputs": ["inputs", "Revelation inputs"],
        "web_format": ["web_format", "no empty marker; paragraph and banner line counts added"],
        "totals": ["totals", "sbl_absent and web_empty_marker dropped (both empty in Revelation); sbl_only (12:18) and "
                             "sbl_split_remainder (13:1) added"],
        "position_census": ["position_census", "verse-end and verse-initial classes per witness"],
        "formulae": ["formulae", "Revelation formula set; in_doxology and sbl_absent_hits replaced by in_split_zone "
                                 "and sbl_only_verse_hits"],
        "paragraph_marks": ["paragraph_marks", "without_m_8_37 and g5 dropped (Romans' WEB \\m); g2 and g3 added; "
                                               "rp_pilcrow_midverse carries sites and offsets"],
        "citation_sweep_constants": ["citation_sweep_constants", "Revelation families; doxology_hits replaced by "
                                                                 "split_zone_hits; consumer_keys_absent_in_rom by "
                                                                 "consumer_keys_absent_in_rev; rom_claim_families_* "
                                                                 "added"],
        "reading_candidates": ["reading_candidates", "Revelation candidates"],
        "how_these_are_used": ["how_these_are_used", "Revelation rules and hypotheses"],
        "john_key_crosswalk": ["rom_key_crosswalk", "the predecessor crosswalk, one book on"],
        "for_fable_end_review": ["for_fable_end_review", "Revelation items"],
        "gaps": ["gaps", "Romans G3 (census) -> Revelation G6 (census, U+27E6/7 measured); Romans G4 (16:25 marker) -> "
                         "null: WEB_EMPTY is empty; Romans G5 (WEB \\m at 8:37) -> null: no such line measured here; "
                         "Romans G6 (doxology hits) -> Revelation G7 (standing-clause hits); Revelation adds G2 "
                         "(letters' mid-verse marks) and G3 (7:5-8)"],
        "logic_changes": ["logic_changes", "Revelation changes from Romans"],
        "attribution": ["attribution", "same"], "self_assertions": ["self_assertions", "Revelation assertions"],
    }
    fam = {
        "diatribe_question": [None, "τί οὖν %s; no diatribe in Revelation" % c("rom_ti_oun")],
        "diatribe_question_control": [None, "as diatribe_question"],
        "diatribe_objector": [None, "ἐρεῖς οὖν %s" % c("rom_ereis_oun")],
        "diatribe_answer": [None, "μὴ γένοιτο %s" % c("rom_me_genoito")],
        "apostrophe": [None, "ὦ ἄνθρωπε %s" % c("rom_o_anthrope")], "apostrophe_control": [None, "as apostrophe"],
        "epistolary_frame": ["epistolary_frame", "Ἰωάννης ταῖς ἑπτὰ ἐκκλησίαις %s and χάρις ὑμῖν καὶ εἰρήνη %s replace "
                                                 "Παῦλος δοῦλος %s" % (c("prescript_ioannes"),
                                                                        c("salutation_charis_hymin"),
                                                                        c("rom_paulos_doulos"))],
        "epistolary_frame_control": [None, "εὐχαριστῶ / χάρις τῷ θεῷ: εὐχαριστῶ %s" % c("rom_eucharisto")],
        "disclosure": [None, "οὐ θέλω ... ὑμᾶς ἀγνοεῖν %s" % c("rom_disclosure")],
        "appeal": [None, "παρακαλῶ οὖν/δὲ ὑμᾶς %s" % c("rom_appeal")], "appeal_control": [None, "as appeal"],
        "travel_notice": [None, "ἐλθεῖν πρὸς ὑμᾶς / Σπανίαν / πορεύομαι %s" % c("rom_travel")],
        "commendation": [None, "συνίστημι δὲ ὑμῖν %s" % c("rom_synistemi_de_hymin")],
        "greeting": [None, "ἀσπάσασθε / ἀσπάζονται / ἀσπάζεται / ἀσπάζομαι %s" % c("rom_aspasasthe")],
        "benediction": ["epistolary_frame", "the grace benediction ἡ χάρις τοῦ κυρίου %s (Romans' claim form with "
                                            "ἡμῶν: %s); peace benediction %s" % (c("grace_benediction"),
                                                                                c("rom_grace_hemon"), c("rom_peace"))],
        "benediction_control": [None, "as benediction"],
        "citation": [None, "καθὼς γέγραπται %s; γέγραπται %s: Revelation alludes without citation formulae"
                     % (c("rom_kathos_gegraptai"), c("rom_gegraptai"))],
        "citation_control": [None, "as citation"],
        "inferential": [None, "ἄρα οὖν %s; διὰ τοῦτο %s (an ordinary connective, not a Revelation family here)"
                        % (c("rom_ara_oun"), c("rom_dia_touto"))],
        "transition": ["vision", "νυνὶ δέ %s; Revelation's turns are vision and audition formulae (μετὰ ταῦτα εἶδον "
                                 "%s)" % (c("rom_nyni_de"), c("meta_tauta_eidon"))],
        "transition_control": [None, "as transition"],
        "vocative": [None, "ἀδελφοί %s" % c("rom_adelphoi")],
        "doxology_amen": ["hymn", "ἀμήν %s" % c("amen")],
        "doxology": ["hymn", "ἡ δόξα καὶ τὸ κράτος %s; εἰς τοὺς αἰῶνας τῶν αἰώνων %s; Romans' forms (ᾧ/αὐτῷ ἡ δόξα, "
                             "εὐλογητός) %s" % (c("doxa_kai_kratos"), c("eis_tous_aionas_ton_aionon"), c("rom_doxa"))],
        "doxology_control": ["hymn_control", "as doxology"],
        "john_control": [None, "ἀμὴν ἀμήν %s; ἐγώ εἰμι %s (Revelation's ἐγώ εἰμι is measured inside the closure "
                               "family's ἐγώ εἰμι τὸ ἄλφα)" % (c("rom_amen_amen"), c("rom_ego_eimi"))],
        "cor_control": [None, "not run on Revelation; Romans measured περὶ δέ at 0"],
        "(no Romans counterpart)": ["letter, vision, audition, septet_seal, septet_trumpet, septet_bowl, septet_woe, "
                                    "beatitude, catalogue, closure",
                                    "Revelation families measured in formulae; Romans has none of these forms as "
                                    "families"],
    }
    rom_fams = ["DIATRIBE_QUESTION", "DIATRIBE_OBJECTOR", "ME_GENOITO", "APOSTROPHE", "APPEAL", "DISCLOSURE",
                "VOCATIVE", "CITATION", "INFERENTIAL", "NYNI_DE", "OU_MONON_DE", "PRESCRIPT", "THANKSGIVING", "TRAVEL",
                "COMMENDATION", "GREETING", "GRACE_BENEDICTION", "PEACE_BENEDICTION", "DOXOLOGY", "DOXOLOGY_AMEN"]
    to_rev = {"PRESCRIPT": "EPISTOLARY_FRAME", "GRACE_BENEDICTION": "GRACE_BENEDICTION", "DOXOLOGY": "DOXOLOGY",
              "DOXOLOGY_AMEN": "AMEN"}
    meas = {"DIATRIBE_QUESTION": "rom_ti_oun", "DIATRIBE_OBJECTOR": "rom_ereis_oun", "ME_GENOITO": "rom_me_genoito",
            "APOSTROPHE": "rom_o_anthrope", "APPEAL": "rom_appeal", "DISCLOSURE": "rom_disclosure",
            "VOCATIVE": "rom_adelphoi", "CITATION": "rom_kathos_gegraptai", "INFERENTIAL": "rom_ara_oun",
            "NYNI_DE": "rom_nyni_de", "OU_MONON_DE": "rom_ou_monon_de", "PRESCRIPT": "rom_paulos_doulos",
            "THANKSGIVING": "rom_eucharisto", "TRAVEL": "rom_travel", "COMMENDATION": "rom_synistemi_de_hymin",
            "GREETING": "rom_aspasasthe", "GRACE_BENEDICTION": "rom_grace_hemon", "PEACE_BENEDICTION": "rom_peace",
            "DOXOLOGY": "rom_doxa", "DOXOLOGY_AMEN": "amen"}
    csc = {k: [k, "same role"] for k in ("face", "face_equals_rp", "face_equals_sbl", "face_basis", "pairs_taken_from",
                                         "family_members", "family_role", "family_role_statement", "DEVICE_NO_ONSET",
                                         "DEVICE_NO_ONSET_statement", "claim_arm_evidence",
                                         "claim_arm_candidates_measured_clean", "claim_arm_statement")}
    csc["family_membership_notes"] = [None, "no Revelation family needs one; members are listed in family_members"]
    csc["doxology_hits"] = ["split_zone_hits", "the contested passage of Revelation is the standing clause"]
    csc["doxology_hits_statement"] = ["split_zone_hits_statement", "as doxology_hits"]
    csc["consumer_keys_absent_in_rom"] = ["consumer_keys_absent_in_rev", "Revelation absences"]
    for rf in rom_fams:
        rk = to_rev.get(rf)
        why = ("Revelation counterpart; the Romans form measures %s on Revelation" % c(meas[rf])) if rk else \
            ("no Revelation counterpart: the Romans form measures %s on Revelation" % c(meas[rf]))
        for suf in ("_PAIRS", "_SBL_ONLY_PAIRS"):
            csc[rf + suf] = [rk + suf if rk else None, why]
    return {"source": "Rom/rom_device_inventory.json sha256 %s (keys read by this lane's script); Romans builder "
                      "sha256 %s" % (ROM_INVENTORY_SHA, ROM_BUILDER_SHA),
            "top_level": top, "formula_families": fam, "citation_sweep_constants": csc,
            "formula_entry_fields": {"in_doxology": ["in_split_zone", "the contested passage of Revelation is the "
                                                                      "standing clause"],
                                     "sbl_absent_hits": ["sbl_only_verse_hits", "SBLGNT omits no Revelation verse; it "
                                                                                "adds 12:18"],
                                     "paragraph_overlay.rp_hits_on_web_paragraph_start_without_m_8_37":
                                         ["paragraph_overlay.rp_hits_on_web_midverse_paragraph_verse",
                                          "Romans' \\m gap has no Revelation counterpart"]}}


def fable_items(f, csc, gaps):
    items = [
        {"item": "the standing clause (RP/WEB 13:1 head, SBLGNT 12:18): whether it closes the dragon narrative or opens "
                 "the beast vision is a strategy question; the grade of the disclosure owed by a row there",
         "measurement": {"formulae_hitting_the_clause": gaps["G7"]["measured"]["formulae_hitting_the_clause"],
                         "clause_rp_13_1": gaps["G7"]["measured"]["clause_rp_13_1"],
                         "clause_sbl_12_18": gaps["G7"]["measured"]["clause_sbl_12_18"]}},
        {"item": "G2: may a verse-level [chapter, verse] pair stand for a letter opening whose RP mark falls mid-verse "
                 "(row grammar)?",
         "measurement": {"commission_and_tade_legei_in_one_verse_rp":
                         gaps["G2"]["measured"]["commission_and_tade_legei_in_one_verse_rp"],
                         "mark_between_count": gaps["G2"]["measured"]["mark_between_commission_end_and_tade_legei_count"]}},
        {"item": "claim arm: which family, if any, may carry a claim arm (closed_formula_clean is this lane's "
                 "mechanical test, not a grade)", "measurement": csc["claim_arm_candidates_measured_clean"]},
    ]
    sbl_only = {k[:-len("_SBL_ONLY_PAIRS")]: v for k, v in csc.items() if k.endswith("_SBL_ONLY_PAIRS") and v}
    if sbl_only:
        items.append({"item": "families with SBLGNT-only hits (the RP pairs exclude them): whether a sweep should "
                              "accept a claim resting on SBLGNT alone", "measurement": sbl_only})
    g6 = gaps["G6"]["measured"]["other_editorial_sign_or_bracket_count"]
    if g6:
        items.append({"item": "G6: characters classed as editorial signs outside U+2E00-U+2E03", "measurement": g6})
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
    out, A_, sel = build(root)
    bad = [n for n, ok in A_ if not ok]
    for n, ok in A_:
        print(("PASS " if ok else "FAIL ") + n)
    if bad:
        print("FAILED %d assertion(s); nothing written" % len(bad))
        return 1
    dest = Path(a.out) if a.out else root / "rev_device_inventory.json"
    data = (json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    dest.write_bytes(data)
    print("wrote %s sha256 %s" % (dest, hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
