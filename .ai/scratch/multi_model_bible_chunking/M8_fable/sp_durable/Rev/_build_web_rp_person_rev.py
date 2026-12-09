"""Lane WR, attempt rev_p0_web_rp_person_wr_a1, execution rev_p0_web_rp_person_wr_a1#e1 (Opus build lane, OW-42).

Where does the WEB depart from the Greek of Revelation in grammatical PERSON or NUMBER?  RP (Robinson-Pierpont) is the
primary witness, SBLGNT stands beside it.  No morphology layer is staged, so every signal is a SURFACE form:
  - English: personal pronouns and their possessive / reflexive forms (EN_PRONOUNS);
  - Greek (compared on rev_lib's skeleton, E-66): personal, reflexive and possessive pronoun forms (GR_PRONOUNS),
    a closed table of exact verb forms (GR_EXACT), and finite-verb ENDINGS (GR_ENDINGS) whose ambiguous readings are
    named.  A rule that cannot decide returns every reading it allows; an ambiguous token counts toward a category's
    MAX only, never its MIN.  Endings are read without a lexicon, so a definite ending can land on a non-verb
    (KNOWN_MISREADS, recorded under the lane WRB ruling): every reading is a surface reading, not morphology.
Every candidate the rules raise is then read and classified by hand (CLASSIFICATION below, tier INFERRED); the class
and its note are data, the evidence slices are cut by code from the witnesses at run time.

Usage (run from OUT with python -B, PYTHONUTF8=1):
  python -B _build_web_rp_person_rev.py [--root <Rev dir>] [--out <json>]        build + write the JSON
  python -B _build_web_rp_person_rev.py --selftest                              fixtures sliced from the witnesses
  python -B _build_web_rp_person_rev.py --show Rev.5.10,Rev.13.1                reading aid: three short slices
  python -B _build_web_rp_person_rev.py --show-cands A:B | --show-recall A:B     reading aid for classification
--root names the Rev directory whose tools/rev_lib.py is imported by exact path (rev_lib binds itself to its own
location: the default is OUT/mirror/M8/sp_durable/Rev).  Output is deterministic (no clock, no environment).
"""
import argparse
import hashlib
import importlib.util
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_ROOT = HERE / "mirror" / "M8" / "sp_durable" / "Rev"
DEFAULT_OUT = HERE / "rev_web_rp_person.json"
ATTEMPT = "rev_p0_web_rp_person_wr_a1"
EXECUTION = ATTEMPT + "#e1"
X = "X"  # the non-verb / no-person reading
CATS = ("1sg", "1pl", "2sg", "2pl", "3sg", "3pl")


