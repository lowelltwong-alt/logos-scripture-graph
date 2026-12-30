#!/usr/bin/env python3
"""Luke Phase 0 device inventory builder (lane D; claude-opus-5-5, grader_fallback OW-25; grant OW-48).

Counts Luke's own structural signals on Greek skeletons in both Greek witnesses (Robinson-Pierpont primary, SBLGNT
secondary, OW-31) and the paragraph marks they fall against. Counts are of VERSES containing a form, per witness. It
decides no boundary, makes no ruling and is not a text-critical judgment.

Installable at SP/Luke. By default it reads its sibling inputs from its own directory, binds tools/luke_lib.py there by
exact path (luke_lib binds greek_lib at ../../greek_substrate/tools by exact path; sys.path is never changed) and
writes luke_device_inventory.json beside itself. --root DIR --out FILE redirect both. --selftest runs the synthetic
checks only and writes nothing. Exit status 0 only when every self-assertion holds.

Pattern grammar (skeleton words, matched on word boundaries over greek_lib.skeleton text): words separated by spaces;
'a|b' is a slot taking either word; '~N' between two slots admits 0..N intervening words; a leading '^' anchors the
first slot at the verse's first word. Pattern words are written below in accented Greek and reduced with
greek_lib.skeleton word by word; the inventory records the skeleton form.
"""
import argparse
import bisect
import hashlib
import importlib.util
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
BOOK = "Luke"
INPUTS = ["Luke_rp.txt", "Luke_sbl.txt", "Luke_web_clean.txt", "pmarks_Luke.json", "web_greek_offset_map.json",
          "verse_inventory.json", "web_greek_verse_check.json", "luke_stage_report.json", "tools/luke_lib.py",
          "../../greek_substrate/tools/greek_lib.py"]
PRODUCED_BY = {"attempt_id": "luke_p0_device_inventory_a1", "execution_id": "luke_p0_device_inventory_a1#e1",
               "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25)",
               "statement": "claude-opus-5-5 runs as the recorded OW-25 grader_fallback: a downgrade, not an equivalence",
               "authority": "OW-48 (authorization_ref lowell_chat_2026-12-09_m8_opus_orchestration_acts_mark_luke)",
               "builder": "_build_device_inventory_luke.py"}
ROM_INVENTORY_SHA = "ef8e4df71166858fa7c27a32c0f9df62a99557932bc6adeaf6706a9cc5c4efea"
ROM_BUILDER_SHA = "d829b6e501e8617aa69d302742f82c590c934e449ad3197244090d9bfd9f24be"
CITATION_SWEEP_SHA = "4d8efe39850b9c6579c5a7b6526de64965f006bcb7f16391c6cc26a9a1c550e9"
SIGLA = "⸀⸁⸂⸃⸄⸅"
SQUARE = "[]"
DOUBLE = "⟦⟧"
SIGN_PAIRS = (("⸂", "⸃"), ("⸄", "⸅"), ("[", "]"))
TRAVEL = ((9, 51), (19, 27))
L = None  # luke_lib, bound by bind()
G = None  # greek_lib, bound through luke_lib

# ---------------------------------------------------------------- lexeme form lists (exhaustiveness asserted)
POREU = ("πορεύου πορεύεσθαι πορεύομαι πορευόμενος πορευομένου πορευόμενον πορευομένῳ πορευόμενοι πορευομένων "
         "πορευόμεναι πορευομένοις πορευομένους ἐπορεύετο ἐπορεύοντο πορευθῆναι πορευθείς πορευθέντες πορευθέντος "
         "πορευθέντα πορευθῆτε πορευθῶ πορευθῇς πορεύεται πορεύσομαι πορεύεσθε πορευθεῖσαι πορευθεῖσα ἐπορεύθησαν "
         "ἐπορεύθη πορευόμεθα πορεύσονται πορεύθητι πορεύονται πορευθῇ πορεύσεται").split()
DOXAZ = ("δοξάζων δοξάζοντες δοξάζουσα ἐδόξαζον ἐδόξαζεν ἐδόξασεν ἐδόξασαν δοξαζόμενος δοξάσαι δοξάζειν "
         "δοξάζεσθαι δοξασθῇ").split()
ANABAIN = ("ἀναβαίνομεν ἀναβαίνων ἀνέβη ἀνέβησαν ἀναβαίνοντες ἀναβάντες ἀναβάς ἀναβαίνει ἀνέβαινεν ἀναβαίνειν "
           "ἀναβαινόντων ἀναβαίνουσιν ἀναβάντων").split()
FORM_LISTS = {"POREU": (POREU, ("πορευ", "επορευ")),
              "DOXAZ": (DOXAZ, ("δοξαζ", "εδοξαζ", "εδοξασ", "δοξασαι", "δοξασθ")),
              "ANABAIN": (ANABAIN, ("αναβαιν", "ανεβη", "ανεβαιν", "αναβαν", "αναβασ"))}
JER = "Ἰερουσαλήμ|Ἱερουσαλήμ|Ἱεροσόλυμα"

FORMULAE = []


def F(name, family, role, alts, gloss, **opt):
    FORMULAE.append(dict({"name": name, "family": family, "role": role, "alts": alts, "gloss": gloss}, **opt))


P, D, A = "|".join(POREU), "|".join(DOXAZ), "|".join(ANABAIN)
# narrative transitions
F("egeneto_de_verse_initial", "narrative_transition", "member", ["^ ἐγένετο δέ"],
  "ἐγένετο δέ 'and it happened' as the verse's first words")
F("kai_egeneto_verse_initial", "narrative_transition", "member", ["^ καὶ ἐγένετο"],
  "καὶ ἐγένετο 'and it happened' as the verse's first words")
F("meta_tauta_verse_initial", "narrative_transition", "member", ["^ καὶ μετὰ ταῦτα", "^ μετὰ ταῦτα", "^ μετὰ δὲ ταῦτα"],
  "(καὶ) μετὰ (δὲ) ταῦτα 'after these things' as the verse's first words")
F("egeneto_de", "narrative_transition_control", "control", ["ἐγένετο δέ"],
  "ἐγένετο δέ in any position (first form tried: it also takes 'there arose', e.g. 22:24)")
F("kai_egeneto", "narrative_transition_control", "control", ["καὶ ἐγένετο"],
  "καὶ ἐγένετο in any position (first form tried: it also takes 'and became / there was', e.g. 6:16, 8:24)")
F("meta_de_tauta", "narrative_transition_control", "control", ["μετὰ δὲ ταῦτα"], "μετὰ δὲ ταῦτα in any position")
F("egeneto_en_to", "narrative_transition", "member", ["ἐγένετο ἐν τῷ"], "ἐγένετο ἐν τῷ (+ infinitive) 'it happened while'")
F("egeneto_de_en_to", "narrative_transition", "member", ["ἐγένετο δὲ ἐν τῷ"], "ἐγένετο δὲ ἐν τῷ")
F("en_mia_ton_hemeron", "narrative_transition", "member", ["ἐν μιᾷ τῶν ἡμερῶν"], "ἐν μιᾷ τῶν ἡμερῶν 'on one of the days'")
F("meta_tauta", "narrative_transition_control", "control", ["μετὰ ταῦτα"],
  "μετὰ ταῦτα in any position (first form tried: it also takes 'afterwards' inside sayings, e.g. 12:4, 17:8)")
F("egeneto_any", "narrative_transition_control", "control", ["ἐγένετο"], "ἐγένετο in any context (transitional or not)")
F("kai_idou", "deictic", "member", ["καὶ ἰδού"], "καὶ ἰδού 'and behold'")
F("idou_any", "deictic_control", "control", ["ἰδού"], "ἰδού in any context")
# parable and teaching introductions
F("eipen_de_parabolen", "parable_introduction", "member", ["εἶπεν δὲ παραβολήν"], "εἶπεν δὲ παραβολήν")
F("elegen_de_parabolen", "parable_introduction", "member", ["ἔλεγεν δὲ παραβολήν"], "ἔλεγεν δὲ παραβολήν")
F("eipen_elegen_de_kai_parabolen", "parable_introduction", "member", ["εἶπεν|ἔλεγεν δὲ καὶ παραβολήν"],
  "εἶπεν or ἔλεγεν δὲ καὶ παραβολήν")
F("parable_intro_near", "parable_introduction", "member", ["εἶπεν|εἶπε|ἔλεγεν|ἔλεγε|λέγειν ~6 παραβολήν"],
  "a verb of saying followed within six words by παραβολήν (accusative)")
F("parable_intro_wide", "parable_introduction_control", "control", ["εἶπεν|εἶπε|ἔλεγεν|ἔλεγε|λέγειν ~20 παραβολήν"],
  "the same verbs followed within twenty words by παραβολήν")
F("parabolen_then_verb", "parable_introduction_control", "control", ["παραβολήν ~4 εἶπεν|εἶπε|ἔλεγεν|ἔλεγε|λέγεις|λέγει"],
  "παραβολήν followed within four words by a verb of saying")
F("parabolen_any", "parable_introduction_control", "control", ["παραβολήν"], "παραβολήν (accusative) in any context")
F("parabole_any_case", "parable_introduction_control", "control", ["παραβολή|παραβολήν|παραβολῆς|παραβολαῖς|παραβολαί|παραβολάς"],
  "παραβολή in any case")
F("amen_lego_hymin", "solemn_saying", "member", ["ἀμὴν λέγω ὑμῖν"], "ἀμὴν λέγω ὑμῖν 'truly I say to you'")
F("amen_lego_soi", "solemn_saying", "member", ["ἀμὴν λέγω σοι"], "ἀμὴν λέγω σοι 'truly I say to you (sg.)'")
F("amen_soi_lego", "solemn_saying", "member", ["ἀμήν σοι λέγω"], "ἀμήν σοι λέγω (the same formula, pronoun first)")
F("alethos_lego_hymin", "solemn_saying_control", "control", ["ἀληθῶς λέγω ὑμῖν"], "ἀληθῶς λέγω ὑμῖν")
F("nai_lego_hymin", "solemn_saying_control", "control", ["ναὶ λέγω ὑμῖν"], "ναὶ λέγω ὑμῖν")
F("amen_any", "solemn_saying_control", "control", ["ἀμήν"], "ἀμήν in any context")
F("lego_de_hymin", "teaching_formula", "member", ["λέγω δὲ ὑμῖν"], "λέγω δὲ ὑμῖν 'but I say to you'")
F("lego_gar_hymin", "teaching_formula_control", "control", ["λέγω γὰρ ὑμῖν"], "λέγω γὰρ ὑμῖν")
F("lego_hymin_any", "teaching_formula_control", "control", ["λέγω ὑμῖν"], "λέγω ὑμῖν, contiguous, any context")
# citation formulae
F("kathos_gegraptai", "citation_formula", "member", ["καθὼς γέγραπται"], "καθὼς γέγραπται 'as it is written'")
F("hos_gegraptai", "citation_formula", "member", ["ὡς γέγραπται"], "ὡς γέγραπται 'as it is written'")
F("houtos_gegraptai", "citation_formula", "member", ["οὕτως γέγραπται"], "οὕτως γέγραπται 'thus it is written'")
F("gegraptai_gar", "citation_formula", "member", ["γέγραπται γάρ"], "γέγραπται γάρ 'for it is written'")
F("gegraptai_hoti", "citation_formula", "member", ["γέγραπται ὅτι"], "γέγραπται ὅτι 'it is written that'")
F("peri_hou_gegraptai", "citation_formula", "member", ["περὶ οὗ γέγραπται"], "περὶ οὗ γέγραπται 'of whom it is written'")
F("gegraptai_introducing", "citation_formula", "member", ["γέγραπται"],
  "γέγραπται followed at once by a comma, a raised dot or a colon in the witness (it introduces the quotation)",
  next_char_in=",··:")
F("en_biblo", "citation_formula", "member", ["ἐν βίβλῳ"], "ἐν βίβλῳ 'in the book (of)'")
F("gegraptai_any", "citation_formula_control", "control", ["γέγραπται"], "γέγραπται in any context")
F("gegrammen_any", "citation_formula_control", "control", ["γεγραμμένον|γεγραμμένα|γεγραμμένων|γεγραμμένοις|γεγραμμένης"],
  "the participle γεγραμμέν- in any context")
# journey notices
F("journey_poreu_eis_ierousalem", "journey_notice", "member", [P + " ~4 εἰς " + JER],
  "a form of πορεύομαι followed within four words by εἰς Ἰερουσαλήμ / Ἱεροσόλυμα")
F("journey_eis_ierousalem_poreu", "journey_notice", "member", ["εἰς " + JER + " ~4 " + P],
  "εἰς Ἰερουσαλήμ / Ἱεροσόλυμα followed within four words by a form of πορεύομαι")
F("journey_anabain_eis", "journey_notice", "member", [A + " ~2 εἰς " + JER],
  "a form of ἀναβαίνω followed within two words by εἰς Ἰερουσαλήμ / Ἱεροσόλυμα")
F("journey_prosopon_esterixen", "journey_notice", "member", ["τὸ πρόσωπον ~1 ἐστήριξεν|ἐστήρισεν"],
  "τὸ πρόσωπον (αὐτοῦ) ἐστήριξεν / ἐστήρισεν 'set his face'")
F("journey_prosopon_poreuomenon", "journey_notice", "member", ["τὸ πρόσωπον ~2 πορευόμενον"],
  "τὸ πρόσωπον ... πορευόμενον 'his face was going'")
F("journey_poreian_poioumenos", "journey_notice", "member", ["πορείαν ποιούμενος"], "πορείαν ποιούμενος 'making his way'")
F("eis_ierousalem_any", "journey_notice_control", "control", ["εἰς " + JER], "εἰς Ἰερουσαλήμ / Ἱεροσόλυμα in any context")
F("ierousalem_any", "journey_notice_control", "control", [JER + "|Ἱεροσολύμων|Ἱεροσολύμοις"], "Jerusalem, either spelling, any case")
F("poreu_any", "journey_notice_control", "control", [P], "any listed form of πορεύομαι")
# necessity and today (lexical counts, not devices)
F("dei", "necessity_today", "lexical", ["δεῖ"], "δεῖ 'it is necessary'")
F("edei", "necessity_today", "lexical", ["ἔδει"], "ἔδει 'it was necessary'")
F("semeron", "necessity_today", "lexical", ["σήμερον"], "σήμερον 'today'")
# response formulae
F("doxazon_ton_theon", "glorifying_god", "member", ["δοξάζων τὸν θεόν"], "δοξάζων τὸν θεόν")
F("edoxazon_ton_theon", "glorifying_god", "member", ["ἐδόξαζον τὸν θεόν"], "ἐδόξαζον τὸν θεόν")
F("doxazo_ton_theon", "glorifying_god", "member", [D + " ~2 τὸν θεόν"], "a form of δοξάζω followed within two words by τὸν θεόν")
F("doxazo_any", "glorifying_god_control", "control", [D], "any listed form of δοξάζω")
F("me_phobou", "fear_not", "member", ["μὴ φοβοῦ"], "μὴ φοβοῦ 'do not fear' (sg.)")
F("me_phobeisthe", "fear_not", "member", ["μὴ φοβεῖσθε"], "μὴ φοβεῖσθε 'do not fear' (pl.)")
F("me_oun_phobeisthe", "fear_not", "member", ["μὴ οὖν φοβεῖσθε"], "μὴ οὖν φοβεῖσθε 'do not fear, then' (pl.)")
F("me_phobethete", "fear_not_control", "control", ["μὴ φοβηθῆτε"], "μὴ φοβηθῆτε (aorist subjunctive)")
# blessing and woe
F("makarioi", "beatitude", "member", ["μακάριοι"], "μακάριοι 'blessed (are)'")
F("makari_any", "beatitude_control", "control", ["μακάριος|μακαρία|μακάριοι|μακάριαι"], "μακάριος in any listed form")
F("ouai_hymin", "woe", "member", ["οὐαὶ ὑμῖν"], "οὐαὶ ὑμῖν 'woe to you'")
F("ouai_any", "woe_control", "control", ["οὐαί"], "οὐαί in any context")
# growth notices
F("to_de_paidion_euxanen", "growth_notice", "member", ["τὸ δὲ παιδίον ηὔξανεν|ηὔξανε"],
  "τὸ δὲ παιδίον ηὔξανεν / ηὔξανε 'and the child grew' (with or without the movable nu)")
F("to_de_paidion_euxanen_nu_only", "growth_notice_control", "control", ["τὸ δὲ παιδίον ηὔξανεν"],
  "first form tried: with the movable nu only; it misses SBLGNT's ηὔξανε at 1:80")
F("proekopten", "growth_notice", "member", ["προέκοπτεν"], "προέκοπτεν 'advanced'")
F("euxan_any", "growth_notice_control", "control", ["ηὔξανεν|ηὔξησεν|ηὔξανε"], "ηὔξανεν / ηὔξησεν in any context")
F("ekrataiouto", "growth_notice_control", "control", ["ἐκραταιοῦτο"], "ἐκραταιοῦτο 'became strong'")
# Romans' families, measured in Luke so that the crosswalk carries a measurement (romans_key_crosswalk)
for _n, _alts, _g in [
        ("rom_ti_oun_eroumen", ["τί οὖν ἐροῦμεν"], "Romans diatribe question"),
        ("rom_ti_oun", ["τί οὖν"], "Romans diatribe question, any continuation"),
        ("rom_ereis_oun", ["ἐρεῖς οὖν"], "Romans diatribe objector"),
        ("rom_me_genoito", ["μὴ γένοιτο"], "Romans diatribe answer"),
        ("rom_o_anthrope", ["ὦ ἄνθρωπε"], "Romans apostrophe"),
        ("rom_anthrope_any", ["ἄνθρωπε"], "Romans apostrophe control"),
        ("rom_paulos_doulos", ["Παῦλος δοῦλος"], "Romans epistolary prescript"),
        ("rom_charis_hymin", ["χάρις ὑμῖν"], "Romans epistolary salutation"),
        ("rom_ou_thelo_agnoein", ["οὐ θέλω ~2 ἀγνοεῖν"], "Romans disclosure formula"),
        ("rom_parakalo_hymas", ["παρακαλῶ ~1 ὑμᾶς"], "Romans appeal formula"),
        ("rom_synistemi", ["συνίστημι"], "Romans commendation"),
        ("rom_aspasasthe", ["ἀσπάσασθε"], "Romans greeting"),
        ("rom_he_charis_tou_kyriou", ["ἡ χάρις τοῦ κυρίου"], "Romans grace benediction"),
        ("rom_theos_tes_eirenes", ["θεὸς τῆς εἰρήνης"], "Romans peace benediction"),
        ("rom_eis_tous_aionas", ["εἰς τοὺς αἰῶνας"], "Romans doxology control"),
        ("rom_ara_oun", ["ἄρα οὖν"], "Romans inferential"),
        ("rom_dia_touto", ["διὰ τοῦτο"], "Romans inferential"),
        ("rom_nyni_de", ["νυνὶ δέ"], "Romans transition"),
        ("rom_ou_monon_de", ["οὐ μόνον δέ"], "Romans transition"),
        ("rom_adelphoi", ["ἀδελφοί"], "Romans vocative")]:
    F(_n, "romans_control", "control", _alts, _g + ", measured in Luke")

CONST_FAMILIES = [
    ("NARRATIVE_TRANSITION", ["egeneto_de_verse_initial", "kai_egeneto_verse_initial", "egeneto_en_to",
                              "egeneto_de_en_to", "en_mia_ton_hemeron", "meta_tauta_verse_initial"], "onset_candidate"),
    ("PARABLE_INTRODUCTION", ["eipen_de_parabolen", "elegen_de_parabolen", "eipen_elegen_de_kai_parabolen",
                              "parable_intro_near"], "onset_candidate"),
    ("JOURNEY", ["journey_poreu_eis_ierousalem", "journey_eis_ierousalem_poreu", "journey_anabain_eis",
                 "journey_prosopon_esterixen", "journey_prosopon_poreuomenon", "journey_poreian_poioumenos"],
     "onset_candidate"),
    ("CITATION", ["kathos_gegraptai", "hos_gegraptai", "houtos_gegraptai", "gegraptai_gar", "gegraptai_hoti",
                  "peri_hou_gegraptai", "gegraptai_introducing", "en_biblo"], "onset_candidate"),
    ("KAI_IDOU", ["kai_idou"], "device_constant"),
    ("AMEN_LEGO", ["amen_lego_hymin", "amen_lego_soi", "amen_soi_lego"], "device_constant"),
    ("LEGO_DE_HYMIN", ["lego_de_hymin"], "device_constant"),
    ("GROWTH_NOTICE", ["to_de_paidion_euxanen", "proekopten"], "device_constant"),
    ("GLORIFYING_GOD", ["doxazon_ton_theon", "edoxazon_ton_theon", "doxazo_ton_theon"], "device_constant"),
    ("FEAR_NOT", ["me_phobou", "me_phobeisthe", "me_oun_phobeisthe"], "device_constant"),
    ("MAKARIOI", ["makarioi"], "device_constant"),
    ("OUAI_HYMIN", ["ouai_hymin"], "device_constant"),
]
WEB_TRIGGERS = {"NARRATIVE_TRANSITION": r"\bit happened\b", "PARABLE_INTRODUCTION": r"\bparable\b",
                "JOURNEY": r"\bjerusalem\b", "CITATION": r"\bwritten\b", "KAI_IDOU": r"\bbehold\b",
                "AMEN_LEGO": r"\bmost certainly\b", "LEGO_DE_HYMIN": r"\bbut i (?:tell|say to) you\b",
                "GROWTH_NOTICE": r"\bgrew\b", "GLORIFYING_GOD": r"\bglorif",
                "FEAR_NOT": r"\b(?:don.t|do not) (?:be afraid|fear)\b|\bfear not\b", "MAKARIOI": r"\bblessed are\b",
                "OUAI_HYMIN": r"\bwoe to you\b", "SEMERON": r"\btoday\b"}
CANDIDATES = [
    ("parable_introduction", "εἶπεν or ἔλεγεν, with παραβολήν",
     "5:36 6:39 12:16 13:6 14:7 15:3 18:1 18:9 19:11 20:9 21:29", "PARABLE_INTRODUCTION",
     ["parable_intro_wide", "parabolen_then_verb", "parabolen_any", "parabole_any_case"]),
    ("amen_lego", "ἀμὴν λέγω ὑμῖν (or σοι)", "4:24 12:37 18:17 18:29 21:32 23:43", "AMEN_LEGO",
     ["alethos_lego_hymin", "nai_lego_hymin", "amen_any", "lego_hymin_any"]),
    ("citation_formula", "a citation formula", "2:23 3:4 4:4 4:8 4:10 7:27 19:46 24:46", "CITATION",
     ["gegraptai_any", "gegrammen_any"]),
    ("journey_notice", "a journey notice toward Jerusalem", "9:51 9:53 13:22 13:33 17:11 18:31 19:11 19:28", "JOURNEY",
     ["eis_ierousalem_any", "ierousalem_any", "poreu_any"]),
    ("growth_notice", "the growth notices", "1:80 2:40 2:52", "GROWTH_NOTICE", ["euxan_any", "ekrataiouto"]),
    ("fear_not", "μὴ φοβοῦ or μὴ φοβεῖσθε", "1:13 1:30 2:10 5:10 8:50 12:7 12:32", "FEAR_NOT", ["me_phobethete"]),
    ("semeron", "σήμερον", "2:11 4:21 5:26 12:28 13:32 13:33 19:5 19:9 22:34 22:61 23:43", "SEMERON", []),
    ("glorifying_god", "δοξάζω with τὸν θεόν", "2:20 5:25 5:26 7:16 13:13 17:15 18:43 23:47", "GLORIFYING_GOD",
     ["doxazo_any"]),
]
FAMILY_MEMBERS = {f: m for f, m, _ in CONST_FAMILIES}
FAMILY_MEMBERS["SEMERON"] = ["semeron"]

ROM_TOP = ["book", "produced_by", "witness", "numbering", "numbering_face", "numbering_face_obligation_on_consumers",
           "method", "inputs", "web_format", "totals", "position_census", "formulae", "paragraph_marks",
           "citation_sweep_constants", "reading_candidates", "how_these_are_used", "john_key_crosswalk",
           "for_fable_end_review", "gaps", "logic_changes", "attribution", "self_assertions"]