def load_rev_lib(root: Path):
    path = (Path(root) / "tools" / "rev_lib.py").resolve()
    spec = importlib.util.spec_from_file_location("rev_lib", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["rev_lib"] = mod
    spec.loader.exec_module(mod)
    return mod, path


# ----------------------------------------------------------------------------------------------------------------
# RULES (data).  Rule ids appear in every token record, so a checker can trace any count to its rule.
# ----------------------------------------------------------------------------------------------------------------
EN_PRONOUNS = {  # English token (lower-cased, possessive 's stripped) -> category
    "i": "1sg", "me": "1sg", "my": "1sg", "mine": "1sg", "myself": "1sg",
    "we": "1pl", "us": "1pl", "our": "1pl", "ours": "1pl", "ourselves": "1pl",
    "you": "2", "your": "2", "yours": "2",                                  # EN-AMB-YOU: person 2, number undecided
    "yourself": "2sg", "thou": "2sg", "thee": "2sg", "thy": "2sg", "thine": "2sg",
    "yourselves": "2pl", "ye": "2pl",
    "he": "3sg", "him": "3sg", "his": "3sg", "himself": "3sg",
    "she": "3sg", "her": "3sg", "hers": "3sg", "herself": "3sg",
    "it": "3n", "its": "3n", "itself": "3n",                                # EN-IT: 3rd singular neuter, kept apart
    "they": "3pl", "them": "3pl", "their": "3pl", "theirs": "3pl", "themselves": "3pl",
}
EN_RULES = {
    "EN-PRON": "An English personal pronoun, possessive or reflexive (EN_PRONOUNS) is one signal of its category. "
               "English finite verbs are not read: English requires an explicit subject, so a verb adds no "
               "independent person signal (am/is/are are not counted).",
    "EN-AMB-YOU": "you/your/yours mark person 2 but not number: they count in category '2' only. The rules can "
                  "never decide a 2nd-person NUMBER departure from them; every verse where this matters is listed "
                  "under undecidable with this rule id. yourself/thou/thee/thy/thine are 2sg; yourselves/ye 2pl.",
    "EN-IT": "it/its/itself are 3rd singular but are kept apart (category 3n): English uses 'it' as a dummy "
             "subject and for neuter referents, so 3n is read only in test T3c.",
    "EN-TOKEN": "Tokens are [A-Za-z]+ runs (with an internal apostrophe kept) of rev_lib.norm_english(text), "
                "lower-cased; [fn] markers are removed by norm_english.",
    "EN-CONTRACTION": "A token with an internal apostrophe is read by its head when the tail is s/ll/re/ve/m/d "
                      "(I'll, you're, it's; a noun's possessive has no pronoun head); let's is 1pl (let us).",
}

# Greek forms are skeleton forms (rev_lib.skeleton: marks stripped, casefolded, final sigma -> sigma).
_P = {}
def _pron(cat, forms, rule):
    for f in forms.split():
        _P[f] = (frozenset([cat]) if isinstance(cat, str) else frozenset(cat), rule)
_pron("1sg", "εμου μου εμοι μοι εμε με εμαυτου εμαυτω εμαυτον", "GR-PRON-1sg")
_pron("1sg", "εμοσ εμη εμον εμησ εμω εμην εμα εμων εμοισ εμασ εμουσ εμαι εμαισ", "GR-POSS-1sg")
_pron("1pl", "ημων ημιν ημασ", "GR-PRON-1pl")
_pron("2sg", "σου σοι σε σεαυτου σεαυτω σεαυτον σαυτου σαυτον", "GR-PRON-2sg")
_pron("2sg", "σοσ ση σον σησ σω σην σα σων σοισ σασ σουσ σαι σαισ", "GR-POSS-2sg")
_pron("2pl", "υμων υμιν υμασ", "GR-PRON-2pl")
_pron("3sg", "αυτοσ αυτου αυτω αυτον αυτη αυτησ αυτην αυτο", "GR-PRON-3sg")
_pron("3pl", "αυτοι αυτων αυτοισ αυτουσ αυται αυταισ αυτασ αυτα", "GR-PRON-3pl")
_pron("3sg", "εαυτου εαυτω εαυτον εαυτησ εαυτη εαυτην", "GR-REFL-3sg")
_pron(("3pl", "1pl", "2pl"), "εαυτων εαυτοισ εαυτουσ εαυτασ", "GR-AMB-REFL-PL")
_pron("1sg", "καμοι καμε", "GR-CRASIS-1sg")       # κἀμοί, κἀμέ (καί + 1sg pronoun)
_pron("1sg", "εγω καγω", "GR-NOM-1sg")            # ἐγώ, κἀγώ
_pron("1pl", "ημεισ", "GR-NOM-1pl")
_pron("2sg", "συ", "GR-NOM-2sg")
_pron("2pl", "υμεισ", "GR-NOM-2pl")
GR_PRONOUNS = _P
GR_POSS_PREFIX = (("ημετερ", "1pl", "GR-POSS-1pl"), ("υμετερ", "2pl", "GR-POSS-2pl"))

GR_EXACT = {  # closed table of exact (mostly irregular) forms: skeleton -> readings
    "ειμι": {"1sg"}, "ει": {"2sg", X}, "εστιν": {"3sg"}, "εστι": {"3sg"}, "εσμεν": {"1pl"}, "εστε": {"2pl"},
    "εισιν": {"3pl"}, "εισι": {"3pl"}, "ην": {"1sg", "3sg", X}, "ησαν": {"3pl"}, "εσται": {"3sg"},
    "εσονται": {"3pl"}, "εση": {"2sg"}, "ημην": {"1sg"}, "εσομαι": {"1sg"}, "οιδα": {"1sg"}, "οιδασ": {"2sg"},
    "ιδε": {"2sg", "IMPV"}, "δευτε": {"2pl", "IMPV"}, "ιδου": {X},
}
IMPV = "IMPV"  # pseudo-reading: a form that is (or may be) an imperative, which an English imperative renders with
               # no pronoun; it keeps the token out of MIN (GR-IMPV), like X
GR_EXACT = {k: frozenset(v) for k, v in GR_EXACT.items()}
GR_EXACT_NOTES = {
    "ει": "GR-AMB-EI: 2sg of the copula or the conjunction 'if' (same skeleton)",
    "ην": "GR-AMB-HN: imperfect of the copula (1sg or 3sg) or the relative pronoun (fem. acc.; same skeleton)",
    "ιδου": "GR-IDOU: the interjection 'behold' is not counted as a 2nd-person imperative",
}
GR_STOP = frozenset((
    "και εν εισ εκ εξ τε δε ωδε ουδε μηδε οτε τοτε ουτε μητε ειτε ποτε μηποτε ενεκεν εκει αμην μεν ουν ενωπιον "
    "οπισθεν εμπροσθεν εσωθεν εξωθεν ανωθεν εκειθεν οθεν εωσ αχρι μεχρι τρεισ ουαι εβδομην").split())
BLOCKERS = frozenset((  # GR-FILTER-ART-PREP: a token right after one of these is nominal, not a finite verb
    "το τα του τησ τω τη τον την των τοισ ταισ τουσ τασ "                     # article forms with no relative twin
    "εν εισ εκ εξ επι επ εφ απο απ αφ μετα μετ μεθ κατα κατ καθ δια δι υπο υπ υφ περι προσ παρα παρ συν "
    "ενωπιον εμπροσθεν οπισθεν αχρι μεχρι χωρισ ανα αντι υπερ προ").split())

# (suffix, readings, rule id); first match wins; the stem left after the suffix must be >= 2 letters.
GR_ENDINGS = [
    ("τωσαν", {"3pl"}, "GR-V-TWSAN-3pl-impv"),
    ("ουσαν", {"3pl", X}, "GR-AMB-OUSAN"), ("ουσα", {"1sg", X}, "GR-AMB-OUSA"),
    ("σθαι", {X}, "GR-INF-STHAI"), ("ναι", {X}, "GR-INF-NAI"), ("ειν", {X}, "GR-INF-EIN"),
    ("ατω", {"3sg"}, "GR-V-TW-3sg-impv"), ("ετω", {"3sg"}, "GR-V-TW-3sg-impv"), ("ητω", {"3sg"}, "GR-V-TW-3sg-impv"),
    ("μεθα", {"1pl"}, "GR-V-METHA-1pl"), ("μεν", {"1pl"}, "GR-V-MEN-1pl"),
    ("σθε", {"2pl", IMPV}, "GR-AMB-TE-IMPV"),
    ("ποτε", {X}, "GR-ADV-POTE"),
    ("ετε", {"2pl", IMPV}, "GR-AMB-TE-IMPV"), ("ατε", {"2pl", IMPV}, "GR-AMB-TE-IMPV"),
    ("ητε", {"2pl", IMPV}, "GR-AMB-TE-IMPV"), ("ειτε", {"2pl", IMPV}, "GR-AMB-TE-IMPV"),
    ("οτε", {"2pl", IMPV}, "GR-AMB-TE-IMPV"),
    ("νται", {"3pl"}, "GR-V-NTAI-3pl"), ("ντο", {"3pl"}, "GR-V-NTO-3pl"),
    ("μαι", {"1sg"}, "GR-V-MAI-1sg"),
    ("σαι", {"2sg", X}, "GR-AMB-SAI"),
    ("ται", {"3sg", X}, "GR-AMB-TAI"),
    ("ομην", {"1sg"}, "GR-V-MHN-1sg"), ("αμην", {"1sg"}, "GR-V-MHN-1sg"),
    ("θην", {"1sg"}, "GR-V-THHN-1sg"),
    ("θησ", {"2sg", X}, "GR-AMB-THHS"),
    ("θη", {"3sg"}, "GR-V-THH-3sg"),
    ("ησαν", {"3pl"}, "GR-V-HSAN-3pl"),
    ("σαν", {"3pl", X}, "GR-AMB-SAN"),
    ("ουσιν", {"3pl", X}, "GR-AMB-SIN-3pl"), ("ουσι", {"3pl", X}, "GR-AMB-SIN-3pl"),
    ("ασιν", {"3pl", X}, "GR-AMB-SIN-3pl"), ("ασι", {"3pl", X}, "GR-AMB-SIN-3pl"),
    ("εισιν", {"3pl", X}, "GR-AMB-SIN-3pl"), ("ωσιν", {"3pl", X}, "GR-AMB-SIN-3pl"), ("ωσι", {"3pl", X}, "GR-AMB-SIN-3pl"),
    ("σιν", {X}, "GR-DAT-SIN"), ("σι", {X}, "GR-DAT-SIN"),
    ("κασ", {"2sg", X}, "GR-AMB-AS"), ("σασ", {"2sg", X}, "GR-AMB-AS"), ("ξασ", {"2sg", X}, "GR-AMB-AS"),
    ("ψασ", {"2sg", X}, "GR-AMB-AS"),
    ("ασ", {"2sg", X}, "GR-AMB-AS"),
    ("εισ", {"2sg", X}, "GR-AMB-EIS"),
    ("εσ", {"2sg", X}, "GR-AMB-ES"),
    ("ησ", {"2sg", X}, "GR-AMB-HS"),
    ("σα", {"1sg", X}, "GR-AMB-A-1sg"), ("ξα", {"1sg", X}, "GR-AMB-A-1sg"), ("ψα", {"1sg", X}, "GR-AMB-A-1sg"),
    ("κα", {"1sg", X}, "GR-AMB-A-1sg"), ("φα", {"1sg", X}, "GR-AMB-A-1sg"),
    ("θι", {"2sg", IMPV}, "GR-AMB-THI-IMPV"),
    ("μι", {"1sg"}, "GR-V-MI-1sg"),
    ("ουν", {"1sg", "3pl", X}, "GR-AMB-OUN"),
    ("ον", {"1sg", "3pl", "2sg", X}, "GR-AMB-ON"),
    ("αν", {"3pl", X}, "GR-AMB-AN"),
    ("εν", {"3sg", X}, "GR-AMB-EN"),
    ("ει", {"3sg", X}, "GR-AMB-EI-3sg"),
    ("ε", {"3sg", "2sg", X}, "GR-AMB-E"),
    ("ω", {"1sg", X}, "GR-AMB-W"),
    ("ου", {"2sg", X}, "GR-AMB-OU"),
]
GR_ENDINGS = [(s, frozenset(r), rid) for s, r, rid in GR_ENDINGS]
GR_AMBIG_NOTES = {
    "GR-AMB-SAI": "-σαι: 2sg middle or aorist active infinitive",
    "GR-AMB-TAI": "-ται: 3sg middle/passive or a 1st-declension plural noun (e.g. -ται nouns)",
    "GR-AMB-THHS": "-θης: 2sg aorist passive or an adjective/noun in -θης",
    "GR-AMB-SAN": "-σαν (other than -ησαν, -ουσαν): 3pl or a feminine accusative (πᾶσαν type)",
    "GR-AMB-SIN-3pl": "-ουσι(ν)/-ασι(ν)/-εισιν/-ωσι(ν): 3pl or a dative plural participle/noun",
    "GR-AMB-AS": "-ας (incl. -κας/-σας/-ξας/-ψας): 2sg aorist/perfect (ἔκρινας) or a participle / accusative "
                 "plural / genitive singular",
    "GR-AMB-EIS": "-εις: 2sg present or a 3rd-declension plural / aorist passive participle",
    "GR-AMB-ES": "-ες: 2sg aorist/imperfect or a 3rd-declension nominative plural",
    "GR-AMB-HS": "-ης: 2sg subjunctive or a feminine genitive singular",
    "GR-AMB-A-1sg": "-σα/-ξα/-ψα/-κα/-φα: 1sg aorist/perfect or a noun/participle in -α",
    "GR-AMB-OUN": "-ουν: contract imperfect (1sg or 3pl) or an accusative",
    "GR-AMB-ON": "-ον: 1sg or 3pl aorist/imperfect, 2sg aorist imperative, or a noun/adjective/adverb in -ον "
                 "(the εἶδον 'I saw' / 'they saw' ambiguity)",
    "GR-AMB-AN": "-αν: 3pl aorist (εἶδαν type) or an accusative in -αν",
    "GR-AMB-EN": "-εν: 3sg aorist/imperfect/perfect (movable nu) or a non-verb in -εν",
    "GR-AMB-EI-3sg": "-ει: 3sg present or a dative singular in -ει",
    "GR-AMB-E": "-ε: 3sg aorist/imperfect, 2sg imperative, or a vocative/adverb",
    "GR-AMB-W": "-ω: 1sg present/future/subjunctive or a dative singular / adverb in -ω",
    "GR-AMB-OU": "-ου: 2sg middle imperative or a genitive singular",
    "GR-AMB-REFL-PL": "ἑαυτῶν/-οῖς/-ούς/-άς: plural reflexive; Koine uses it for 1st and 2nd person too, so "
                      "the person is undecided (3pl, 1pl or 2pl)",
    "GR-AMB-EI": GR_EXACT_NOTES["ει"], "GR-AMB-HN": GR_EXACT_NOTES["ην"],
    "GR-AMB-OUSA": "-ουσα: a feminine participle (no person) or the 1sg aorist of a stem in -ου- (ἤκουσα)",
    "GR-AMB-OUSAN": "-ουσαν: a feminine accusative participle (no person) or the 3pl aorist of a stem in -ου- "
                    "(ἤκουσαν)",
    "GR-AMB-TE-IMPV": "-τε/-σθε 2pl: indicative/subjunctive (English shows 'you') or imperative / prohibitive "
                      "subjunctive (English shows no pronoun); counts toward 2nd-person MAX only",
    "GR-AMB-THI-IMPV": "-θι: 2sg imperative; English imperatives show no pronoun, so MAX only",
    "GR-IMPV-EXACT": "ἰδέ, δεῦτε: imperatives; English imperatives show no pronoun, so MAX only",
}
GR_RULES = {
    "GR-SKELETON": "Greek is tokenized on whitespace; each word is compared on rev_lib.skeleton (E-66).",
    "GR-PRON": "Personal pronoun forms (GR_PRONOUNS) are definite signals of their category; possessive (ἐμός, "
               "σός, ἡμέτερος, ὑμέτερος) and reflexive forms likewise. αὐτός forms count as 3rd person in every use "
               "(personal, intensive); the skeleton merges αὐτή/αὕτη and αὐταί/αὗται (both 3rd, same number).",
    "GR-NOM-EMPH": "A nominative personal pronoun (ἐγώ, σύ, ἡμεῖς, ὑμεῖς) doubles the subject of a finite verb: "
                   "it counts toward MIN only when no definite finite verb of the same person and number stands "
                   "in the verse (then it is a verbless subject); it always counts toward MAX.",
    "GR-EXACT": "A closed table of exact forms (GR_EXACT), checked before the endings; the copula, οἶδα, ἰδέ, δεῦτε.",
    "GR-STOP": "Particles, prepositions and adverbs whose endings would misfire (GR_STOP) carry no reading.",
    "GR-ENDINGS": "Finite-verb endings (GR_ENDINGS), longest listed first, first match wins, stem >= 2 letters. "
                  "Endings with one reading are definite; endings with several readings are AMBIGUOUS (named in "
                  "GR_AMBIG_NOTES) and count toward the MAX of each category they allow, never toward the MIN.",
    "GR-FILTER-ART-PREP": "An ambiguous-ending token directly after an article form that has no relative-pronoun "
                          "twin in the skeleton (το τα του τησ τω τη τον την των τοισ ταισ τουσ τασ) or after a "
                          "preposition is read as nominal (X). Definite endings are not filtered.",
    "GR-PARTICIPLE-INFINITIVE": "-σθαι/-ναι/-ειν infinitives carry no person; -ουσα(ν) is ambiguous "
                                "(participle, or the aorist ἤκουσα / ἤκουσαν).",
    "GR-IMPV": "Forms that are or may be imperatives (pseudo-reading IMPV) count toward 2nd-person MAX only: an "
               "English imperative shows no pronoun, so their absence from the WEB is not a departure.",
    "GR-CRASIS": "κἀγώ (nominative, under GR-NOM-EMPH), κἀμοί, κἀμέ are 1sg.",
}
TESTS = {
    "T1": "For C in 1sg, 1pl, 2: the WEB shows more C signals than the Greek could show at most (W[C] > G.max[C]).",
    "T2": "For C in 1sg, 1pl, 2: the Greek shows a definite C signal and the WEB none (W[C] == 0 < G.min[C]).",
    "T3a": "The WEB shows more 3rd plural pronouns than the Greek could show plural signals (W[3pl] > G.max[3pl]).",
    "T3b": "The Greek shows a definite 3rd plural pronoun and the WEB no 3rd plural pronoun.",
    "T3c": "The Greek shows a definite 3rd singular pronoun and the WEB no 3rd singular (he/she/it forms) but a "
           "3rd plural pronoun.",
    "HELD": "For C in 1sg, 1pl, 2: G.min[C] < W[C] <= G.max[C]: only ambiguous Greek endings make the counts meet. "
            "The rules cannot decide; the verse is listed under held with the ambiguous rule ids, never raised.",
    "SBL": "sbl_agrees_with: the same tests are run WEB-vs-SBLGNT. 'rp' when they raise every trigger WEB-vs-RP "
           "raised (the WEB departs from SBLGNT as from RP); 'web' when they raise none of them; 'partial' "
           "otherwise. At WEB/RP 13:1 the SBLGNT face is sbl:12:18 followed by sbl:13:1 (the split clause).",
}

# ----------------------------------------------------------------------------------------------------------------
# CLASSIFICATION (data: my reading of every candidate, tier INFERRED).  Filled after reading the slices.
# ----------------------------------------------------------------------------------------------------------------
CLASSIFICATION = {
    "Rev.2.24": ("false_positive", "T1 (1sg count) misfired: the WEB repeats its opening clause (a 1sg verb of saying "
                 "with a 2nd-person dative), adding a 1sg pronoun with no Greek counterpart; RP and SBLGNT show one 1sg "
                 "verb of saying and one 1sg main verb. Person and number agree."),
    "Rev.2.27": ("translation_choice", "T3a: the WEB adds a 3pl object pronoun in a restructured clause where both "
                 "Greek witnesses have a neuter plural subject with a 3sg verb (agreement-driven; the referent's "
                 "number is unchanged). RP's 2:27 also carries a 1sg clause that SBLGNT's 2:27 slice lacks; the WEB "
                 "follows RP's verse division there and its 1sg agrees with RP."),
    "Rev.5.10": ("translation_choice", "The place the Fable SB ruling measured (C2-D9). The WEB shows a 1pl object "
                 "pronoun and a 1pl subject where RP shows a 3pl object pronoun and a 3pl verb ending; SBLGNT agrees "
                 "with RP in both (its two sign sites, at the noun and at the verb, keep 3pl). The shared 1pl "
                 "possessive agrees. Class per the brief's definition: both staged Greek witnesses agree against the "
                 "WEB; whether the WEB renders a third Greek text is UNAVAILABLE (no [fn] marker stands in the WEB "
                 "5:10 slice)."),
    "Rev.6.14": ("translation_choice", "T3b: both Greek witnesses show a 3pl possessive pronoun and a 3pl verb "
                 "after a distributive compound subject; the WEB renders both as singular (3n possessive, singular "
                 "verb). A number departure of rendering; agreement-driven, referent unchanged."),
    "Rev.7.2": ("false_positive", "T3b misfired: the Greek 3pl pronoun is resumptive after a relative pronoun "
                "(pleonastic); the WEB's relative clause absorbs it and keeps the plural referent. No departure."),
    "Rev.8.7": ("translation_choice", "T3a: both Greek witnesses show a 3sg passive verb with a compound subject; "
                "the WEB renders it with a 3pl pronoun and a plural verb. Agreement-driven, referent unchanged."),
    "Rev.12.8": ("follows_other_greek", "RP shows a 3sg verb and a 3sg pronoun (one subject); the WEB shows 3pl in "
                 "both. SBLGNT shows the 3pl pronoun the WEB renders (a sign stands at it) but the 3sg verb (a sign "
                 "stands at it; its content is UNAVAILABLE). The pronoun follows SBLGNT against RP; the verb's number "
                 "is a WEB rendering against both. Disclosure-worthy: the number decides who fails to prevail."),
    "Rev.13.14": ("false_positive", "T3a misfired: the WEB's 3pl pronoun supplies the subject of a Greek infinitive "
                  "(no finite verb, no pronoun) whose implied subject is the plural dwellers. No number departure. "
                  "Aside: the WEB's 1sg possessive agrees with RP's 1sg possessive form, which SBLGNT lacks (a sign "
                  "stands at its article): an RP/SBLGNT person difference the WEB resolves with RP."),
    "Rev.16.4": ("translation_choice", "T3a: both Greek witnesses show a 3sg verb of becoming after a plural compound "
                 "object; the WEB renders a 3pl subject pronoun with a plural verb. Number of rendering; agreement-"
                 "driven, referent unchanged."),
    "Rev.17.6": ("false_positive", "T1 (1sg count) misfired: the WEB renders a Greek participle with a finite clause "
                 "carrying a 1sg pronoun; the participle's subject is the 1sg of the main verbs. Person and number "
                 "agree."),
    "Rev.17.9": ("false_positive", "T3b misfired: the Greek 3pl pronoun after the relative adverb is rendered by the "
                 "WEB's relative construction, keeping the plural referent. No departure."),
    "Rev.21.7": ("translation_choice", "T1: both Greek witnesses show a 3sg future verb of inheriting whose subject "
                 "is the victor; the WEB renders a 1sg subject with a 3sg object pronoun. A person "
                 "departure of rendering inside a divine promise; disclosure-worthy."),
    "Rev.21.26": ("false_positive", "T3a misfired on a WEB purpose clause (3pl) that has no counterpart in either "
                  "Greek witness: a wording departure, not a person/number one; the shared clause agrees (3pl verb "
                  "ending, 3pl English subject)."),
}
# Departures no rule raises: found by the check lanes' reading, ruled in by the Fable BOSS lane WRB
# (rev_p0_web_rp_person_wrb_a1#e1).  spans are [start, end) word indexes (web, rp, sbl) sliced by code at run time.
READING_FOUND = {
    "Rev.13.8": {"class": "follows_other_greek", "sbl_agrees_with": "web", "found_by": "WRA2",
                 "spans": ((9, 16), (3, 14), (3, 15)),
                 "note": "Found by check lane WRA2's reading of the RP/SBLGNT difference verses; no rule here reads "
                         "relative pronouns. RP's relative pronoun after the dwellers is genitive plural; SBLGNT has a "
                         "singular relative and, after the noun, a 3sg pronoun (a sign stands at each). The WEB renders "
                         "a singular (its distributive word and relative), as SBLGNT's wording has it: a number "
                         "departure from RP that follows the other Greek witness."},
    "Rev.20.13": {"class": "translation_choice", "sbl_agrees_with": "rp", "found_by": "WRA1",
                  "spans": ((21, 30), (21, 28), (21, 28)),
                  "note": "Found by check lane WRA1's count rule and reading; T3b does not raise it (T3b tests presence "
                          "and the WEB shows other 3pl pronouns). Both Greek witnesses close the verse with a 3pl verb, "
                          "a distributive singular subject word and a 3pl possessive pronoun; the WEB renders the "
                          "possessive as 3sg after its distributive. A number departure of rendering; agreement-driven, "
                          "referent unchanged. A [fn] marker stands in the WEB verse; its text is not staged."},
}
# Definite or incomplete readings that land wrongly (found by check lane WRA2; ruled by lane WRB).  (rp ref, word
# index, the rule the token carries, what the token is).  No test result depends on any of them (MEASURED by WRA2 and
# by WRB); the self-test checks that each still carries the stated rule, so this record cannot go stale silently.
KNOWN_MISREADS = (
    ("Rev.4.5", 9, "GR-V-NTAI-3pl", "a nominative plural noun read as a definite 3pl verb (7 RP tokens of this noun)"),
    ("Rev.5.3", 12, "GR-V-TW-3sg-impv", "an adverb read as a definite 3sg imperative"),
    ("Rev.2.23", 6, "GR-V-TW-3sg-impv", "a dative noun after a preposition read as a definite 3sg imperative"),
    ("Rev.21.11", 10, "GR-V-TW-3sg-impv", "a dative adjective read as a definite 3sg imperative"),
    ("Rev.15.6", 23, "GR-V-THH-3sg", "a neuter plural noun after an article read as a definite 3sg verb (the "
                                     "article filter covers ambiguous endings only)"),
    ("Rev.2.13", 19, "GR-AMB-W", "a 2sg aorist middle read as 1sg-or-non-verb: the 2sg reading is missing from the "
                                 "rule's set, so the verse is HELD on 1sg where a full set would raise T1 (read: the "
                                 "WEB's extra 1sg possessive follows SBLGNT's wording; see RECALL_OBSERVATIONS)"),
    ("Rev.22.17", 16, "GR-AMB-W", "a 3sg imperative read as 1sg-or-non-verb"),
)


def read_slices(R, wit, k, spans):
    web = [m.group(0) for m in EN_WORD.finditer(R.norm_english(wit["web"][k]))]
    out = {}
    for face, words, (a, b) in (("web", web, spans[0]), ("rp", wit["rp"][k].split(), spans[1]),
                                ("sbl", sbl_face(wit, k)[0].split(), spans[2])):
        out[face] = {"words": [a, b], "of": len(words), "slice": " ".join(words[a:b])}
    return out


RECALL_FINDINGS = {}  # ref -> note, for any departure found in the recall sample (a miss)
RECALL_OBSERVATIONS = {  # read in the sample; NOT person/number departures, recorded so a checker can weigh them
    "Rev.2.13": "The WEB shows a 1sg possessive at the martyr's second title that RP lacks and SBLGNT prints (a sign "
                "stands there): an added pronoun following SBLGNT's wording, not a changed person or number (the "
                "3:3 standard). Recorded under the lane WRB ruling; both check lanes read it.",
    "Rev.3.3": "RP shows the 2sg object pronoun twice (two prepositional phrases); the WEB renders the second only. "
               "SBLGNT lacks the first. An absent pronoun, not a changed person or number; the WEB's wording here "
               "matches SBLGNT's.",
    "Rev.13.10": "Voice, not person/number: RP's second conditional has an active future verb; the WEB renders a "
                 "passive, as SBLGNT's wording has it. Person (3sg) agrees.",
}
AGREE_REF = "Rev.22.16"  # the not-raised all-agree fixture for --selftest (chosen by reading)

EN_WORD = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")


def en_tokens(R, text):
    out = []
    for i, m in enumerate(EN_WORD.finditer(R.norm_english(text))):
        w = m.group(0)
        low = w.lower()
        if low == "let's":
            cat = "1pl"                                   # EN-CONTRACTION: let's = let us
        elif "'" in low:
            head, tail = low.split("'", 1)
            cat = EN_PRONOUNS.get(head) if tail in ("s", "ll", "re", "ve", "m", "d") else None
        else:
            cat = EN_PRONOUNS.get(low)
        out.append({"i": i, "w": w, "cat": cat})
    return out


def en_counts(toks):
    W = Counter()
    for t in toks:
        c = t["cat"]
        if not c:
            continue
        W[c] += 1
        if c in ("2sg", "2pl"):
            W["2"] += 1
    return W


def gr_reading(s):
    if s in GR_PRONOUNS:
        r, rule = GR_PRONOUNS[s]
        return r, rule
    for pre, cat, rule in GR_POSS_PREFIX:
        if s.startswith(pre):
            return frozenset([cat]), rule
    if s in GR_EXACT:
        rid = {"ει": "GR-AMB-EI", "ην": "GR-AMB-HN", "ιδου": "GR-IDOU", "ιδε": "GR-IMPV-EXACT",
               "δευτε": "GR-IMPV-EXACT"}.get(s, "GR-EXACT")
        return GR_EXACT[s], rid
    if s in GR_STOP:
        return frozenset([X]), "GR-STOP"
    for suf, r, rid in GR_ENDINGS:
        if s.endswith(suf) and len(s) - len(suf) >= 2:
            return r, rid
    return frozenset([X]), "GR-NONE"


def gr_tokens(R, text):
    out, prev = [], None
    for i, w in enumerate(text.split()):
        for s in R.skeleton(w).split():
            r, rule = gr_reading(s)
            if X in r and len(r) > 1 and prev in BLOCKERS:
                r, rule = frozenset([X]), rule + "+GR-FILTER-ART-PREP"
            out.append({"i": i, "w": w, "s": s, "r": r, "rule": rule})
            prev = s
    return out


def gr_counts(toks):
    mn, mx, pdef, pmx = Counter(), Counter(), Counter(), Counter()
    verb_def = set()
    for t in toks:
        if len(t["r"]) == 1 and X not in t["r"] and not t["rule"].startswith(("GR-PRON", "GR-POSS", "GR-REFL", "GR-NOM")):
            verb_def |= set(t["r"])
    for t in toks:
        cats = set(t["r"]) - {X, IMPV}
        if not cats:
            continue
        is_pron = t["rule"].startswith(("GR-PRON", "GR-POSS", "GR-REFL", "GR-NOM", "GR-AMB-REFL"))
        definite = len(t["r"]) == 1
        if t["rule"].startswith("GR-NOM") and cats & verb_def:
            definite = False
            t["nom_emph"] = True
        for c in cats:
            mx[c] += 1
            if is_pron:
                pmx[c] += 1
        if cats & {"2sg", "2pl"}:
            mx["2"] += 1
        if definite:
            c = next(iter(cats))
            mn[c] += 1
            if c in ("2sg", "2pl"):
                mn["2"] += 1
            if is_pron:
                pdef[c] += 1
    return {"min": mn, "max": mx, "pron_def": pdef, "pron_max": pmx}


def triggers(W, G):
    t = []
    for c in ("1sg", "1pl", "2"):
        if W[c] > G["max"][c]:
            t.append("T1:" + c)
        if W[c] == 0 and G["min"][c] > 0:
            t.append("T2:" + c)
    if W["3pl"] > G["max"]["3pl"]:
        t.append("T3a:3pl")
    if W["3pl"] == 0 and G["pron_def"]["3pl"] > 0:
        t.append("T3b:3pl")
    if G["pron_def"]["3sg"] > 0 and W["3sg"] + W["3n"] == 0 and W["3pl"] > 0:
        t.append("T3c:3sg")
    return t


def held(W, G, toks):
    out = []
    for c in ("1sg", "1pl", "2"):
        if G["min"][c] < W[c] <= G["max"][c] and G["max"][c] > G["min"][c]:
            want = {"2sg", "2pl"} if c == "2" else {c}
            rules = sorted({t["rule"] for t in toks if len(t["r"]) > 1 and set(t["r"]) & want})
            out.append({"cat": c, "web": W[c], "greek_min": G["min"][c], "greek_max": G["max"][c], "rules": rules})
    return out


def trig_cats(trigs):
    cs = set()
    for tr in trigs:
        c = tr.split(":")[1]
        cs |= {"2", "2sg", "2pl"} if c == "2" else {c}
        if tr.startswith("T3c"):
            cs |= {"3pl"}
    return cs


def gvec(G, cats):
    return {c: [G["min"][c], G["max"][c]] for c in sorted(cats)}


def sbl_face(wit, k):
    if k == (13, 1):
        return wit["sbl"][(12, 18)] + " " + wit["sbl"][(13, 1)], ["sbl:Rev.12.18", "sbl:Rev.13.1"]
    return wit["sbl"][k], ["sbl:Rev.%d.%d" % k]


def compare_verse(R, wit, k):
    web, rp = wit["web"][k], wit["rp"][k]
    sbl, sbl_refs = sbl_face(wit, k)
    et, rt, st = en_tokens(R, web), gr_tokens(R, rp), gr_tokens(R, sbl)
    W, G, S = en_counts(et), gr_counts(rt), gr_counts(st)
    trs = triggers(W, G)
    rec = {"k": k, "W": W, "G": G, "S": S, "et": et, "rt": rt, "st": st, "trig": trs, "held": held(W, G, rt),
           "sbl_refs": sbl_refs}
    if trs:
        strs = triggers(W, S)
        rec["trig_web_vs_sbl"] = strs
        common = set(trs) & set(strs)
        rec["sbl_agrees_with"] = "rp" if common == set(trs) else ("web" if not common else "partial")
    return rec


def window(words, i, n=4):
    return " ".join(words[max(0, i - n): i + n + 1])


def evidence(R, wit, rec):
    k = rec["k"]
    cats = trig_cats(rec["trig"]) | {"3sg", "3pl"}
    web_words = [m.group(0) for m in EN_WORD.finditer(R.norm_english(wit["web"][k]))]
    rp_words = wit["rp"][k].split()
    sbl_text, _ = sbl_face(wit, k)
    sbl_words = sbl_text.split()

    def gsel(toks, words):
        out = []
        for t in toks:
            rc = set(t["r"]) - {X, IMPV}
            if rc and (rc & cats or rc & {"1sg", "1pl", "2sg", "2pl"}):
                out.append([t["i"], t["w"], "/".join(sorted(t["r"])), t["rule"] + ("+GR-NOM-EMPH" if t.get("nom_emph") else "")])
        return out
    ev = {
        "web_ref": "web:" + R.ref(*k), "rp_ref": "rp:" + R.ref(*k), "sbl_refs": rec["sbl_refs"],
        "web_signals": [[t["i"], t["w"], t["cat"]] for t in rec["et"] if t["cat"]],
        "rp_signals": gsel(rec["rt"], rp_words),
        "sbl_signals": gsel(rec["st"], sbl_words),
    }
    first = [t["i"] for t in rec["et"] if t["cat"] and (t["cat"] in cats or t["cat"] in ("1sg", "1pl", "2", "2sg", "2pl"))]
    if first:
        ev["web_window"] = window(web_words, first[0], 6)
    gfirst = [s[0] for s in ev["rp_signals"]]
    if gfirst:
        ev["rp_window"] = window(rp_words, gfirst[0], 6)
    sfirst = [s[0] for s in ev["sbl_signals"]]
    if sfirst:
        ev["sbl_window"] = window(sbl_words, sfirst[0], 6)
    return ev


def zone_case(R, wit):
    """The standing clause: RP prints it at the head of 13:1, SBLGNT as its own verse 12:18."""
    rp13, sbl13, sbl1218, web13 = wit["rp"][(13, 1)], wit["sbl"][(13, 1)], wit["sbl"][(12, 18)], wit["web"][(13, 1)]
    rtoks = gr_tokens(R, rp13)
    key = R.skeleton(sbl13).split()[:2]
    j = next(n for n in range(len(rtoks) - 1) if [rtoks[n]["s"], rtoks[n + 1]["s"]] == key)
    rp_head = " ".join(rp13.split()[: rtoks[j]["i"]])
    en = R.norm_english(web13)
    m = re.search(r"[.;:!?]", en)
    web_head = en[: m.end()] if m else en
    Gh, Sh = gr_counts(gr_tokens(R, rp_head)), gr_counts(gr_tokens(R, sbl1218))
    Wh = en_counts(en_tokens(R, web_head))
    rp_sk, sb_sk = R.skeleton(rp_head).split(), R.skeleton(sbl1218).split()
    word_diff = [[n, a, b] for n, (a, b) in enumerate(zip(rp_head.split(), sbl1218.split()))
                 if R.skeleton(a) != R.skeleton(b)]
    rp_v, sb_v = gvec(Gh, CATS), gvec(Sh, CATS)
    raised = rp_v != sb_v
    if Wh["1sg"] > 0 and Gh["min"]["1sg"] > 0 and Sh["max"]["1sg"] == 0:
        follows = "rp"
    elif Wh["1sg"] == 0 and Sh["min"]["3sg"] > 0 and Gh["max"]["3sg"] == 0:
        follows = "sbl"
    else:
        follows = "undecided"
    return {
        "case": "standing_clause_12_18_13_1",
        "rp_ref": "rp:Rev.13.1 (head, before the words SBLGNT's 13:1 opens with)", "sbl_ref": "sbl:Rev.12.18",
        "web_ref": "web:Rev.13.1 (first sentence)",
        "rp_head": rp_head, "sbl_12_18": sbl1218, "web_head": web_head,
        "rp_head_skeleton_words": len(rp_sk), "sbl_12_18_skeleton_words": len(sb_sk),
        "words_differing_on_skeleton": word_diff,
        "signals": {"rp_head": rp_v, "sbl_12_18": sb_v, "web_head": {c: Wh[c] for c in ("1sg", "1pl", "2", "3sg", "3n", "3pl")}},
        "raised": raised, "sbl_agrees_with_rp": rp_v == sb_v, "web_follows": follows,
        "note": "SBLGNT's 13:1 opens at the two skeleton words located in RP 13:1 by code; the RP words before them "
                "are the standing clause. Person labels are INFERRED from surface endings (GR_ENDINGS).",
    }


def build(root):
    R, libpath = load_rev_lib(root)
    wit = R.load_witnesses()
    keys = sorted(wit["web"])
    assert keys == sorted(wit["rp"]), "WEB and RP faces differ"
    recs = {k: compare_verse(R, wit, k) for k in keys}
    return R, wit, recs, libpath


def stretches(recs):
    keys = sorted(recs)
    runs, cur = [], []
    for k in keys:
        r = recs[k]
        if sum(r["G"]["min"][c] for c in ("1sg", "1pl", "2")) >= 1:
            cur.append(k)
        else:
            if len(cur) >= 3:
                runs.append(cur)
            cur = []
    if len(cur) >= 3:
        runs.append(cur)
    return runs


def recall_sample(recs):
    nr = [k for k in sorted(recs) if not recs[k]["trig"]]
    g12 = lambda k: sum(recs[k]["G"]["min"][c] for c in ("1sg", "1pl", "2"))
    w12 = lambda k: sum(recs[k]["W"][c] for c in ("1sg", "1pl", "2"))
    picks = []
    for ch in sorted({k[0] for k in recs}):
        cand = [k for k in nr if k[0] == ch]
        if not cand:
            continue
        a = max(cand, key=lambda k: (g12(k), -k[1]))
        picks.append(a)
        rest = [k for k in cand if k != a]
        if rest:
            picks.append(rest[len(rest) // 2])
    runs = stretches(recs)
    for run in runs:
        cand = [k for k in run if k in set(nr)]
        if cand:
            b = max(cand, key=lambda k: (w12(k), -k[0], -k[1]))
            if b not in picks:
                picks.append(b)
    return sorted(set(picks)), runs


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def assemble(R, wit, recs, root, libpath):
    cands = []
    for k in sorted(recs):
        r = recs[k]
        ref = R.ref(*k)
        rf = READING_FOUND.get(ref)
        if not r["trig"] and not rf:
            continue
        cls = CLASSIFICATION.get(ref) or ((rf["class"], rf["note"]) if rf else None)
        cands.append({
            "ref": {"web": "web:" + ref, "rp": "rp:" + ref, "sbl": r["sbl_refs"]},
            "triggers": r["trig"] or ["READ:" + rf["found_by"]],
            "signals": {"web": {c: r["W"][c] for c in ("1sg", "1pl", "2", "2sg", "2pl", "3sg", "3n", "3pl")},
                        "rp": gvec(r["G"], ("1sg", "1pl", "2", "2sg", "2pl", "3sg", "3pl")),
                        "sbl": gvec(r["S"], ("1sg", "1pl", "2", "2sg", "2pl", "3sg", "3pl"))},
            "sbl_agrees_with": r["sbl_agrees_with"] if r["trig"] else rf["sbl_agrees_with"],
            "triggers_web_vs_sbl": r["trig_web_vs_sbl"] if r["trig"] else [],
            "found_by": "rules" if r["trig"] else rf["found_by"],
            "read_slices": None if r["trig"] else read_slices(R, wit, k, rf["spans"]),
            "class": cls[0] if cls else "unclassified",
            "class_note": cls[1] if cls else None,
            "evidence": evidence(R, wit, r),
            "tier": "INFERRED",
        })
    counts = Counter(c["class"] for c in cands)
    sample, runs = recall_sample(recs)
    verses = []
    for k in sorted(recs):
        r = recs[k]
        verses.append({"ref": R.ref(*k),
                       "web": {c: r["W"][c] for c in ("1sg", "1pl", "2", "2sg", "2pl", "3sg", "3n", "3pl") if r["W"][c]},
                       "rp": {c: v for c, v in gvec(r["G"], ("1sg", "1pl", "2", "2sg", "2pl", "3sg", "3pl")).items() if v[1]},
                       "sbl": {c: v for c, v in gvec(r["S"], ("1sg", "1pl", "2", "2sg", "2pl", "3sg", "3pl")).items() if v[1]},
                       "raised": bool(r["trig"]), "held": r["held"]})
    und_you = [R.ref(*k) for k in sorted(recs) if recs[k]["W"]["2"] and recs[k]["G"]["max"]["2"]]
    root = Path(root)
    return {
        "book": "Rev",
        "produced_by": {"attempt_id": ATTEMPT, "execution_id": EXECUTION, "model": "claude-opus-5-5",
                        "builder": "_build_web_rp_person_rev.py", "rev_lib": str(libpath.name),
                        "corrected_under": "lane WRB ruling rev_p0_web_rp_person_wrb_a1#e1 (Fable BOSS, OW-42): "
                                           "corrections K1-K14",
                        "input_sha256": {n: sha(root / n) for n in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt",
                                                                    "pmarks_Rev.json", "web_greek_offset_map.json",
                                                                    "verse_inventory.json", "web_greek_verse_check.json",
                                                                    "tools/rev_lib.py")}},
        "method": {"english": EN_RULES, "english_pronouns": EN_PRONOUNS, "greek": GR_RULES,
                   "greek_pronouns": {f: [sorted(r), rule] for f, (r, rule) in sorted(GR_PRONOUNS.items())},
                   "greek_possessive_prefixes": [list(p) for p in GR_POSS_PREFIX],
                   "greek_exact": {f: sorted(r) for f, r in sorted(GR_EXACT.items())},
                   "greek_stop": sorted(GR_STOP), "greek_filter_blockers": sorted(BLOCKERS),
                   "greek_endings": [[s, sorted(r), rid] for s, r, rid in GR_ENDINGS],
                   "ambiguity_rules": GR_AMBIG_NOTES, "tests": TESTS,
                   "faces": "WEB and RP compared verse by verse at offset zero (404 verses); SBLGNT beside RP, with "
                            "the 12:18/13:1 split handled as a zone case."},
        "tier": "INFERRED (every classification: no morphology layer is staged; signals are surface forms)",
        "candidates": cands,
        "counts": {"verses": len(recs), "candidates": len(cands), "by_class": dict(sorted(counts.items())),
                   "by_trigger": dict(sorted(Counter(t for c in cands for t in c["triggers"]).items())),
                   "sbl_agrees_with": dict(sorted(Counter(c["sbl_agrees_with"] for c in cands).items())),
                   "held_verses": sum(1 for v in verses if v["held"]),
                   "rule_raised": sum(1 for c in cands if c["found_by"] == "rules"),
                   "reading_found": sum(1 for c in cands if c["found_by"] != "rules")},
        "recall_sample": {"rule": "Among verses NOT raised: per chapter (a) the verse with the most definite RP "
                                  "1st/2nd-person signals (earliest on a tie) and (b) the middle verse of the rest; "
                                  "plus, for every speech-heavy stretch (a maximal run of >= 3 consecutive verses "
                                  "each with a definite RP 1st/2nd-person signal), its not-raised verse with the most "
                                  "WEB 1st/2nd-person pronouns, when not already picked.",
                          "speech_heavy_stretches": [[R.ref(*r[0]), R.ref(*r[-1]), len(r)] for r in runs],
                          "verses": [R.ref(*k) for k in sample], "n": len(sample),
                          "misses": RECALL_FINDINGS,
                          "observations_not_departures": RECALL_OBSERVATIONS,
                          "result": ("no departure found in the sample" if not RECALL_FINDINGS
                                     else "%d miss(es) recorded" % len(RECALL_FINDINGS))},
        "zone_cases": [zone_case(R, wit)],
        "rp_sbl_person_differences": {
            "rule": "verses (other than 13:1, see zone_cases) where RP and SBLGNT differ in definite (MIN) 1st/2nd-"
                    "person signals or in definite 3rd-person pronoun number; computed, NOT read or classified "
                    "(outside the WEB-vs-RP scope); listed for the strategy owner",
            "verses": [[R.ref(*k), gvec(recs[k]["G"], ("1sg", "1pl", "2")), gvec(recs[k]["S"], ("1sg", "1pl", "2")),
                        "web_" + ",".join(c for c in ("1sg", "1pl", "2") if recs[k]["W"][c])]
                       for k in sorted(recs) if k != (13, 1) and (
                           any(recs[k]["G"]["min"][c] != recs[k]["S"]["min"][c] for c in ("1sg", "1pl", "2"))
                           or any(recs[k]["G"]["pron_def"][c] != recs[k]["S"]["pron_def"][c] for c in ("3sg", "3pl")))]},
        "undecidable": {"EN-AMB-YOU_2nd_number": und_you,
                        "note": "verses where the WEB shows 'you' forms and the Greek a 2nd-person signal: a "
                                "2nd-person NUMBER departure there cannot be decided from the English surface"},
        "known_misreads": [{"ref": "rp:" + ref, "word_index": i, "word": wit["rp"][kk].split()[i],
                            "rule": next(t["rule"] for t in recs[kk]["rt"] if t["i"] == i), "what": what}
                           for ref, i, _rid, what in KNOWN_MISREADS
                           for kk in [tuple(map(int, ref.split(".")[1:]))]],
        "verses": verses,
        "limit": LIMIT,
    }


LIMIT = ("Surface forms only: no morphology layer is staged, so every person/number label is INFERRED. Greek finite "
         "verbs are read from endings with named ambiguities (an ambiguous token raises MAX, never MIN), so a "
         "departure that hides behind an ambiguous ending (e.g. -ον 1sg/3pl) is HELD, not raised. 2nd-person NUMBER "
         "cannot be read from English 'you'. English 'it' is read only in T3c. 3rd-person signals are compared on "
         "pronouns (T3b, T3c) and on a plural ceiling (T3a) only, not on verb subjects. Speaker changes are not "
         "measured. WEB footnote texts are not staged, so no footnote is described. Class 'translation_choice' "
         "means only that the two staged Greek witnesses agree against the WEB; whether the WEB renders a third "
         "Greek text is UNAVAILABLE. T3b and T3c test presence, not counts, so a number change beside other "
         "pronouns of the same number is not raised (20:13); relative pronouns and English each/everyone are not "
         "read (13:8): a candidate whose found_by is not 'rules' was found by a check lane's reading and ruled in by "
         "lane WRB. Noun number is not read. Definite endings are read without a lexicon and land on some non-verbs "
         "(known_misreads). The self-test's ambiguity fixtures test that an ambiguous token never counts toward MIN, "
         "not that a rule's reading set is complete. rp_sbl_person_differences lists definite signals only, so a "
         "difference behind an ambiguous ending (11:12, 18:4) is absent from it.")


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=1) + "\n"


def show(R, wit, recs, k, brief=False):
    r = recs[k]
    sbl, refs = sbl_face(wit, k)
    print("==", R.ref(*k), "TRIG", r["trig"], "| sbl", r.get("sbl_agrees_with"), r.get("trig_web_vs_sbl"),
          "| held", [(h["cat"], h["rules"]) for h in r["held"]])
    print("  W", {c: r["W"][c] for c in ("1sg", "1pl", "2", "3sg", "3n", "3pl") if r["W"][c]},
          "RP", {c: v for c, v in gvec(r["G"], ("1sg", "1pl", "2", "3sg", "3pl")).items() if v[1]},
          "SB", {c: v for c, v in gvec(r["S"], ("1sg", "1pl", "2", "3sg", "3pl")).items() if v[1]})
    print("  WEB:", wit["web"][k])
    print("  RP :", wit["rp"][k])
    if not brief or gvec(r["G"], CATS + ("2",)) != gvec(r["S"], CATS + ("2",)):
        print("  SBL:", sbl)
    else:
        print("  SBL: same person/number signal counts as RP")


def selftest(root):
    R, wit, recs, _ = build(root)
    results = []

    def case(name, ok, detail):
        results.append({"case": name, "ok": bool(ok), "detail": detail})

    r = recs[(5, 10)]
    case("5:10 raised (T1 on 1pl), SBLGNT agrees with RP", "T1:1pl" in r["trig"] and r["sbl_agrees_with"] == "rp",
         {"triggers": r["trig"], "sbl_agrees_with": r["sbl_agrees_with"]})
    if AGREE_REF:
        c, v = map(int, AGREE_REF.split(".")[1:])
        a = recs[(c, v)]
        s_tr = triggers(a["W"], a["S"])
        has = all(sum(x[c2] for c2 in ("1sg", "1pl", "2")) > 0 for x in (a["W"], a["G"]["min"], a["S"]["min"]))
        case("agreeing verse %s not raised (WEB-vs-RP and WEB-vs-SBL), all three show 1st/2nd person" % AGREE_REF,
             not a["trig"] and not s_tr and has, {"triggers": a["trig"], "web_vs_sbl": s_tr, "all_show_person": has})
    else:
        case("agreeing verse not raised", False, "AGREE_REF not set")
    z = zone_case(R, wit)
    case("standing clause raised, SBLGNT disagrees with RP, WEB follows RP",
         z["raised"] and not z["sbl_agrees_with_rp"] and z["web_follows"] == "rp",
         {"signals": z["signals"], "web_follows": z["web_follows"]})
    # one fixture per ambiguity rule: the first witness token (RP, then SBLGNT; book order) the rule decides
    order = sorted(recs)
    for rid in sorted(GR_AMBIG_NOTES):
        hit = None
        for face in ("rt", "st"):
            for k in order:
                for t in recs[k][face]:
                    if t["rule"] == rid:
                        hit = (face, k, t)
                        break
                if hit:
                    break
            if hit:
                break
        if not hit:
            results.append({"case": "ambiguity fixture " + rid, "ok": None,
                            "detail": "NOT RUN: no token in either Greek witness reaches this rule; not counted "
                                      "as a pass"})
            continue
        face, k, t = hit
        ok = len(t["r"]) > 1 and gr_reading(t["s"])[1] == rid
        counts = gr_counts([t])
        ok = ok and all(counts["min"][c] == 0 for c in CATS)
        case("ambiguity fixture " + rid, ok, {"face": {"rt": "rp", "st": "sbl"}[face], "ref": R.ref(*k),
                                             "word_index": t["i"], "word": t["w"], "readings": sorted(t["r"]),
                                             "min_counts_zero": all(counts["min"][c] == 0 for c in CATS)})
    # EN-AMB-YOU: the first WEB 'you'-class token counts as person 2 with no number
    hit = next(((k, t) for k in order for t in recs[k]["et"] if t["cat"] == "2"), None)
    W = en_counts([hit[1]])
    case("ambiguity fixture EN-AMB-YOU", W["2"] == 1 and W["2sg"] == 0 and W["2pl"] == 0,
         {"ref": R.ref(*hit[0]), "word_index": hit[1]["i"], "word": hit[1]["w"], "counts": dict(W)})
    # GR-NOM-EMPH: the first verse where a nominative pronoun meets a definite verb of its category
    hit = next(((k, t) for k in order for t in recs[k]["rt"] if t.get("nom_emph")), None)
    if hit:
        k, t = hit
        cat = next(iter(t["r"]))
        solo = gr_counts([t])
        case("ambiguity fixture GR-NOM-EMPH", recs[k]["G"]["max"][cat] > recs[k]["G"]["min"][cat] and solo["min"][cat] == 1,
             {"ref": R.ref(*k), "word_index": t["i"], "word": t["w"], "cat": cat,
              "verse_min": recs[k]["G"]["min"][cat], "verse_max": recs[k]["G"]["max"][cat]})
    else:
        case("ambiguity fixture GR-NOM-EMPH", False, "no instance found")
    # GR-FILTER-ART-PREP: the first token the filter turned nominal
    hit = next(((k, t) for k in order for t in recs[k]["rt"] if t["rule"].endswith("+GR-FILTER-ART-PREP")), None)
    case("ambiguity fixture GR-FILTER-ART-PREP", hit is not None and hit[1]["r"] == frozenset([X]),
         {"ref": R.ref(*hit[0]), "word_index": hit[1]["i"], "word": hit[1]["w"], "rule": hit[1]["rule"]} if hit else None)
    # pinned fixtures (lane WRB ruling): locations known by reading, so a wrong reading fails
    t = next(t for t in recs[(5, 10)]["rt"] if t["i"] == 4)
    case("pinned filter fixture: rp 5:10 word 4 (a dative after an article) is filtered to X; unfiltered it is ambiguous",
         t["r"] == frozenset([X]) and t["rule"].endswith("+GR-FILTER-ART-PREP") and "1sg" in gr_reading(t["s"])[0],
         {"word": t["w"], "rule": t["rule"]})
    t = next(t for t in recs[(2, 24)]["rt"] if t["i"] == 2)
    case("pinned filter control: rp 2:24 word 2 (a 1sg verb after a particle) keeps its ambiguous reading",
         "1sg" in t["r"] and len(t["r"]) > 1 and not t["rule"].endswith("+GR-FILTER-ART-PREP"),
         {"word": t["w"], "rule": t["rule"]})
    for ref, i, rid, _what in KNOWN_MISREADS:
        kk = tuple(map(int, ref.split(".")[1:]))
        t = next(t for t in recs[kk]["rt"] if t["i"] == i)
        case("known misread recorded truly: rp %s word %d carries %s" % (ref, i, rid), t["rule"] == rid,
             {"word": t["w"], "rule": t["rule"]})
    for ref, rf in sorted(READING_FOUND.items()):
        kk = tuple(map(int, ref.split(".")[1:]))
        case("reading-found %s is not rule-raised (a stated rule limit) and carries a departure class" % ref,
             not recs[kk]["trig"] and rf["class"] in ("follows_other_greek", "translation_choice"),
             {"triggers": recs[kk]["trig"], "class": rf["class"]})
    ok = all(c["ok"] for c in results if c["ok"] is not None)
    return ok, results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(DEFAULT_ROOT))
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--selftest-out")
    ap.add_argument("--show")
    ap.add_argument("--show-cands")
    ap.add_argument("--show-recall")
    a = ap.parse_args()
    if a.selftest:
        ok, res = selftest(a.root)
        for c in res:
            print("NOT-RUN" if c["ok"] is None else ("PASS" if c["ok"] else "FAIL"), c["case"])
        ran = [c for c in res if c["ok"] is not None]
        print("SELFTEST", "GREEN" if ok else "RED", "%d/%d" % (sum(c["ok"] for c in ran), len(ran)),
              "not run: %d" % (len(res) - len(ran)))
        if a.selftest_out:
            Path(a.selftest_out).write_text(dump({"ok": ok, "cases": res}), encoding="utf-8", newline="\n")
        sys.exit(0 if ok else 1)
    R, wit, recs, libpath = build(a.root)
    if a.show or a.show_cands or a.show_recall:
        if a.show:
            for tok in a.show.split(","):
                c, v = map(int, tok.split(".")[1:])
                show(R, wit, recs, (c, v))
        if a.show_cands:
            lo, hi = map(int, a.show_cands.split(":"))
            ks = [k for k in sorted(recs) if recs[k]["trig"]][lo:hi]
            for k in ks:
                show(R, wit, recs, k, brief=True)
        if a.show_recall:
            lo, hi = map(int, a.show_recall.split(":"))
            for k in recall_sample(recs)[0][lo:hi]:
                show(R, wit, recs, k, brief=True)
        return
    out = assemble(R, wit, recs, a.root, libpath)
    Path(a.out).write_text(dump(out), encoding="utf-8", newline="\n")
    c = out["counts"]
    print("verses", c["verses"], "candidates", c["candidates"], "held", c["held_verses"])
    print("by_class", c["by_class"])
    print("by_trigger", c["by_trigger"])
    print("sbl", c["sbl_agrees_with"])
    print("recall n", out["recall_sample"]["n"], "stretches", len(out["recall_sample"]["speech_heavy_stretches"]))
    z = out["zone_cases"][0]
    print("zone raised", z["raised"], "sbl_agrees_rp", z["sbl_agrees_with_rp"], "web_follows", z["web_follows"],
          "diff", z["words_differing_on_skeleton"])
    print("raised:", " ".join("%s[%s]" % (x["ref"]["web"][8:], ",".join(x["triggers"])) for x in out["candidates"]))
    print("sha256", hashlib.sha256(Path(a.out).read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