ROM_TOP_MAP = {
    "numbering": ("numbering", "same shape; Luke has 2 zones of two kinds (17:36 web_empty_marker, 23:17 absent_in_sbl)"),
    "position_census": (None, "not in the brief's Luke key set; each Luke formula carries verse_initial_rp / "
                               "verse_initial_sbl, the position an onset consumer reads"),
    "john_key_crosswalk": ("romans_key_crosswalk", "Luke's model of form is Romans, not John"),
    "gaps": ("gaps", "Luke's gaps are G3-G7 of its own brief; Romans' G3-G6 measured different questions"),
    "totals": ("totals", "same role; Luke adds zones by kind and the pilcrow totals"),
}
ROM_FAMILIES = {
    "diatribe_question": (None, ["rom_ti_oun_eroumen", "rom_ti_oun"]),
    "diatribe_question_control": (None, ["rom_ti_oun"]),
    "diatribe_objector": (None, ["rom_ereis_oun"]),
    "diatribe_answer": (None, ["rom_me_genoito"]),
    "apostrophe": (None, ["rom_o_anthrope"]),
    "apostrophe_control": (None, ["rom_anthrope_any"]),
    "epistolary_frame": (None, ["rom_paulos_doulos", "rom_charis_hymin"]),
    "epistolary_frame_control": (None, ["rom_charis_hymin"]),
    "disclosure": (None, ["rom_ou_thelo_agnoein"]),
    "appeal": (None, ["rom_parakalo_hymas"]),
    "appeal_control": (None, ["rom_parakalo_hymas"]),
    "travel_notice": ("journey_notice", ["journey_poreu_eis_ierousalem", "poreu_any"]),
    "commendation": (None, ["rom_synistemi"]),
    "greeting": (None, ["rom_aspasasthe"]),
    "benediction": (None, ["rom_he_charis_tou_kyriou", "rom_theos_tes_eirenes"]),
    "benediction_control": (None, ["rom_theos_tes_eirenes"]),
    "citation": ("citation_formula", ["kathos_gegraptai", "gegraptai_gar"]),
    "citation_control": ("citation_formula_control", ["gegraptai_any"]),
    "inferential": (None, ["rom_ara_oun", "rom_dia_touto"]),
    "transition": (None, ["rom_nyni_de", "rom_ou_monon_de"]),
    "transition_control": (None, ["rom_nyni_de"]),
    "vocative": (None, ["rom_adelphoi"]),
    "doxology_amen": (None, ["amen_any"]),
    "doxology": (None, ["rom_eis_tous_aionas"]),
    "doxology_control": (None, ["rom_eis_tous_aionas"]),
    "john_control": (None, ["meta_tauta"]),
    "cor_control": (None, []),
}
ROM_CSC = ["face", "face_equals_rp", "face_equals_sbl", "face_basis", "pairs_taken_from", "family_membership_notes",
           "family_members", "family_role", "family_role_statement", "DIATRIBE_QUESTION_PAIRS",
           "DIATRIBE_QUESTION_SBL_ONLY_PAIRS", "DIATRIBE_OBJECTOR_PAIRS", "DIATRIBE_OBJECTOR_SBL_ONLY_PAIRS",
           "ME_GENOITO_PAIRS", "ME_GENOITO_SBL_ONLY_PAIRS", "APOSTROPHE_PAIRS", "APOSTROPHE_SBL_ONLY_PAIRS",
           "APPEAL_PAIRS", "APPEAL_SBL_ONLY_PAIRS", "DISCLOSURE_PAIRS", "DISCLOSURE_SBL_ONLY_PAIRS", "VOCATIVE_PAIRS",
           "VOCATIVE_SBL_ONLY_PAIRS", "CITATION_PAIRS", "CITATION_SBL_ONLY_PAIRS", "INFERENTIAL_PAIRS",
           "INFERENTIAL_SBL_ONLY_PAIRS", "NYNI_DE_PAIRS", "NYNI_DE_SBL_ONLY_PAIRS", "OU_MONON_DE_PAIRS",
           "OU_MONON_DE_SBL_ONLY_PAIRS", "PRESCRIPT_PAIRS", "PRESCRIPT_SBL_ONLY_PAIRS", "THANKSGIVING_PAIRS",
           "THANKSGIVING_SBL_ONLY_PAIRS", "TRAVEL_PAIRS", "TRAVEL_SBL_ONLY_PAIRS", "COMMENDATION_PAIRS",
           "COMMENDATION_SBL_ONLY_PAIRS", "GREETING_PAIRS", "GREETING_SBL_ONLY_PAIRS", "GRACE_BENEDICTION_PAIRS",
           "GRACE_BENEDICTION_SBL_ONLY_PAIRS", "PEACE_BENEDICTION_PAIRS", "PEACE_BENEDICTION_SBL_ONLY_PAIRS",
           "DOXOLOGY_PAIRS", "DOXOLOGY_SBL_ONLY_PAIRS", "DOXOLOGY_AMEN_PAIRS", "DOXOLOGY_AMEN_SBL_ONLY_PAIRS",
           "doxology_hits", "doxology_hits_statement", "DEVICE_NO_ONSET", "DEVICE_NO_ONSET_statement",
           "claim_arm_evidence", "claim_arm_candidates_measured_clean", "claim_arm_statement",
           "consumer_keys_absent_in_rom"]
ROM_CSC_MAP = {"CITATION_PAIRS": "CITATION_PAIRS", "CITATION_SBL_ONLY_PAIRS": "CITATION_SBL_ONLY_PAIRS",
               "TRAVEL_PAIRS": "JOURNEY_PAIRS", "TRAVEL_SBL_ONLY_PAIRS": "JOURNEY_SBL_ONLY_PAIRS",
               "consumer_keys_absent_in_rom": "consumer_keys_absent_in_luke"}

LOGIC_CHANGES = [
    {"change": "luke_lib is bound in place of rom_lib (exact path, importlib), and the greek_lib it binds is checked to "
               "be the one at root/../../greek_substrate/tools", "reason": "book library; the same no-sys.path rule"},
    {"change": "pattern grammar: a slot may take alternate words ('a|b') and each gap carries its own width ('~N'); "
               "Romans used whole alternates and one fixed GAP of 4 between ' ... ' segments",
     "reason": "Luke's journey and glorifying formulae need verb-form slots (forms of πορεύομαι, ἀναβαίνω, δοξάζω) and "
               "the parable introductions need a measured window (near 6, wide 20)"},
    {"change": "pattern words are written in accented Greek and reduced word by word with greek_lib.skeleton when "
               "compiled; the inventory records the skeleton form",
     "reason": "one reduction for patterns and text; no hand-typed final-sigma or accent errors"},
    {"change": "matching is a regex over the skeleton string with (?<!\\S)/(?!\\S) word edges, mapped back to raw "
               "word runs; every hit is re-checked with greek_lib.bounded_find at its own offset and with "
               "luke_lib.bounded_in", "reason": "word-bounded by construction, and checked by the library's own edge rule"},
    {"change": "word runs are split at the characters greek_lib.skeleton turns into spaces (Unicode P, S, Z, except "
               "ELISION) rather than Romans' L/M/N-or-ELISION test; asserted equal to skeleton(verse).split() in "
               "every verse", "reason": "the tokenisation is the skeleton's own, so a hit's raw span is exact"},
    {"change": "every hit's quotation is kept per verse (quotes_rp / quotes_sbl are lists); Romans kept the first",
     "reason": "every quotation is collated at tier byte, so a consumer can bind any of them"},
    {"change": "verse_initial_rp / verse_initial_sbl replace Romans' five-class position census and positions "
               "constraint", "reason": "no Luke formula needs a sentence-position constraint; an onset consumer "
                                       "reads verse-initial hits"},
    {"change": "the one constraint is next_char_in (the character right after the last word), used by "
               "gegraptai_introducing; Romans' followed_by_punct read the whole separator",
     "reason": "it separates 'Γέγραπται,' (introducing a quotation) from 'τί γέγραπται;' (a question)"},
    {"change": "SBLGNT square brackets are handled beside the U+2E00 signs: hits with a bracket inside are listed, "
               "and every formula is re-run on SBLGNT with every sign and bracket deleted to show the lists do not "
               "change", "reason": "Luke's SBLGNT prints 4 bracket pairs (22:19-20, 24:40, 24:51, 24:52)"},
    {"change": "zones are 17:36 (web_empty_marker) and 23:17 (absent_in_sbl); in_zones replaces in_doxology and "
               "sbl_absent_hits", "reason": "Luke's numbering zones"},
    {"change": "mid-verse RP pilcrow offsets are converted from the pre-removal body to Luke_rp.txt indices (less the "
               "leading pilcrow where the verse also opens with one) and every hit is placed before or after them "
               "(G7)", "reason": "Luke has 5 mid-verse pilcrows, 3 in verses that also open with one"},
    {"change": "SBLGNT sign and bracket pairs are matched with a stack across verse lines and cross-verse spans are "
               "reported with the hits inside them (G5)", "reason": "the 22:19-20 bracket pair crosses a verse"},
    {"change": "form lists (πορεύομαι, δοξάζω, ἀναβαίνω) are asserted exhaustive over Luke's bytes by a prefix "
               "census of both witnesses", "reason": "a slot of listed forms must not silently miss a form Luke prints"},
    {"change": "travel_narrative_range and WEB poetry-line verses are overlays only (counts of family hits against "
               "them)", "reason": "the brief makes both a strategy-lane candidate, not a pattern"},
]

HOW = [
    "Every list is a fact (which verses carry which form, per witness). None is a boundary, and none is a ruling.",
    "Every ref is on the WEB face, which equals the RP face in all 1150 verses; SBLGNT parts from it only at 23:17, "
    "which it does not print. Convert through luke_lib.web_to_greek and ask luke_lib.sbl_prints; never by arithmetic "
    "and never over range(1, count + 1), which drops 17:37.",
    "A refrain CLOSES a unit, and a seam is assessed from BOTH sides: a formula at verse V is a hypothesis about the "
    "seam between V-1 and V, to be tested against what closes at V-1 and against both paragraph-mark sets.",
    "Hypothesis to test, not a finding: a narrative transition standing first in its verse (verse_initial_rp) may open "
    "a scene; one inside a verse may not.",
    "Hypothesis to test: a parable introduction opens a teaching unit whose end is found from the other side (the "
    "parable's close or its interpretive saying), not from the next introduction.",
    "A journey notice is evidence for the strategy lane's travel-narrative frame; 9:51-19:27 is that lane's candidate, "
    "not a pattern, and travel_narrative_range only shows where the families fall against it.",
    "Where RP and SBLGNT disagree on a hit (witness_disagreements), quote RP (primary) and disclose the SBLGNT reading; "
    "never prefer one.",
    "A hit inside 23:17 exists in RP only; SBLGNT's empty list there is absence, never a zero and never a disagreement.",
    "17:36 is a WEB marker, not a verse: no list holds it and no row may cite it as text.",
    "A mid-verse RP pilcrow (gaps.G7) puts a paragraph start inside a verse; a hit after it is a mid-verse onset "
    "candidate, a hit before it is not; the row grammar decides whether a row may cut a verse.",
    "δεῖ, ἔδει and σήμερον are lexical counts, not structural devices: they carry no citation_sweep constant.",
    "Controls show what a broader form would add; a family's _PAIRS are its member formulae only.",
    "DEVICE_NO_ONSET is empty: no Luke ruling restricts onsets at any device.",
]


# ---------------------------------------------------------------- binding and helpers
def bind(root):
    global L, G
    path = (root / "tools" / "luke_lib.py").resolve()
    have = sys.modules.get("luke_lib")
    if have is not None and Path(have.__file__).resolve() != path:
        raise SystemExit("luke_lib already bound to %s" % have.__file__)
    if have is None:
        spec = importlib.util.spec_from_file_location("luke_lib", path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["luke_lib"] = mod
        spec.loader.exec_module(mod)
        have = mod
    L = have
    G = sys.modules["greek_lib"]
    want = (root.parent.parent / "greek_substrate" / "tools" / "greek_lib.py").resolve()
    if Path(G.__file__).resolve() != want:
        raise SystemExit("greek_lib bound at %s, not %s" % (G.__file__, want))
    if L.SPBOOK.resolve() != root.resolve():
        raise SystemExit("luke_lib reads %s, not the root %s" % (L.SPBOOK, root))


def ref(k):
    return "%s.%d.%d" % (BOOK, k[0], k[1])


def vk(s):
    c, v = s.split(".")[-2:]
    return (int(c), int(v))


def ck(s):
    c, v = s.split(":")
    return (int(c), int(v))


def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _sep(ch):
    return ch not in G.ELISION and unicodedata.category(ch)[0] in "PSZ"


def tokenize(raw):
    out, i, n = [], 0, len(raw)
    while i < n:
        if _sep(raw[i]):
            i += 1
            continue
        j = i
        while j < n and not _sep(raw[j]):
            j += 1
        s = G.skeleton(raw[i:j])
        if s:
            out.append((i, j, s))
        i = j
    return out


def prep_verse(raw):
    runs = tokenize(raw)
    toks = [r[2] for r in runs]
    starts, p = [], 0
    for t in toks:
        starts.append(p)
        p += len(t) + 1
    return {"raw": raw, "runs": runs, "toks": toks, "sk": " ".join(toks), "starts": starts}


def compile_alt(alt):
    toks = alt.split()
    anchor = bool(toks) and toks[0] == "^"
    if anchor:
        toks = toks[1:]
    slots, gap = [], 0
    for t in toks:
        if re.fullmatch(r"~\d+", t):
            gap = int(t[1:])
            continue
        words = []
        for w in t.split("|"):
            s = G.skeleton(w)
            if not s or " " in s:
                raise ValueError("bad pattern word %r" % w)
            if s not in words:
                words.append(s)
        slots.append((gap, words))
        gap = 0
    body = ""
    for i, (gp, words) in enumerate(slots):
        w = "(?:" + "|".join(re.escape(x) for x in sorted(words, key=lambda s: (-len(s), s))) + ")"
        body = w if i == 0 else body + ((" (?:\\S+ ){0,%d}" % gp) if gp else " ") + w
    display = ("^ " if anchor else "") + " ".join((("~%d " % gp) if gp else "") + "|".join(ws) for gp, ws in slots)
    return {"bounded": re.compile(("^" if anchor else "(?<!\\S)") + body + "(?!\\S)"),
            "substring": re.compile(("^" if anchor else "") + body), "display": display}


COMPILED = {}


def compile_all():
    for f in FORMULAE:
        COMPILED[f["name"]] = dict(f, compiled=[compile_alt(a) for a in f["alts"]])


def find_hits(spec, pv):
    out, seen = [], set()
    for alt in spec["compiled"]:
        for m in alt["bounded"].finditer(pv["sk"]):
            s, e = m.start(), m.end()
            ti = bisect.bisect_left(pv["starts"], s)
            tj = bisect.bisect_right(pv["starts"], e - 1) - 1
            rs, rend = pv["runs"][ti][0], pv["runs"][tj][1]
            nc = spec.get("next_char_in")
            if nc is not None and not (rend < len(pv["raw"]) and pv["raw"][rend] in nc):
                continue
            if (rs, rend) in seen:
                continue
            seen.add((rs, rend))
            out.append({"sk": m.group(0), "sk_start": s, "tok": ti, "tok_end": tj, "raw_start": rs, "raw_end": rend,
                        "quote": pv["raw"][rs:rend]})
    out.sort(key=lambda h: (h["raw_start"], h["raw_end"]))
    return out


def run(spec, prepw):
    hits, sub, bnd = {}, [], []
    for k in sorted(prepw):
        pv = prepw[k]
        h = find_hits(spec, pv)
        if h:
            hits[k] = h
        if any(a["substring"].search(pv["sk"]) for a in spec["compiled"]):
            sub.append(k)
        if any(a["bounded"].search(pv["sk"]) for a in spec["compiled"]):
            bnd.append(k)
    return {"hits": hits, "substring": sub, "bounded_unconstrained": bnd}


def compare(name, prep_rp, prep_sbl, absent):
    """the verse lists, the disagreements (symmetric difference less the verses SBLGNT does not print) and the RP
    hits inside those verses"""
    r, s = run(COMPILED[name], prep_rp), run(COMPILED[name], prep_sbl)
    vr, vs = set(r["hits"]), set(s["hits"])
    return r, s, sorted((vr ^ vs) - set(absent)), sorted(vr & set(absent))


# ---------------------------------------------------------------- selftest (synthetic lines)
def selftest():
    cases = []

    def case(name, ok):
        cases.append({"case": name, "result": "PASS" if ok else "FAIL"})

    def hits(name, raw):
        return find_hits(COMPILED[name], prep_verse(raw))

    r1 = "Καὶ ἐγένετο ἐν τῷ εἶναι αὐτὸν ἐν μιᾷ τῶν πόλεων"
    h = hits("kai_egeneto", r1)
    case("narrative transition: καὶ ἐγένετο hits once, quote 'Καὶ ἐγένετο', collated at byte, word-bounded",
         len(h) == 1 and h[0]["quote"] == "Καὶ ἐγένετο" and L.collate(h[0]["quote"], r1) == "byte"
         and G.bounded_find(prep_verse(r1)["sk"], h[0]["sk"], 0) == 0)
    case("narrative transition: the same line hits egeneto_en_to", bool(hits("egeneto_en_to", r1)))
    case("no word boundary, no hit: 'ἐγένετοδέ' does not hit ἐγένετο δέ", not hits("egeneto_de", "ἐγένετοδέ τι"))
    r2 = "Εἶπεν δὲ παραβολὴν πρὸς αὐτούς"
    case("parable introduction: εἶπεν δὲ παραβολήν hits", bool(hits("eipen_de_parabolen", r2)))
    r3 = "Ἔλεγεν δὲ πρὸς τοὺς κεκλημένους παραβολήν"
    case("parable window: four words between hits parable_intro_near and not elegen_de_parabolen",
         bool(hits("parable_intro_near", r3)) and not hits("elegen_de_parabolen", r3))
    r4 = "καθὼς γέγραπται ἐν νόμῳ κυρίου ὅτι"
    case("citation formula: καθὼς γέγραπται hits", bool(hits("kathos_gegraptai", r4)))
    case("citation formula: 'Γέγραπται,' hits gegraptai_introducing; 'γέγραπται;' does not",
         bool(hits("gegraptai_introducing", "λέγων αὐτοῖς, Γέγραπται, Ὁ οἶκός μου"))
         and not hits("gegraptai_introducing", "Ἐν τῷ νόμῳ τί γέγραπται; πῶς"))
    r5 = "Ἀμὴν λέγω ὑμῖν ὅτι οὐδεὶς προφήτης"
    case("solemn saying: ἀμὴν λέγω ὑμῖν hits; ἀμὴν λέγω σοι does not",
         bool(hits("amen_lego_hymin", r5)) and not hits("amen_lego_soi", r5))
    r6 = "καὶ ⸀ἐγένετο ἐν τῷ"
    h = hits("kai_egeneto", r6)
    case("SBLGNT critical sign inside a pattern: 'καὶ ⸀ἐγένετο' hits, the quote keeps the sign and collates at byte",
         len(h) == 1 and h[0]["quote"] == "καὶ ⸀ἐγένετο" and L.collate(h[0]["quote"], r6) == "byte")
    r7 = "καὶ [ἐγένετο] ἐν τῷ"
    h = hits("kai_egeneto", r7)
    case("SBLGNT square bracket inside a pattern: 'καὶ [ἐγένετο' hits, the quote keeps the bracket and collates at byte",
         len(h) == 1 and h[0]["quote"] == "καὶ [ἐγένετο" and L.collate(h[0]["quote"], r7) == "byte")
    rp = {(1, 1): prep_verse("εἶπεν δὲ παραβολήν αὐτοῖς")}
    sb = {(1, 1): prep_verse("εἶπεν δὲ καὶ παραβολήν αὐτοῖς")}
    _, _, dis, _ = compare("eipen_de_parabolen", rp, sb, [])
    case("RP/SBLGNT pair where only RP hits: reported as a disagreement at that verse", dis == [(1, 1)])
    rp = {(1, 1): prep_verse("καὶ ἐγένετο"), (1, 2): prep_verse("καὶ ἐγένετο ταῦτα")}
    sb = {(1, 1): prep_verse("καὶ ἐγένετο")}
    r, s, dis, zone = compare("kai_egeneto", rp, sb, [(1, 2)])
    case("RP verse with no SBLGNT counterpart: listed for RP, absent for SBLGNT, not a disagreement",
         dis == [] and zone == [(1, 2)] and sorted(r["hits"]) == [(1, 1), (1, 2)] and sorted(s["hits"]) == [(1, 1)])
    sp = prep_verse("ἔδειξεν αὐτοῖς τὸ δεῖπνον")
    case("substring and word-bounded readings differ: δεῖ is a substring of ἔδειξεν and δεῖπνον, never a bounded hit",
         bool(COMPILED["dei"]["compiled"][0]["substring"].search(sp["sk"])) and not find_hits(COMPILED["dei"], sp))
    return sum(c["result"] == "PASS" for c in cases), len(cases), cases


# ---------------------------------------------------------------- WEB parse
def parse_web(raw):
    segs, naive, poetry = {}, [], set()
    counts = {"verse_lines": 0, "verses": 0, "pilcrow_lines": 0, "continuation_lines": 0, "blank_poetry_lines": 0,
              "banner_lines": 0, "empty_lines": 0, "empty_marker_line": []}
    ch, cur = None, None
    for line in raw.split("\n"):
        if line.startswith("===== %s " % L.BANNER):
            ch, cur = int(line.split()[2]), None
            counts["banner_lines"] += 1
        elif line.startswith("[v] "):
            counts["verse_lines"] += 1
            n, text = line[4:].split(" ", 1)
            k = (ch, int(n))
            naive.append(k)
            if k in L.WEB_EMPTY:
                counts["empty_marker_line"].append(line)
                cur = None
                continue
            cur = k
            segs[k] = [text.strip()]
            if re.search(r"\|q\d", line):
                poetry.add(k)
        elif line == "":
            counts["empty_lines"] += 1
        elif line == "¶":
            counts["pilcrow_lines"] += 1
        elif line.strip() == L.BLANK_POETRY_LINE:
            counts["blank_poetry_lines"] += 1
        else:
            counts["continuation_lines"] += 1
            text = line.strip()
            for mark in ("|q1", "|q2", "|nb", "|m", "¶"):
                if text.startswith(mark):
                    text = text[len(mark):].strip()
            if re.search(r"\|q\d", line) and cur is not None:
                poetry.add(cur)
            if text:
                segs[cur].append(text)
    counts["verses"] = len(segs)
    return {"segs": segs, "naive": naive, "poetry": poetry, "counts": counts}


def web_slice(segs, k, rx, pad=30):
    for s in segs.get(k, []):
        m = re.search(rx, s, re.I) if rx else None
        if m:
            return s[max(0, m.start() - pad):min(len(s), m.end() + pad)], True
    first = next((s for s in segs.get(k, []) if s), "")
    return first[:70], False


def in_travel(k):
    return TRAVEL[0] <= k <= TRAVEL[1]


# ---------------------------------------------------------------- build
def build(root):
    A, fails = [], []

    def check(text, ok, detail=None):
        A.append({"assertion": text, "result": "PASS" if ok else "FAIL"})
        if not ok:
            fails.append(text)
            print("FAIL:", text, "" if detail is None else json.dumps(detail, ensure_ascii=False)[:600],
                  file=sys.stderr)
        return ok

    inputs = {n: sha256(root / n) for n in INPUTS}
    sp, st, scases = selftest()
    check("selftest: %d of %d synthetic checks pass" % (sp, st), sp == st, [c for c in scases if c["result"] != "PASS"])

    W = L.load_witnesses()
    own = {}
    for w, fn in (("rp", "Luke_rp.txt"), ("sbl", "Luke_sbl.txt")):
        d = {}
        for line in (root / fn).read_text(encoding="utf-8").split("\n"):
            if line:
                key, text = line.split("\t", 1)
                d[vk(key)] = text
        own[w] = d
    rp_raw, sbl_raw = own["rp"], own["sbl"]
    check("luke_lib.load_witnesses() rp and sbl equal this builder's own parse of Luke_rp.txt and Luke_sbl.txt",
          W["rp"] == rp_raw and W["sbl"] == sbl_raw)
    web_text = (root / "Luke_web_clean.txt").read_text(encoding="utf-8")
    web = parse_web(web_text)
    check("this builder's WEB parse, folded, equals luke_lib.load_web_clean() verse for verse",
          {k: " ".join(s) for k, s in web["segs"].items()} == W["web"])
    pm = json.loads((root / "pmarks_Luke.json").read_text(encoding="utf-8"))
    om = json.loads((root / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    vi = json.loads((root / "verse_inventory.json").read_text(encoding="utf-8"))
    vc = json.loads((root / "web_greek_verse_check.json").read_text(encoding="utf-8"))
    sr = json.loads((root / "luke_stage_report.json").read_text(encoding="utf-8"))

    VER, GV = set(L.VERSES), set(L.GREEK_VERSES)
    SV = {k for k in VER if L.sbl_prints(*k)}
    chapters = sorted({c for c, _ in VER})
    per = {w: {str(c): sum(1 for cc, _ in keys if cc == c) for c in chapters}
           for w, keys in (("web", VER), ("rp", set(rp_raw)), ("sbl", set(sbl_raw)))}
    check("24 chapters; 1150 WEB verses, 1150 RP verses and 1149 SBLGNT verses, equal to luke_lib.VERSES, "
          "luke_lib.GREEK_VERSES and the luke_lib.sbl_prints set",
          len(chapters) == 24 and len(VER) == 1150 and len(rp_raw) == 1150 and len(sbl_raw) == 1149
          and set(rp_raw) == GV == VER and set(sbl_raw) == SV and set(W["web"]) == VER)
    check("luke_lib.WEB_EMPTY is {17:36} and luke_lib.SBL_ABSENT is {23:17}",
          set(L.WEB_EMPTY) == {(17, 36)} and set(L.SBL_ABSENT) == {(23, 17)})
    zones = {z["ref"]: z for z in om["zones"]}
    check("web_greek_offset_map.json: identity_throughout false, ref_offset_zero_throughout true, exactly 2 zones: "
          "Luke.17.36 web_empty_marker and Luke.23.17 absent_in_sbl, each at offset 0",
          om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True and len(om["zones"]) == 2
          and zones.get("Luke.17.36", {}).get("kind") == "web_empty_marker"
          and zones.get("Luke.23.17", {}).get("kind") == "absent_in_sbl"
          and all(z["offset"] == 0 for z in om["zones"]), om["zones"])
    check("verse_inventory.json: numbering_face WEB, 1150 verses, per-chapter counts equal the WEB verse sets; chapter 17 "
          "counts 36 while its last verse number is 37",
          vi["numbering_face"] == "WEB" and vi["total_verses"] == 1150
          and {c: n for c, n in vi["chapters"].items()} == per["web"] and vi["chapters"]["17"] == 36
          and L.LAST_VERSE[17] == 37 and (17, 37) in VER)
    check("web_greek_verse_check.json per-chapter WEB, RP and SBLGNT counts equal the measured counts",
          all(vc["per_chapter"][c] == {"web": per["web"][c], "rp": per["rp"][c], "sbl": per["sbl"][c]}
              for c in per["web"]), vc["per_chapter"].get("23"))

    prep = {"rp": {k: prep_verse(t) for k, t in rp_raw.items()}, "sbl": {k: prep_verse(t) for k, t in sbl_raw.items()}}
    check("skeleton tokenisation equals greek_lib.skeleton(verse).split() in every verse of both witnesses",
          all(p["toks"] == G.skeleton(p["raw"]).split() for w in prep for p in prep[w].values()))
    check("no skeleton of either witness carries a critical sign, a square bracket, a double bracket or a pilcrow",
          not any(c in p["sk"] for w in prep for p in prep[w].values() for c in SIGLA + SQUARE + DOUBLE + "¶"))
    diff = sorted(k for k in SV if G.skeleton(rp_raw[k]) != G.skeleton(sbl_raw[k]))
    diffset = set(diff)
    check("RP/SBLGNT wording differs after greek_lib.skeleton in 733 verses, equal to pmarks_Luke.json "
          "rp_sbl_differences", len(diff) == 733 and diff == sorted(vk(r) for r in pm["rp_sbl_differences"]),
          {"measured": len(diff), "pmarks": len(pm["rp_sbl_differences"])})

    # ---- G3 census
    def census(texts):
        cnt = {}
        for t in texts.values():
            for c in t:
                cat = unicodedata.category(c)
                if cat[0] == "L" or cat == "Mn" or c == " ":
                    continue
                key = "U+%04X" % ord(c)
                cnt[key] = cnt.get(key, 0) + 1
        return dict(sorted(cnt.items()))
    cen = {"rp": census(rp_raw), "sbl": census(sbl_raw)}

    def named(w, texts):
        c = cen[w]
        brackets = {k: n for k, n in c.items() if unicodedata.category(chr(int(k[2:], 16))) in ("Ps", "Pe")}
        return {"U+2E00-2E05": {"U+%04X" % ord(s): c.get("U+%04X" % ord(s), 0) for s in SIGLA},
                "verses_carrying_a_U+2E00_sign": sum(1 for t in texts.values() if any(s in t for s in SIGLA)),
                "square_brackets": {"U+005B": c.get("U+005B", 0), "U+005D": c.get("U+005D", 0),
                                    "verses": [ref(k) for k in sorted(texts) if "[" in texts[k] or "]" in texts[k]]},
                "double_brackets": {"U+27E6": c.get("U+27E6", 0), "U+27E7": c.get("U+27E7", 0)},
                "parentheses": {"U+0028": c.get("U+0028", 0), "U+0029": c.get("U+0029", 0),
                                "verses": [ref(k) for k in sorted(texts) if "(" in texts[k] or ")" in texts[k]],
                                "counted_by_luke_stage_report": False},
                "every_opening_or_closing_bracket_class_character": brackets,
                "pilcrow_U+00B6": c.get("U+00B6", 0),
                "other_non_letter_characters": {k: n for k, n in c.items() if k not in brackets
                                                and k not in ("U+005B", "U+005D", "U+27E6", "U+27E7")
                                                and not ("U+2E00" <= k <= "U+2E05")}}
    g3 = {"rp": named("rp", rp_raw), "sbl": named("sbl", sbl_raw)}
    srs = sr["sbl"]["apparatus_sigla_MEASURED"]
    g3_eq = {
        "U+2E00-2E05_counts": g3["sbl"]["U+2E00-2E05"] == srs["chars"],
        "verses_carrying_any": g3["sbl"]["verses_carrying_a_U+2E00_sign"] == srs["verses_carrying_any"],
        "square_brackets": [g3["sbl"]["square_brackets"]["U+005B"], g3["sbl"]["square_brackets"]["U+005D"],
                            g3["sbl"]["square_brackets"]["verses"]] == [srs["square_brackets_MEASURED"]["U+005B"],
                                                                        srs["square_brackets_MEASURED"]["U+005D"],
                                                                        srs["square_brackets_MEASURED"]["verses"]],
        "double_brackets": g3["sbl"]["double_brackets"] == {"U+27E6": srs["double_brackets_MEASURED"]["U+27E6"],
                                                            "U+27E7": srs["double_brackets_MEASURED"]["U+27E7"]},
        "rp_square_and_double": (g3["rp"]["square_brackets"]["U+005B"] + g3["rp"]["double_brackets"]["U+27E6"]
                                 == srs["square_brackets_MEASURED"]["in_rp"] + srs["double_brackets_MEASURED"]["in_rp"])}
    check("G3: SBLGNT signs U+2E00-2E05 = 814, 7, 319, 319, 2, 2 in 723 verses; 4 '[' and 4 ']' in 22:19, 22:20, 24:40, "
          "24:51, 24:52; 0 double brackets; RP carries no sign, no bracket and no pilcrow; each equals "
          "luke_stage_report.json", all(g3_eq.values()) and list(g3["sbl"]["U+2E00-2E05"].values()) == [814, 7, 319, 319, 2, 2]
          and sum(g3["rp"]["U+2E00-2E05"].values()) == 0 and g3["rp"]["pilcrow_U+00B6"] == 0
          and not g3["rp"]["every_opening_or_closing_bracket_class_character"], g3_eq)
    sign_verses = sorted(k for k, t in sbl_raw.items() if any(s in t for s in SIGLA))
    check("the SBLGNT sign verses equal pmarks_Luke.json sbl_variant_sites (723 verses)",
          sign_verses == sorted(vk(r) for r in pm["sbl_variant_sites"]))
    fn_verses = sorted(vk(r) for r in pm["web_footnote_verses"])
    check("pmarks_Luke.json: 46 WEB footnote verses, 17:36 among them", len(fn_verses) == 46 and (17, 36) in fn_verses)

    # ---- paragraph marks
    rp_start = {vk(r) for r in pm["rp_paragraph_starts"]}
    rp_mid = {vk(r): off for r, off in pm["rp_paragraph_midverse"].items()}
    web_start = {vk(r) for r in pm["web_paragraph_starts"]}
    web_mid = {vk(r) for r in pm["web_paragraph_midverse"]}
    both = sorted(rp_start & set(rp_mid))
    check("RP pilcrows: 144 at a verse start + 5 mid-verse = 149 in 146 verses; 6:20, 6:21, 6:25 carry both; WEB "
          "paragraph starts 394 + 34 mid-verse; RP and WEB agree on 124 starts, equal to pmarks tally; the stage "
          "report's pilcrow verses are those 146",
          len(rp_start) == 144 and len(rp_mid) == 5 and len(rp_start | set(rp_mid)) == 146
          and both == [(6, 20), (6, 21), (6, 25)] and len(web_start) == 394 and len(web_mid) == 34
          and len(rp_start & web_start) == 124 == pm["tally"]["rp_and_web_agree_on_start"]
          and sorted(vk(r) for r in sr["rp"]["pilcrow_verses"]) == sorted(rp_start | set(rp_mid)))
    check("every paragraph-mark verse is a WEB verse; none is 17:36",
          (rp_start | set(rp_mid) | web_start | web_mid) <= VER)
    mid = {}
    mid_ok = True
    for k, off in sorted(rp_mid.items()):
        lead = 1 if k in rp_start else 0
        ci = off - lead
        raw = rp_raw[k]
        ok = 0 < ci < len(raw) and raw[ci - 1] == " " and G.is_letter(raw[ci])
        mid_ok = mid_ok and ok
        pv = prep["rp"][k]
        ti = next(i for i, r in enumerate(pv["runs"]) if r[0] >= ci)
        mid[k] = {"pmarks_offset": off, "verse_also_opens_with_a_pilcrow": k in rp_start,
                  "leading_pilcrow_code_points_removed_before_it": lead, "index_in_Luke_rp_txt": ci,
                  "first_words_after_it": raw[ci:pv["runs"][min(ti + 1, len(pv["runs"]) - 1)][1]]}
    check("each mid-verse pilcrow offset, less the leading pilcrow (1 code point) where the verse also opens with one, "
          "lands on a word start after a space in Luke_rp.txt", mid_ok)

    # ---- formulae
    res = {}
    for f in FORMULAE:
        r, s, dis, zone = compare(f["name"], prep["rp"], prep["sbl"], L.SBL_ABSENT)
        res[f["name"]] = {"rp": r, "sbl": s, "dis": dis, "zone": zone}
    strip = {k: prep_verse("".join(c for c in t if c not in SIGLA + SQUARE)) for k, t in sbl_raw.items()}
    strip_same = {f["name"]: sorted(run(COMPILED[f["name"]], strip)["hits"]) == sorted(res[f["name"]]["sbl"]["hits"])
                  for f in FORMULAE}
    check("neither the signs nor the square brackets break or make a match: every formula's SBLGNT verse list is "
          "unchanged when every U+2E00-2E05 sign and square bracket is deleted", all(strip_same.values()),
          [n for n, v in strip_same.items() if not v])
    inside_word = sum(1 for t in sbl_raw.values() for i, c in enumerate(t) if c in SIGLA + SQUARE and 0 < i < len(t) - 1
                      and (G.is_letter(t[i - 1]) or G.is_mark(t[i - 1])) and G.is_letter(t[i + 1]))

    bounded_ok, greek_quotes = True, []
    for name, rr in res.items():
        for w in ("rp", "sbl"):
            for k, hs in rr[w]["hits"].items():
                pv = prep[w][k]
                for h in hs:
                    if (pv["starts"][h["tok"]] != h["sk_start"]
                            or G.bounded_find(pv["sk"], h["sk"], h["sk_start"]) != h["sk_start"]
                            or not L.bounded_in(h["sk"], pv["sk"])):
                        bounded_ok = False
                    greek_quotes.append((w, k, h["quote"]))
    check("every hit of every pattern is found word-bounded (greek_lib.bounded_find at the hit's own offset, and "
          "luke_lib.bounded_in) in its witness's skeleton", bounded_ok)

    poetry = web["poetry"]
    formulae = {}
    for f in FORMULAE:
        n, rr = f["name"], res[f["name"]]
        hr, hs = rr["rp"]["hits"], rr["sbl"]["hits"]
        vr, vs = sorted(hr), sorted(hs)

        def signed(chars):
            return [{"verse": ref(k), "quote": h["quote"],
                     "found_with_signs_and_brackets_deleted": k in run(COMPILED[n], {k: strip[k]})["hits"]}
                    for k in vs for h in hs[k] if any(c in h["quote"] for c in chars)]

        def subr(w):
            b = set(rr[w]["hits"])
            return {"substring_count": len(rr[w]["substring"]),
                    "word_bounded_unconstrained_count": len(rr[w]["bounded_unconstrained"]),
                    "word_bounded_count": len(b),
                    "substring_only_verses": [ref(k) for k in rr[w]["substring"] if k not in set(rr[w]["bounded_unconstrained"])]}
        after_mid = [ref(k) for k in vr if k in mid and any(h["raw_start"] >= mid[k]["index_in_Luke_rp_txt"] for h in hr[k])]
        e = {"family": f["family"], "role": f["role"], "gloss": f["gloss"],
             "pattern": [a["display"] for a in COMPILED[n]["compiled"]],
             "constraints": ({"next_char_in": [("U+%04X " % ord(c)) + c for c in f["next_char_in"]]}
                             if f.get("next_char_in") else None),
             "count_rp": len(vr), "verses_rp": [ref(k) for k in vr],
             "count_sbl": len(vs), "verses_sbl": [ref(k) for k in vs],
             "witness_disagreements": [{"verse": ref(k), "rp": k in hr, "sbl": k in hs,
                                        "rp_sbl_wording_differs": k in diffset} for k in rr["dis"]],
             "in_zones": {"absent_in_sbl": {"verses": ["Luke.23.17"], "rp": [ref(k) for k in rr["zone"]], "sbl": [],
                                            "sbl_status": "SBLGNT prints no 23:17: absence, not a zero and not a disagreement"},
                          "web_empty_marker": {"verses": ["Luke.17.36"], "rp": [], "sbl": [], "web": [],
                                               "status": "no witness prints 17:36; no pattern can hit it"}},
             "quotes_rp": {ref(k): list(dict.fromkeys(h["quote"] for h in hr[k])) for k in vr},
             "quotes_sbl": {ref(k): list(dict.fromkeys(h["quote"] for h in hs[k])) for k in vs},
             "verse_initial_rp": [ref(k) for k in vr if any(h["tok"] == 0 for h in hr[k])],
             "verse_initial_sbl": [ref(k) for k in vs if any(h["tok"] == 0 for h in hs[k])],
             "sbl_hits_with_a_critical_sign_inside": signed(SIGLA),
             "sbl_hits_with_a_square_bracket_inside": signed(SQUARE),
             "substring_reading": {"rp": subr("rp"), "sbl": subr("sbl")},
             "paragraph_overlay": {
                 "rp_hits_on_rp_pilcrow_verse_start": sum(1 for k in vr if k in rp_start),
                 "rp_hits_in_rp_midverse_pilcrow_verses": sum(1 for k in vr if k in rp_mid),
                 "rp_hits_after_a_midverse_pilcrow": after_mid,
                 "rp_hits_on_web_paragraph_start": sum(1 for k in vr if k in web_start),
                 "rp_hits_in_web_midverse_paragraph_verses": sum(1 for k in vr if k in web_mid),
                 "rp_hits_on_neither_mark": sum(1 for k in vr if k not in rp_start and k not in web_start
                                                and k not in rp_mid and k not in web_mid)},
             "travel_range_9_51_19_27_rp": {"in": sum(1 for k in vr if in_travel(k)),
                                            "out": sum(1 for k in vr if not in_travel(k))},
             "web_poetry_line_verses_rp": [ref(k) for k in vr if k in poetry]}
        formulae[n] = e

    # list integrity
    listed_ok = all(set(map(vk, e["verses_rp"])) <= GV and set(map(vk, e["verses_sbl"])) <= SV
                    for e in formulae.values())
    check("every verse listed exists in the witness it is listed for (no SBLGNT list holds 23:17)", listed_ok)
    check("no verse in luke_lib.WEB_EMPTY (17:36) stands in any list of any formula",
          not any("Luke.17.36" in e["verses_rp"] + e["verses_sbl"] + e["in_zones"]["absent_in_sbl"]["rp"]
                  for e in formulae.values()))
    check("every count equals the length of its verse list",
          all(e["count_rp"] == len(e["verses_rp"]) and e["count_sbl"] == len(e["verses_sbl"]) for e in formulae.values()))
    check("every formula's witness_disagreements equal the symmetric difference of its RP and SBLGNT lists, less "
          "23:17, and its in_zones absent_in_sbl RP list is its RP hits at 23:17",
          all([d["verse"] for d in e["witness_disagreements"]]
              == [ref(k) for k in sorted((set(map(vk, e["verses_rp"])) ^ set(map(vk, e["verses_sbl"]))) - {(23, 17)})]
              and e["in_zones"]["absent_in_sbl"]["rp"] == [r for r in e["verses_rp"] if r == "Luke.23.17"]
              for e in formulae.values()))

    # ---- form census
    census_out = {}
    for lname, (forms, prefixes) in FORM_LISTS.items():
        fs = {G.skeleton(x) for x in forms}
        seen = {}
        for w in ("rp", "sbl"):
            for p in prep[w].values():
                for t in p["toks"]:
                    if t.startswith(prefixes):
                        seen.setdefault(t, set()).add(w)
        census_out[lname] = {"prefixes": list(prefixes), "forms_in_luke": {t: sorted(v) for t, v in sorted(seen.items())},
                             "not_in_the_pattern_list": sorted(t for t in seen if t not in fs),
                             "listed_but_not_in_luke": sorted(fs - set(seen))}
    check("form lists are exhaustive over Luke's bytes: every RP or SBLGNT token beginning with a census prefix is in "
          "its list (πορεύομαι, δοξάζω, ἀναβαίνω)",
          all(not c["not_in_the_pattern_list"] for c in census_out.values()),
          {k: c["not_in_the_pattern_list"] for k, c in census_out.items()})

    # ---- citation_sweep constants
    csc = {"face": "WEB", "face_equals_rp": True,
           "face_equals_sbl": "every verse except 23:17, which SBLGNT does not print",
           "face_basis": ("Romans' citation_sweep.py reads every *_PAIRS key and DEVICE_NO_ONSET from the inventory's "
                          "citation_sweep_constants at run time (lines 322-350; docstring lines 49-54: 'face WEB, equal "
                          "to RP verse for verse'). Its onset arm converts a row's opening WEB ref with web_to_greek "
                          "before the membership test (lines 573-575), and its comment says one set serves web:, rp: "
                          "and sbl: because the offset is zero (lines 324-326); its claim arms compare the verse "
                          "numbers a claim names with <FAMILY>_PAIRS (lines 743-755, 810-819). So the DEVICE arm "
                          "compares on the Greek face reached from the WEB face. In Luke luke_lib.web_to_greek is "
                          "offset zero on all 1150 verses and None at 17:36, so these pairs are on the WEB face and "
                          "equal the RP face verse for verse; the SBLGNT face lacks 23:17 (luke_lib.sbl_prints). A "
                          "consumer converts through the range-guarded function and asks sbl_prints before reading an "
                          "sbl: pair at 23:17."),
           "pairs_taken_from": "the RP (primary) verse lists of each family's member formulae; any SBLGNT-only hit is "
                               "listed separately",
           "family_members": {fam: m for fam, m, _ in CONST_FAMILIES},
           "family_role": {fam: role for fam, _, role in CONST_FAMILIES},
           "family_role_statement": ("onset_candidate marks the four families the brief names as onset candidates "
                                     "(narrative transition, parable introduction, journey notice, citation formula); "
                                     "device_constant marks the other measured devices. Neither is a ruling."),
           "family_membership_notes": {
               "NARRATIVE_TRANSITION": ("verse-initial καὶ ἐγένετο / ἐγένετο δέ / (καὶ) μετὰ (δὲ) ταῦτα, plus ἐγένετο "
                                        "(δὲ) ἐν τῷ and ἐν μιᾷ τῶν ἡμερῶν in any position; the unanchored forms, "
                                        "which also take 'became / there was', are controls (first forms tried); "
                                        "καὶ ἰδού is its own family (KAI_IDOU), a deictic"),
               "CITATION": "closed formulae only; bare γέγραπται without a following comma, raised dot or colon "
                           "(e.g. a question) is the control gegraptai_any",
               "PARABLE_INTRODUCTION": "the near window (six words); the wide window (twenty) and a verb after "
                                       "παραβολήν are controls",
               "JOURNEY": "forms of πορεύομαι and ἀναβαίνω with εἰς Jerusalem, and the face / way formulae; "
                          "Jerusalem alone is a control"}}
    for fam, members, _ in CONST_FAMILIES:
        ru = set().union(*(set(res[m]["rp"]["hits"]) for m in members))
        su = set().union(*(set(res[m]["sbl"]["hits"]) for m in members))
        csc[fam + "_PAIRS"] = [[c, v] for c, v in sorted(ru)]
        csc[fam + "_SBL_ONLY_PAIRS"] = [[c, v] for c, v in sorted(su - ru)]
    csc["DEVICE_NO_ONSET"] = []
    csc["DEVICE_NO_ONSET_statement"] = ("EMPTY: no Luke ruling restricts unit onsets at any device. The lists above "
                                        "record which verses carry which form; none forbids or requires an onset.")
    lexical = ["dei", "edei", "semeron"]
    csc["lexical_counts_without_constants"] = {"formulae": lexical,
                                               "statement": "δεῖ, ἔδει and σήμερον are lexical counts, not structural "
                                                            "devices; they carry no _PAIRS key, so no DEVICE family "
                                                            "is built from them"}
    cev = {}
    for fam, members, _ in CONST_FAMILIES:
        ru = {tuple(p) for p in csc[fam + "_PAIRS"]}
        su = ru | {tuple(p) for p in csc[fam + "_SBL_ONLY_PAIRS"]}
        sbl_u = set().union(*(set(res[m]["sbl"]["hits"]) for m in members))
        dis = sorted((ru ^ sbl_u) - set(L.SBL_ABSENT))
        trig = {k for k in VER if re.search(WEB_TRIGGERS[fam], L.norm_english(W["web"][k]), re.I)}
        cev[fam] = {"rp_sbl_disagreement_verses": [ref(k) for k in dis],
                    "sbl_only_pairs": len(su - ru), "pairs_in_23_17": [ref(k) for k in sorted(ru & set(L.SBL_ABSENT))],
                    "member_formulae_with_a_disagreement": [m for m in members if res[m]["dis"]],
                    "web_trigger": WEB_TRIGGERS[fam], "web_trigger_verses": len(trig),
                    "web_trigger_verses_outside_pairs": [ref(k) for k in sorted(trig - ru)],
                    "pairs_without_web_trigger": [ref(k) for k in sorted(ru - trig)],
                    "measured_clean": not dis and not (su - ru) and not (ru & set(L.SBL_ABSENT)) and trig == ru}
    csc["claim_arm_evidence"] = cev
    csc["claim_arm_candidates_measured_clean"] = [f for f in cev if cev[f]["measured_clean"]]
    csc["claim_arm_statement"] = ("Romans armed a family only when it showed no RP/SBLGNT disagreement, no SBLGNT-only "
                                  "pair, no pair in its zone and WEB trigger verses equal to its pairs (citation_sweep.py "
                                  "lines 388-404), each arm keyed on its closed Greek formula, never on an English word. "
                                  "These are the same measurements for Luke. The port lane decides; this lane measures.")
    csc["consumer_keys_absent_in_luke"] = {"doxology_hits": "Romans' zone was its doxology; Luke's zone hits stand in "
                                                            "each formula's in_zones", "_PA_PAIRS": "no companion set"}
    rebuilt = True
    for fam, members, _ in CONST_FAMILIES:
        ru = sorted({vk(r) for m in members for r in formulae[m]["verses_rp"]})
        su = sorted({vk(r) for m in members for r in formulae[m]["verses_sbl"]} - set(ru))
        rebuilt = rebuilt and [list(p) for p in ru] == csc[fam + "_PAIRS"] and [list(p) for p in su] == csc[fam + "_SBL_ONLY_PAIRS"]
    check("citation_sweep constants equal the union of their families' RP verse lists; each _SBL_ONLY_PAIRS is the "
          "SBLGNT union less the RP union; DEVICE_NO_ONSET is empty", rebuilt and csc["DEVICE_NO_ONSET"] == [])
    check("no citation_sweep pair is 17:36 and every pair is a WEB verse",
          all(tuple(p) in VER for k, v in csc.items() if k.endswith("_PAIRS") for p in v))

    # ---- reading candidates
    web_quotes = []
    cands = []
    for cf, label, refs, fam, controls in CANDIDATES:
        members = FAMILY_MEMBERS[fam]
        listed = [ck(x) for x in refs.split()]
        hit_rp = {k for m in members for k in res[m]["rp"]["hits"]}
        hit_sbl = {k for m in members for k in res[m]["sbl"]["hits"]}
        for k in listed + sorted((hit_rp | hit_sbl) - set(listed)):
            on = k in listed
            frp = [m for m in members if k in res[m]["rp"]["hits"]]
            fsb = [m for m in members if k in res[m]["sbl"]["hits"]]
            crp = [c for c in controls if k in res[c]["rp"]["hits"]]
            csb = [c for c in controls if k in res[c]["sbl"]["hits"]]
            if k not in GV:
                cls = "not_a_verse"
            elif frp and fsb:
                cls = "present_both_witnesses"
            elif frp and k in L.SBL_ABSENT:
                cls = "present_rp_sbl_does_not_print_the_verse"
            elif frp:
                cls = "present_rp_only"
            elif fsb:
                cls = "present_sbl_only"
            elif crp or csb:
                cls = "family_formula_absent_control_form_present"
            else:
                cls = "absent_both_witnesses"
            qsrc_rp = frp or crp
            qsrc_sbl = fsb or csb
            q_rp = res[qsrc_rp[0]]["rp"]["hits"][k][0]["quote"] if qsrc_rp else None
            q_sbl = res[qsrc_sbl[0]]["sbl"]["hits"][k][0]["quote"] if qsrc_sbl else None
            if q_rp:
                greek_quotes.append(("rp", k, q_rp))
            if q_sbl:
                greek_quotes.append(("sbl", k, q_sbl))
            wq, kw = web_slice(web["segs"], k, WEB_TRIGGERS.get(fam)) if k in VER else (None, False)
            if wq:
                web_quotes.append(wq)
            cands.append({"family": cf, "candidate": label, "verse": ref(k), "on_orchestrator_list": on,
                          "class": cls if on else "off_list_" + cls,
                          "formulae_hit_rp": frp, "formulae_hit_sbl": fsb, "controls_hit_rp": crp,
                          "controls_hit_sbl": csb, "quote_rp": q_rp, "quote_sbl": q_sbl,
                          "rp_sbl_wording_differs": k in diffset, "sbl_prints_the_verse": k in SV,
                          "rp_pilcrow_verse_start": k in rp_start, "rp_midverse_pilcrow": k in rp_mid,
                          "web_paragraph_start": k in web_start, "web_paragraph_midverse": k in web_mid,
                          "in_travel_range_9_51_19_27": in_travel(k), "web_evidence": wq,
                          "web_evidence_carries_the_trigger": kw})
    n_listed = sum(len(c[2].split()) for c in CANDIDATES)
    check("every listed reading candidate is classified (%d), and every off-list member hit is classified" % n_listed,
          sum(1 for c in cands if c["on_orchestrator_list"]) == n_listed and all(c["class"] for c in cands))

    # ---- overlays
    travel = {}
    for fam, members, _ in CONST_FAMILIES + [("SEMERON", ["semeron"], "lexical")]:
        ru = sorted({k for m in members for k in res[m]["rp"]["hits"]})
        travel[fam] = {"rp_in": sum(1 for k in ru if in_travel(k)), "rp_out": sum(1 for k in ru if not in_travel(k)),
                       "verses_in": [ref(k) for k in ru if in_travel(k)]}
    poetry_overlay = {fam: [ref(k) for k in sorted({k for m in members for k in res[m]["rp"]["hits"]}) if k in poetry]
                      for fam, members, _ in CONST_FAMILIES}

    # ---- G4
    naive = web["naive"]
    g4 = {"naive_web_verse_lines": len(naive), "naive_keys_less_luke_lib_VERSES": [ref(k) for k in sorted(set(naive) - VER)],
          "witness_keys_at_17_36": {"web": (17, 36) in W["web"], "rp": (17, 36) in rp_raw, "sbl": (17, 36) in sbl_raw},
          "17_36_in_any_formula_list_or_constant": False,
          "17_36_hit_by_any_pattern": False,
          "17_37_reached": {"web": (17, 37) in W["web"], "rp": (17, 37) in prep["rp"], "sbl": (17, 37) in prep["sbl"],
                            "rp_skeleton_words": len(prep["rp"][(17, 37)]["toks"]),
                            "sbl_skeleton_words": len(prep["sbl"][(17, 37)]["toks"])},
          "chapter_17": {"verse_inventory_count": vi["chapters"]["17"], "last_verse_number": L.LAST_VERSE[17],
                         "range_1_to_count_would_drop": [ref(k) for k in sorted(VER) if k[0] == 17 and k[1] > vi["chapters"]["17"]]},
          "empty_marker_line": web["counts"]["empty_marker_line"]}
    g4["17_36_in_any_formula_list_or_constant"] = any(
        "Luke.17.36" in e["verses_rp"] + e["verses_sbl"] for e in formulae.values()) or any(
        [17, 36] in v for k, v in csc.items() if k.endswith("_PAIRS"))
    g4["17_36_hit_by_any_pattern"] = any((17, 36) in res[n][w]["hits"] for n in res for w in ("rp", "sbl"))
    check("G4: the only key a naive WEB parse adds is 17:36; no witness keys it; no list or constant holds it; no "
          "pattern hits it; 17:37 is reached in WEB, RP and SBLGNT",
          g4["naive_keys_less_luke_lib_VERSES"] == ["Luke.17.36"] and not any(g4["witness_keys_at_17_36"].values())
          and not g4["17_36_in_any_formula_list_or_constant"] and not g4["17_36_hit_by_any_pattern"]
          and all(v for k, v in g4["17_37_reached"].items() if k in ("web", "rp", "sbl"))
          and g4["chapter_17"]["range_1_to_count_would_drop"] == ["Luke.17.37"])

    # ---- G5 sign and bracket spans
    order = sorted(sbl_raw)
    spans, unmatched = [], []
    for o, c in SIGN_PAIRS:
        stack = []
        for k in order:
            for i, chh in enumerate(sbl_raw[k]):
                if chh == o:
                    stack.append((k, i))
                elif chh == c:
                    if stack:
                        ok_, oi = stack.pop()
                        spans.append({"kind": o + c, "open": ok_, "open_index": oi, "close": k, "close_index": i})
                    else:
                        unmatched.append({"kind": o + c, "closer_without_opener": ref(k), "index": i})
        unmatched += [{"kind": o + c, "opener_without_closer": ref(k), "index": i} for k, i in stack]
    cross = [s for s in spans if s["open"] != s["close"]]
    g5_spans = []
    for s in cross:
        covered = [k for k in order if s["open"] <= k <= s["close"]]
        inside_sbl, rp_same = [], []
        for n in res:
            for k in covered:
                for h in res[n]["sbl"]["hits"].get(k, []):
                    if ((k != s["open"] or h["raw_start"] > s["open_index"])
                            and (k != s["close"] or h["raw_end"] <= s["close_index"])):
                        inside_sbl.append({"formula": n, "attributed_to": ref(k), "quote": h["quote"]})
                for h in res[n]["rp"]["hits"].get(k, []):
                    rp_same.append({"formula": n, "verse": ref(k), "quote": h["quote"]})
        joined = {(0, 0): prep_verse(" ".join(sbl_raw[k] for k in covered))}
        bounds, p0 = [], 0
        for k in covered:
            bounds.append(p0)
            p0 += len(prep["sbl"][k]["toks"])
        straddle = []
        for n in res:
            for h in run(COMPILED[n], joined)["hits"].get((0, 0), []):
                a = bisect.bisect_right(bounds, h["tok"]) - 1
                b = bisect.bisect_right(bounds, h["tok_end"]) - 1
                if a != b:
                    straddle.append({"formula": n, "quote": h["quote"]})
        g5_spans.append({"kind": s["kind"], "opens": ref(s["open"]), "open_index": s["open_index"],
                         "closes": ref(s["close"]), "close_index": s["close_index"],
                         "sbl_hits_inside_the_span": inside_sbl, "rp_hits_in_the_same_verses": rp_same,
                         "hits_that_would_straddle_the_verse_boundary": straddle})
    g5 = {"pairs_measured": {"⸂⸃": sum(1 for s in spans if s["kind"] == "⸂⸃"),
                             "⸄⸅": sum(1 for s in spans if s["kind"] == "⸄⸅"),
                             "[]": sum(1 for s in spans if s["kind"] == "[]")},
          "single_site_signs_not_pairs": {"U+2E00": g3["sbl"]["U+2E00-2E05"]["U+2E00"],
                                          "U+2E01": g3["sbl"]["U+2E00-2E05"]["U+2E01"],
                                          "note": "⸀ and ⸁ mark one word or one site and have no closer, so they cannot span"},
          "unmatched": unmatched, "cross_verse_spans": g5_spans,
          "signs_or_brackets_standing_between_two_letters": inside_word,
          "attribution": ("a hit inside a cross-verse span is attributed to the verse that prints its first word and is "
                          "counted once, in that verse's list; matching is per verse line, so no hit can straddle the "
                          "boundary, and hits_that_would_straddle_the_verse_boundary re-runs every formula over the "
                          "span's verses joined to show none would")}
    check("G5: every SBLGNT ⸂⸃, ⸄⸅ and [] opener has a closer; the cross-verse spans are measured; no formula hit would "
          "straddle a span's verse boundary", not unmatched and all(not s["hits_that_would_straddle_the_verse_boundary"]
                                                                   for s in g5_spans), unmatched[:5])

    # ---- G6
    k2317 = (23, 17)
    g6_rp = {n: [h["quote"] for h in res[n]["rp"]["hits"][k2317]] for n in res if k2317 in res[n]["rp"]["hits"]}
    wq, _ = web_slice(web["segs"], k2317, None)
    web_quotes.append(wq)
    g6 = {"verse": "Luke.23.17", "rp_hits": g6_rp, "sbl": "SBLGNT prints no 23:17: its empty list is absence, not a "
                                                        "disagreement and not a zero",
          "sbl_lists_holding_23_17": [n for n in res if k2317 in res[n]["sbl"]["hits"]],
          "web_text_opening": wq, "rp_words": len(prep["rp"][k2317]["toks"])}
    check("G6: no SBLGNT list holds 23:17 and every RP hit there is listed in its formula's in_zones",
          not g6["sbl_lists_holding_23_17"] and all(formulae[n]["in_zones"]["absent_in_sbl"]["rp"] == ["Luke.23.17"]
                                                    for n in g6_rp))

    # ---- G7
    g7 = []
    for k, m in sorted(mid.items()):
        greek_quotes.append(("rp", k, m["first_words_after_it"]))
        hs = []
        for n in res:
            for h in res[n]["rp"]["hits"].get(k, []):
                if h["raw_start"] >= m["index_in_Luke_rp_txt"]:
                    where = "after_the_midverse_pilcrow"
                elif m["verse_also_opens_with_a_pilcrow"]:
                    where = "after_the_verse_start_pilcrow_and_before_the_midverse_pilcrow"
                else:
                    where = "before_the_midverse_pilcrow_no_verse_start_pilcrow"
                hs.append({"formula": n, "index_in_Luke_rp_txt": h["raw_start"], "quote": h["quote"], "falls": where})
        g7.append(dict({"verse": ref(k)}, **m, hits=sorted(hs, key=lambda x: (x["index_in_Luke_rp_txt"], x["formula"]))))

    # ---- quotations
    check("every Greek quotation is found by luke_lib.collate at tier byte in its witness (%d quotations)" % len(greek_quotes),
          all(L.collate(q, (rp_raw if w == "rp" else sbl_raw)[k]) == "byte" for w, k, q in greek_quotes))
    check("every WEB quotation is found byte-exact in Luke_web_clean.txt and none is the blank-poetry layout line "
          "(%d quotations)" % len(web_quotes),
          all(q and web_text.find(q) >= 0 and L.BLANK_POETRY_LINE not in q and "blank poetry line" not in q
              for q in web_quotes))

    # ---- crosswalk
    def meas(names):
        return {n: [formulae[n]["count_rp"], formulae[n]["count_sbl"]] for n in names}
    xw = {"source": "Rom/rom_device_inventory.json sha256 %s, built by Rom/_build_device_inventory_rom.py sha256 %s "
                    "(read only; its keys and families copied here as data)" % (ROM_INVENTORY_SHA, ROM_BUILDER_SHA),
          "top_level": {k: (list(ROM_TOP_MAP[k]) if k in ROM_TOP_MAP else [k, "same role"]) for k in ROM_TOP},
          "formula_families": {}, "citation_sweep_constants": {},
          "formula_entry_fields": {"in_doxology": ["in_zones", "Luke's zones are 17:36 and 23:17"],
                                   "sbl_absent_hits": ["in_zones", "the RP hits at 23:17"],
                                   "positions_rp": ["verse_initial_rp", "see logic_changes"],
                                   "positions_sbl": ["verse_initial_sbl", "see logic_changes"],
                                   "sbl_hits_with_a_critical_sign_inside": ["sbl_hits_with_a_critical_sign_inside", "same; "
                                                                            "square brackets listed beside it"],
                                   "quotes_rp": ["quotes_rp", "a list per verse"], "quotes_sbl": ["quotes_sbl", "a list per verse"]}}
    for fam, (lk, names) in ROM_FAMILIES.items():
        m = meas(names)
        if lk:
            reason = "the counterpart family; Luke's members are its own forms"
        elif not names:
            reason = "an inherited lineage control in Romans; no Luke counterpart is measured or needed"
        elif all(v == [0, 0] for v in m.values()):
            reason = "no Luke counterpart: the Romans formula stands in 0 RP and 0 SBLGNT verses of Luke"
        else:
            reason = ("no Luke family: the form stands in a few Luke verses (luke_measurement, RP and SBLGNT) as "
                      "ordinary speech, not as a recurring structural device; it is kept as a romans_control formula")
        xw["formula_families"][fam] = {"luke_key": lk, "reason": reason, "luke_measurement": m}
    for k in ROM_CSC:
        if k in csc:
            xw["citation_sweep_constants"][k] = [k, "same key"]
        elif k in ROM_CSC_MAP:
            xw["citation_sweep_constants"][k] = [ROM_CSC_MAP[k], "renamed for Luke"]
        elif k.startswith("DOXOLOGY") or k.startswith("doxology"):
            xw["citation_sweep_constants"][k] = [None, "Romans' doxology zone (14:24-26) has no Luke counterpart; "
                                                       "Luke's zone hits are in each formula's in_zones"]
        else:
            xw["citation_sweep_constants"][k] = [None, "a Romans-only family (see formula_families for its Luke "
                                                       "measurement)"]

    # ---- for Fable
    def fam_union(fam, w):
        return sorted({k for m in FAMILY_MEMBERS[fam] for k in res[m][w]["hits"]})
    ffr = [
        {"item": "Luke: do the five mid-verse RP pilcrows (6:20, 6:21, 6:25, 9:43, 19:38) license a unit onset inside a verse?",
         "measurement": {g["verse"]: {"index_in_Luke_rp_txt": g["index_in_Luke_rp_txt"],
                                      "hits_after": [h["formula"] for h in g["hits"] if h["falls"] == "after_the_midverse_pilcrow"]}
                         for g in g7}},
        {"item": "Luke: is καὶ ἰδού a unit-onset device or a scene-internal deictic?",
         "measurement": {"count_rp": formulae["kai_idou"]["count_rp"], "count_sbl": formulae["kai_idou"]["count_sbl"],
                         "verse_initial_rp": len(formulae["kai_idou"]["verse_initial_rp"]),
                         "on_rp_pilcrow_verse_start": formulae["kai_idou"]["paragraph_overlay"]["rp_hits_on_rp_pilcrow_verse_start"],
                         "on_web_paragraph_start": formulae["kai_idou"]["paragraph_overlay"]["rp_hits_on_web_paragraph_start"]}},
        {"item": "Luke: does a bare γέγραπται outside the closed citation formulae count as a citation formula?",
         "measurement": {"rp": [ref(k) for k in sorted(set(res["gegraptai_any"]["rp"]["hits"]) - set(fam_union("CITATION", "rp")))],
                         "sbl": [ref(k) for k in sorted(set(res["gegraptai_any"]["sbl"]["hits"]) - set(fam_union("CITATION", "sbl")))]}},
        {"item": "Luke: are the parable introductions outside the six-word window (wide window, or verb after παραβολήν) introductions?",
         "measurement": {"wide_not_near_rp": [ref(k) for k in sorted(set(res["parable_intro_wide"]["rp"]["hits"]) - set(fam_union("PARABLE_INTRODUCTION", "rp")))],
                         "verb_after_rp": formulae["parabolen_then_verb"]["verses_rp"]}},
        {"item": "Luke: which καὶ ἐγένετο / ἐγένετο δέ verses are narrative transitions rather than 'became' or 'there was'?",
         "measurement": {"verse_initial_in_family_rp": sorted(set(formulae["kai_egeneto_verse_initial"]["verses_rp"])
                                                              | set(formulae["egeneto_de_verse_initial"]["verses_rp"])),
                         "not_verse_initial_rp": sorted((set(formulae["kai_egeneto"]["verses_rp"])
                                                         | set(formulae["egeneto_de"]["verses_rp"]))
                                                        - set(formulae["kai_egeneto_verse_initial"]["verses_rp"])
                                                        - set(formulae["egeneto_de_verse_initial"]["verses_rp"]))}},
        {"item": "Luke: RP/SBLGNT disagreements inside the onset-candidate families",
         "measurement": {fam: cev[fam]["rp_sbl_disagreement_verses"] for fam, _, role in CONST_FAMILIES
                         if role == "onset_candidate"}},
    ]

    gaps = {
        "G3": {"question": "does either Greek witness carry an editorial bracket or sign outside greek_lib's U+2E00 block scan?",
               "measured": g3, "equals_luke_stage_report": g3_eq},
        "G4": {"question": "the WEB empty marker 17:36", "measured": g4},
        "G5": {"question": "signed spans that cross a verse boundary", "measured": g5},
        "G6": {"question": "formula hits inside 23:17", "measured": g6},
        "G7": {"question": "formula hits after a mid-verse RP pilcrow",
               "unit": ("pmarks_Luke.json rp_paragraph_midverse gives a Python str index (Unicode code points of the NFC "
                        "RP verse body) before pilcrow removal. In Luke_rp.txt the paragraph starts at that index less "
                        "1 where the verse also opens with a pilcrow (the removed leading pilcrow) and at that index "
                        "otherwise: MEASURED, each lands on a word start after a space. Hit indices are code points in "
                        "the Luke_rp.txt verse text."),
               "measured": g7},
    }
    ok = not fails
    inv = {
        "book": BOOK, "produced_by": PRODUCED_BY,
        "witness": {"primary": "rp (Robinson-Pierpont Byzantine Textform, Luke_rp.txt)",
                    "secondary": "sbl (SBLGNT, Luke_sbl.txt, critical signs and square brackets kept inline)",
                    "english_face": "web (World English Bible, Luke_web_clean.txt)", "ruling": "OW-31"},
        "numbering": {"statement": ("offset zero, NOT identity (web_greek_offset_map.json: identity_throughout false, "
                                    "ref_offset_zero_throughout true). A WEB ref is the RP ref in all 1150 verses, and "
                                    "the SBLGNT ref wherever SBLGNT prints the verse (1149). No dual is written."),
                      "zones": [{"ref": "Luke.17.36", "kind": "web_empty_marker", "offset": 0,
                                 "name": "WEB verse marker carrying only a footnote; printed by no witness; inside "
                                         "chapter 17, whose last verse number is 37 and whose count is 36"},
                                {"ref": "Luke.23.17", "kind": "absent_in_sbl", "offset": 0,
                                 "name": "verse WEB and RP print and SBLGNT does not"}]},
        "numbering_face": "WEB",
        "numbering_face_obligation_on_consumers": (
            "every ref here is on the WEB face. The WEB face equals the RP face in every verse (1150). The SBLGNT face "
            "parts from it only at 23:17, which SBLGNT does not print: ask luke_lib.sbl_prints before reading an sbl: "
            "pair there. The WEB face's 17:36 is a marker, not a verse: luke_lib.web_to_greek(17, 36) is None and no "
            "list here holds it. Iterate luke_lib.iter_verses() or the explicit sets; never range(1, count + 1), which "
            "drops 17:37. Convert through the range-guarded luke_lib functions, never by arithmetic."),
        "method": ("skeleton match (greek_lib.skeleton through luke_lib) of skeleton-Greek word sequences on word "
                   "boundaries, each hit re-checked with greek_lib.bounded_find; counts are of verses containing a form, "
                   "per witness; RP and SBLGNT measured separately and every disagreement reported; substring counts "
                   "reported beside the word-bounded counts; every quotation collated at tier byte"),
        "inputs": inputs,
        "web_format": web["counts"],
        "totals": {"verses": {"web": len(VER), "rp": len(rp_raw), "sbl": len(sbl_raw)}, "chapters": len(chapters),
                   "verses_per_chapter": per, "last_verse_number_ch17": L.LAST_VERSE[17],
                   "rp_sbl_differing_verses": len(diff),
                   "zones": {"web_empty_marker": {"count": 1, "verses": ["Luke.17.36"], "listed_as_a_verse": False},
                             "absent_in_sbl": {"count": 1, "verses": ["Luke.23.17"]}},
                   "sbl_critical_signs": {"chars": g3["sbl"]["U+2E00-2E05"],
                                          "verses": g3["sbl"]["verses_carrying_a_U+2E00_sign"]},
                   "sbl_square_brackets": g3["sbl"]["square_brackets"], "double_brackets": g3["sbl"]["double_brackets"],
                   "rp_pilcrows": {"verse_start": len(rp_start), "midverse": len(rp_mid),
                                   "total": len(rp_start) + len(rp_mid), "verses": len(rp_start | set(rp_mid))},
                   "web_poetry_line_verses": len(poetry), "formulae": len(FORMULAE)},
        "formulae": formulae,
        "form_census": census_out,
        "paragraph_marks": {
            "gloss": "RP pilcrows (edition paragraphing, evidence) and WEB paragraph starts (tier-4 translation "
                     "formatting), from pmarks_Luke.json; neither decides a boundary (E-23)",
            "rp_pilcrow_verse_start": {"count": len(rp_start), "verses": [ref(k) for k in sorted(rp_start)]},
            "rp_pilcrow_midverse": {ref(k): {"pmarks_offset": m["pmarks_offset"],
                                             "index_in_Luke_rp_txt": m["index_in_Luke_rp_txt"]} for k, m in sorted(mid.items())},
            "rp_verses_carrying_both": [ref(k) for k in both],
            "web_paragraph_start": {"count": len(web_start), "verses": [ref(k) for k in sorted(web_start)]},
            "web_paragraph_midverse": {"count": len(web_mid), "verses": [ref(k) for k in sorted(web_mid)]},
            "overlap_rp_start_web_start": len(rp_start & web_start),
            "rp_start_only": len(rp_start - web_start), "web_start_only": len(web_start - rp_start),
            "rp_midverse_on_web_midverse": [ref(k) for k in sorted(set(rp_mid) & web_mid)],
            "rp_midverse_on_web_start": [ref(k) for k in sorted(set(rp_mid) & web_start)],
            "per_family_rp_hits": {fam: {"on_rp_pilcrow_verse_start": sum(1 for k in fam_union(fam, "rp") if k in rp_start),
                                         "on_web_paragraph_start": sum(1 for k in fam_union(fam, "rp") if k in web_start),
                                         "on_both": sum(1 for k in fam_union(fam, "rp") if k in rp_start and k in web_start),
                                         "total": len(fam_union(fam, "rp"))} for fam, _, _ in CONST_FAMILIES}},
        "citation_sweep_constants": csc,
        "reading_candidates": cands,
        "travel_narrative_range": {"range": "9:51-19:27", "status": "a strategy-lane candidate, not a pattern",
                                   "per_family": travel},
        "web_poetry_line_verses": {"definition": "WEB verses whose lines carry a |q1 or |q2 poetry marker; line breaks "
                                                 "are not counted", "count": len(poetry),
                                   "family_rp_hits_on_them": poetry_overlay},
        "how_these_are_used": HOW,
        "romans_key_crosswalk": xw,
        "for_fable_end_review": ffr,
        "attribution": {"greek": ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT "
                                  "(CC BY 4.0), secondary; their attribution terms travel with any quotation"),
                        "english": "World English Bible (WEB); its attribution terms travel with any quotation"},
        "gaps": gaps,
        "logic_changes": LOGIC_CHANGES,
        "selftest": scases,
        "self_assertions": A,
    }
    return inv, ok


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", default=str(HERE))
    ap.add_argument("--out", default=None)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    out = Path(a.out) if a.out else root / "luke_device_inventory.json"
    bind(root)
    compile_all()
    if a.selftest:
        p, t, cases = selftest()
        for c in cases:
            print(c["result"], c["case"])
        print("selftest %d/%d" % (p, t))
        return 0 if p == t else 1
    inv, ok = build(root)
    data = (json.dumps(inv, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    out.write_bytes(data)
    n_pass = sum(1 for x in inv["self_assertions"] if x["result"] == "PASS")
    print("assertions %d/%d PASS; wrote %s sha256 %s" % (n_pass, len(inv["self_assertions"]), out,
                                                       hashlib.sha256(data).hexdigest()))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
