"""Hand-curated test graph for the custody pack (T990, spec section 5).

Output: out/custody_graph.json  ({"nodes": {id: {...}}, "edges": [{...}]})

Rules followed
- Only terms from ontology_core.yaml and packs/custody.pack.yaml are used as
  classes, predicates, qualifiers and facet values (validate_custody_graph.py
  loads both files at run time and checks every use).
- Every edge: assertion_mode, confidence, evidence_ref (list of node ids).
- Every contested fact is two or more edges with different claimants.
- No verdict fields. No network, no imported data. Quotes (field `quote`) are
  at most 200 characters and come from ancient public-domain texts only.
- Facts the builder was not sure of are left out and listed in SKIPPED.
- Things the vocabulary could not say are listed in GAPS (used by REPORT.md).
Run: python build_custody_graph.py
"""
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "scripts"))
from validate_source_provenance import load_provenance  # noqa: E402  (manifests read at build time, never hard-coded)
sys.path.insert(0, HERE)
import import_prior_archives as IMP  # noqa: E402  (fixtures read through the legacy map)
import yaml  # noqa: E402
import evidence_binding as EB  # noqa: E402  (T990 codex fix: checked quotations are bound to the held copy's bytes)
nodes, edges = {}, []
_CQ = {}  # edge id -> list of (evidence node id, locator, quote) to be verified against the held copy at the end of the build


def N(nid, cls, label, **props):
    if "writing_system" in props and cls not in ("Manuscript", "Artifact"):
        # the pack's writing_system axis applies to physical objects only; other nodes use original_language
        props["original_language"] = props.pop("writing_system")
    if nid in nodes:
        assert nodes[nid]["class"] == cls, (nid, cls, nodes[nid]["class"])
        nodes[nid].update(props)
        return nid
    nodes[nid] = {"class": cls, "preferred_label": label, **props}
    return nid


def E(s, p, o, ev, conf="high", am="asserted_by_source", **q):
    assert s in nodes, ("missing subject", s)
    assert o in nodes, ("missing object", o)
    ev = [ev] if isinstance(ev, str) else list(ev)
    for x in ev:
        assert x in nodes, ("missing evidence", x)
    cq = q.pop("cq", None)
    e = {"id": f"e{len(edges) + 1:04d}", "s": s, "p": p, "o": o,
         "assertion_mode": am, "confidence": conf, "evidence_ref": ev}
    e.update(q)
    edges.append(e)
    if cq:
        _CQ[e["id"]] = cq
    return e["id"]


# ---------------------------------------------------------------- helpers
def W(slug, label, author=None, survival=None, nb=None, na=None, cls="Work", **props):
    """A Work node (or a Work subclass). The work is its own evidence for authorship."""
    nid = f"work.{slug}"
    if survival:
        props["work_survival"] = survival
    if nb is not None:
        props["not_before"], props["not_after"] = nb, (na if na is not None else nb)
    N(nid, cls, label, **props)
    if author:
        E(author, "authorOf", nid, nid)
    return nid


def PERSON(slug, label, nb=None, na=None, **props):
    if nb is not None:
        props["not_before"], props["not_after"] = nb, (na if na is not None else nb)
    return N(f"person.{slug}", "Person", label, **props)


def THINK(slug, label, **props):
    return N(f"thinker.{slug}", "Thinker", label, **props)


def TRAD(slug, label, **props):
    return N(f"tradition.{slug}", "Tradition", label, **props)


def TR(scope):
    """Claimant = the tradition itself; scope label = the same value."""
    return {"claimant": f"tradition.{scope}", "tradition_scope": scope}


def SC(who, scope="academic_biblical_studies"):
    return {"claimant": who, "tradition_scope": scope}


# ---------------------------------------------------------------- chronology
CHRON = N("chronology.ce", "Chronology", "Conventional Common Era year numbering")
W_CAL = N("work.ce_calendar_convention", "Work", "Common Era year numbering (convention)",
          citation="Common Era (Anno Domini) year numbering, introduced by Dionysius Exiguus in 525; a convention, not a source of any historical fact",
          source_access="convention")
# The repository's own source manifests: the record of which copies this project holds.
W_REPO = N("work.repo_source_manifests", "Work", "Source manifests of this repository (data/raw/**/source_manifest.yaml)",
           citation="Logos Scripture Graph repository, data/raw/**/source_manifest.yaml (one manifest per stored source)",
           source_access="project_record")
# Editions and translations of which this project holds a stored copy (the copies are built from the manifests at the end).
ED_TISCH8 = N("ed.tischendorf_8", "CriticalEdition", "Tischendorf, Novum Testamentum Graece, 8th critical edition (1869 to 1872)", not_before=1869, not_after=1872, writing_system="greek")
ED_CLEM = N("ed.clementine_vulgate", "Edition", "Clementine Vulgate (1592, 1598)", not_before=1592, not_after=1598, writing_system="latin")
ED_UXLC = N("ed.uxlc", "Edition", "Unicode/XML Leningrad Codex (UXLC), a transcription of the Leningrad Codex", writing_system="hebrew_square")
ED_LXXB = N("ed.lxx_brenton", "Edition", "Brenton, The Septuagint with Apocrypha: Greek and English (1851), Greek text", not_before=1851, not_after=1851, writing_system="greek")
ED_SBL = N("ed.sblgnt", "CriticalEdition", "SBL Greek New Testament (SBLGNT, 2010)", not_before=2010, not_after=2010, writing_system="greek")
ED_TRB = N("ed.tr_boyd", "Edition", "Greek Textus Receptus, with manuscript annotations by Adam Boyd (digital text)", writing_system="greek")
N("tr.kjv_1769", "Translation", "King James Version, 1769 Oxford standard text", translation_approach="formal_equivalence", not_before=1769, not_after=1769)


def PER(a, b=None, label=None):
    """A Period node for years a..b (CE). Every Period follows the one chronology."""
    b = a if b is None else b
    nid = f"period.{a}" if a == b else f"period.{a}_{b}"
    if nid not in nodes:
        lab = label or (f"{a} CE" if a == b else f"{a} to {b} CE")
        N(nid, "Period", lab, not_before=a, not_after=b)
        E(nid, "followsChronology", CHRON, W_CAL, am="structural_deterministic")
    return nid


NOW = 2026  # test-graph "present" for open-ended periods

# ---------------------------------------------------------------- traditions (one node per core tradition_scope value used)
for _s, _l in [
    ("roman_catholic", "Roman Catholic tradition"),
    ("eastern_orthodox", "Eastern Orthodox tradition"),
    ("oriental_orthodox", "Oriental Orthodox tradition"),
    ("ethiopian_orthodox", "Ethiopian Orthodox tradition"),
    ("church_of_the_east", "Church of the East tradition"),
    ("lutheran", "Lutheran tradition"),
    ("reformed", "Reformed tradition"),
    ("anabaptist", "Anabaptist tradition"),
    ("pre_division_patristic", "Patristic tradition before the divisions"),
    ("latin_western", "Latin western tradition"),
]:
    TRAD(_s, _l)

# Exegetical schools (Tradition subclass)
N("school.alexandrian", "ExegeticalSchool", "Alexandrian school of interpretation")
N("school.antiochene", "ExegeticalSchool", "Antiochene school of interpretation")

# ---------------------------------------------------------------- communions and parties
N("communion.catholic_church", "Communion", "Catholic Church", self_designation="Catholic Church (Ecclesia catholica)",
  exonyms=["Romanist", "Papist"])
N("communion.church_of_rome", "Communion", "Church of Rome", self_designation="Holy Roman Church (Sancta Romana Ecclesia)",
  exonyms=["Latins"])
N("communion.church_of_constantinople", "Communion", "Church of Constantinople",
  self_designation="Church of Constantinople (Ecumenical Patriarchate)", exonyms=["Greeks"])
N("communion.eastern_orthodox", "Communion", "Eastern Orthodox Church",
  self_designation="Orthodox Catholic Church", exonyms=["Greek Church"])
N("communion.oriental_orthodox", "Communion", "Oriental Orthodox Churches",
  self_designation="Oriental Orthodox Churches", exonyms=["Monophysite churches", "Jacobites (Syriac Orthodox)"])
N("communion.coptic_orthodox", "Communion", "Coptic Orthodox Church of Alexandria",
  self_designation="Coptic Orthodox Church", note="One member of the Oriental Orthodox family; the 1973 declaration with Rome is its act alone (codex review section 5).")
N("communion.church_of_the_east", "Communion", "Church of the East",
  self_designation="Church of the East", exonyms=["Nestorian church"])
N("communion.ethiopian_orthodox", "Communion", "Ethiopian Orthodox Tewahedo Church",
  self_designation="Ethiopian Orthodox Tewahedo Church")
N("party.nicene", "Party", "Nicene party", self_designation="Those who confess the faith of Nicaea",
  note="Scholarly label; later called pro-Nicene.")
N("party.eusebians", "Party", "Eusebian party (circle of Eusebius of Nicomedia)",
  self_designation="Followers of the teaching of Lucian and of Eusebius", exonyms=["Arians"],
  note="Scholarly grouping of Arius's supporters; Arius's own followers did not use 'Arian'.")
N("party.homoians", "Party", "Homoian party", self_designation="Those who confess the Son like the Father according to the Scriptures",
  exonyms=["Arians (opponents' label)"])
N("party.homoiousians", "Party", "Homoiousian party (circle of Basil of Ancyra)",
  self_designation="Those who confess the Son like the Father in substance")
N("party.chalcedonians", "Party", "Chalcedonian party", self_designation="Orthodox and catholic Church of the Definition",
  exonyms=["Melkites (imperialists, opponents' label)", "Dyophysites"])
N("party.miaphysites", "Party", "Miaphysite party",
  self_designation="Orthodox of the faith of Cyril (one incarnate nature of God the Word)",
  exonyms=["Monophysites", "Jacobites", "Eutychians (opponents' label)"])
N("party.east_syriac_dyophysites", "Party", "Party of the Church of the East in the 5th and 6th centuries",
  self_designation="Church of the East", exonyms=["Nestorians"])
N("group.apostolic_church", "PeopleGroup", "The apostolic church (first-century communities)")


# ================================================================ places
for _s, _l in [("nicaea", "Nicaea"), ("constantinople", "Constantinople"), ("ephesus", "Ephesus"),
               ("chalcedon", "Chalcedon"), ("rome", "Rome"), ("toledo", "Toledo"), ("aachen", "Aachen"),
               ("caesarea_maritima", "Caesarea Maritima"), ("alexandria", "Alexandria"), ("tyre", "Tyre"),
               ("sinai", "Mount Sinai region (St Catherine's)"), ("trent", "Trent"), ("westminster", "Westminster"),
               ("florence", "Florence")]:
    N(f"place.{_s}", "Place", _l)

# ================================================================ ancient works used as evidence (authors are Persons)
PERSON("eusebius_caesarea", "Eusebius of Caesarea", nb=260, na=340)
PERSON("athanasius", "Athanasius of Alexandria", nb=296, na=373)
PERSON("arius", "Arius", nb=256, na=336)
PERSON("alexander_alexandria", "Alexander of Alexandria", nb=250, na=328)
PERSON("eusebius_nicomedia", "Eusebius of Nicomedia", nb=270, na=341)
PERSON("eustathius_antioch", "Eustathius of Antioch", nb=270, na=337)
PERSON("hosius", "Hosius of Cordoba", nb=257, na=359)
PERSON("constantine", "Constantine I", nb=272, na=337)
PERSON("secundus", "Secundus of Ptolemais", nb=300, na=340)
PERSON("theonas", "Theonas of Marmarica", nb=300, na=340)
PERSON("macarius_jerusalem", "Macarius of Jerusalem", nb=300, na=335)
PERSON("marcellus_ancyra", "Marcellus of Ancyra", nb=280, na=374)
PERSON("vitus", "Vitus (presbyter, legate of Rome)", nb=325)
PERSON("vincentius", "Vincentius (presbyter, legate of Rome)", nb=325)
PERSON("valens_mursa", "Valens of Mursa", nb=335, na=375)
PERSON("ursacius", "Ursacius of Singidunum", nb=335, na=375)
PERSON("basil_ancyra", "Basil of Ancyra", nb=336, na=365)
PERSON("eunomius", "Eunomius of Cyzicus", nb=335, na=394)
PERSON("epiphanius", "Epiphanius of Salamis", nb=310, na=403)
PERSON("socrates_scholasticus", "Socrates Scholasticus", nb=380, na=450)
PERSON("sozomen", "Sozomen", nb=400, na=450)

W_VC = W("eusebius_vita_constantini", "Eusebius, Life of Constantine", "person.eusebius_caesarea", "extant_direct", nb=337, na=340)
W_ADECR = W("athanasius_de_decretis", "Athanasius, On the Decrees of Nicaea", "person.athanasius", "extant_direct", nb=350, na=356)
W_ASYN = W("athanasius_de_synodis", "Athanasius, On the Synods of Ariminum and Seleucia", "person.athanasius", "extant_direct", nb=359, na=361)
W_AAFR = W("athanasius_ad_afros", "Athanasius, Letter to the Bishops of Africa", "person.athanasius", "extant_direct", nb=369, na=372)
W_AHIST = W("athanasius_history_of_the_arians", "Athanasius, History of the Arians", "person.athanasius", "extant_direct", nb=357, na=358)
W_AORA = W("athanasius_orations_against_the_arians", "Athanasius, Orations against the Arians", "person.athanasius", "extant_direct", nb=339, na=345)
W_ALEX = W("arius_letter_to_alexander", "Arius, Letter to Alexander of Alexandria", "person.arius",
           "whole_in_quotation", nb=320, na=323, note="Preserved whole, but only inside Athanasius (De Synodis 16) and Epiphanius (Panarion 69).")
W_AEUS = W("arius_letter_to_eusebius_of_nicomedia", "Arius, Letter to Eusebius of Nicomedia", "person.arius",
           "whole_in_quotation", nb=318, na=323, note="Preserved whole inside Theodoret, Church History 1.5, and Epiphanius.")
W_THAL = W("arius_thalia", "Arius, Thalia", "person.arius", "fragments_in_quotation", nb=319, na=325,
           note="Known only from short quotations, chiefly in Athanasius (Orations 1.5-6; De Synodis 15).")
W_EUNOM = W("eunomius_apology", "Eunomius, Apology", "person.eunomius", "extant_direct", nb=360, na=361)
W_EPIPH = W("epiphanius_panarion", "Epiphanius, Panarion", "person.epiphanius", "extant_direct", nb=374, na=377)
W_SOC = W("socrates_church_history", "Socrates Scholasticus, Church History", "person.socrates_scholasticus", "extant_direct", nb=439, na=440)
W_SOZ = W("sozomen_church_history", "Sozomen, Church History", "person.sozomen", "extant_direct", nb=440, na=450)
W_EUSNIC = W("eusebius_nicomedia_letter_to_paulinus", "Eusebius of Nicomedia, Letter to Paulinus of Tyre", "person.eusebius_nicomedia",
             "whole_in_quotation", nb=318, na=323, note="Preserved whole inside Theodoret, Church History 1.6.")
W_LISTS = W("nicene_subscription_lists", "Lists of the bishops at Nicaea (later reconstructions of the subscriptions)", None, "extant_direct",
            nb=325, na=500, note="The lists differ in names and totals; the original acts are lost.")

# ================================================================ councils, creeds, decrees (shared by several scenarios)
def COUNCIL(slug, label, nb, na, scope, place=None, **props):
    nid = f"council.{slug}"
    N(nid, "Council", label, not_before=nb, not_after=na, council_scope=scope, **props)
    return nid


C_NICAEA = COUNCIL("nicaea_325", "Council of Nicaea (325)", 325, 325, "imperial_council")
C_CP1 = COUNCIL("constantinople_381", "Council of Constantinople (381)", 381, 381, "imperial_council")
C_EPH = COUNCIL("ephesus_431", "Council of Ephesus (431)", 431, 431, "imperial_council")
C_CHAL = COUNCIL("chalcedon_451", "Council of Chalcedon (451)", 451, 451, "imperial_council")
C_CP2 = COUNCIL("constantinople_553", "Council of Constantinople (553)", 553, 553, "imperial_council")
C_CP3 = COUNCIL("constantinople_680", "Council of Constantinople (680-681)", 680, 681, "imperial_council")
C_NIC2 = COUNCIL("nicaea_787", "Second Council of Nicaea (787)", 787, 787, "imperial_council")
C_CP4 = COUNCIL("constantinople_869", "Council of Constantinople (869-870)", 869, 870, "general_council_of_a_communion")
for _s, _l, _a, _b in [("lateran_1", "First Lateran Council (1123)", 1123, 1123), ("lateran_2", "Second Lateran Council (1139)", 1139, 1139),
                       ("lateran_3", "Third Lateran Council (1179)", 1179, 1179), ("lateran_4", "Fourth Lateran Council (1215)", 1215, 1215),
                       ("lyons_1", "First Council of Lyons (1245)", 1245, 1245), ("lyons_2", "Second Council of Lyons (1274)", 1274, 1274),
                       ("vienne", "Council of Vienne (1311-1312)", 1311, 1312), ("constance", "Council of Constance (1414-1418)", 1414, 1418),
                       ("florence", "Council of Basel-Ferrara-Florence (1431-1449)", 1431, 1449),
                       ("lateran_5", "Fifth Lateran Council (1512-1517)", 1512, 1517), ("trent", "Council of Trent (1545-1563)", 1545, 1563),
                       ("vatican_1", "First Vatican Council (1869-1870)", 1869, 1870), ("vatican_2", "Second Vatican Council (1962-1965)", 1962, 1965)]:
    COUNCIL(_s, _l, _a, _b, "general_council_of_a_communion")
C_TOLEDO3 = COUNCIL("toledo_589", "Third Council of Toledo (589)", 589, 589, "regional_council")
C_AACHEN = COUNCIL("aachen_809", "Council of Aachen (809)", 809, 809, "regional_council")
C_HOME543 = COUNCIL("home_synod_543", "Home synod at Constantinople (543)", 543, 543, "local_synod")
C_WESTM = COUNCIL("westminster_assembly", "Westminster Assembly (1643-1653)", 1643, 1653, "confessional_assembly")

CR325 = N("creed.nicaea_325", "CreedalText", "Creed of Nicaea (325)", not_before=325, not_after=325)
CR381 = N("creed.nicene_constantinopolitan_381", "CreedalText", "Nicene-Constantinopolitan Creed (381)", not_before=381, not_after=381,
        recension="constantinopolitan_381", language="grc", filioque=False)
CRLAT = N("creed.latin_with_filioque", "CreedalText", "Latin Nicene-Constantinopolitan Creed with Filioque", not_before=589, not_after=1014,
        recension="latin_with_filioque", language="lat", filioque=True)
CRCHAL = N("creed.chalcedonian_definition", "CreedalText", "Chalcedonian Definition (451)", not_before=451, not_after=451)
CRDATED = N("creed.sirmium_359_dated_creed", "CreedalText", "Dated Creed of Sirmium (359)", not_before=359, not_after=359)

W_CHAL_ACTS = W("acts_of_chalcedon", "Acts of the Council of Chalcedon", None, "extant_direct", nb=451, na=452)
# the councils issue the creeds
E(C_NICAEA, "issues", CR325, W_ADECR)
E(C_CP1, "issues", CR381, W_CHAL_ACTS, conf="medium", claimant=W_CHAL_ACTS, needs_review=True, note="The creed is first attested in the acts of Chalcedon (451); the attribution to the 381 council is reported there (conciliar record) and whether the 381 council itself issued this text is debated.")
E(C_CHAL, "issues", CRCHAL, CRCHAL)
E(C_NICAEA, "convenedBy", "person.constantine", W_VC)
E(C_CP1, "convenedBy", PERSON("theodosius_1", "Theodosius I", nb=347, na=395), W_SOZ)
E(C_EPH, "convenedBy", PERSON("theodosius_2", "Theodosius II", nb=401, na=450), W_SOC)
E(C_CHAL, "convenedBy", PERSON("marcian", "Marcian", nb=392, na=457), W_CHAL_ACTS, conf="high")

# ================================================================ NICAEA AND THE ARIANS
CTRV_ARIAN = N("controversy.arian", "Controversy", "Arian controversy (conventional name; the dispute over the Son's relation to the Father, 318 to 381)",
               not_before=318, not_after=381)
DP_BEGIN = N("dp.son_had_beginning", "DoctrinalPosition", "The Son came to be; there was when he was not")
DP_HOMOOUSIOS = N("dp.homoousios", "DoctrinalPosition", "The Son is of the same substance as the Father (homoousios)")
DP_HOMOIOUSIOS = N("dp.homoiousios", "DoctrinalPosition", "The Son is of like substance with the Father (homoiousios)")
DP_HOMOIOS = N("dp.homoios", "DoctrinalPosition", "The Son is like the Father according to the Scriptures (homoios)")
DP_ANOMOIOS = N("dp.anomoios", "DoctrinalPosition", "The Son is unlike the Father in substance (anomoios)")
for _d in (DP_BEGIN, DP_HOMOOUSIOS, DP_HOMOIOUSIOS, DP_HOMOIOS, DP_ANOMOIOS):
    E(_d, "debatedIn", CTRV_ARIAN, W_ASYN, claimant="person.athanasius", tradition_scope="pre_division_patristic")

S325 = PER(325)
# own-writing and reported advocacy (position-level)
E("person.arius", "advocates", DP_BEGIN, W_ALEX, attribution_basis="own_writing", valid_during=PER(318, 325),
  claimant="person.arius", tradition_scope="pre_division_patristic", locator="Letter to Alexander")
E("person.arius", "advocates", DP_BEGIN, W_AEUS, attribution_basis="own_writing", valid_during=PER(318, 325),
  claimant="person.arius", tradition_scope="pre_division_patristic", locator="Letter to Eusebius of Nicomedia")
E("person.eusebius_nicomedia", "advocates", DP_BEGIN, W_EUSNIC, conf="medium", attribution_basis="own_writing", valid_during=PER(318, 325),
  claimant="person.eusebius_nicomedia", tradition_scope="pre_division_patristic",
  note="His own letter says the Son was made and is not unbegotten; his wording differs from Arius's.")
E("person.athanasius", "advocates", DP_HOMOOUSIOS, W_ADECR, attribution_basis="own_writing", valid_during=PER(339, 373),
  claimant="person.athanasius", tradition_scope="pre_division_patristic", quote="ὁμοούσιον τῷ πατρί", quote_lang="grc")
E("person.alexander_alexandria", "advocates", DP_HOMOOUSIOS, W_ASYN, conf="medium", attribution_basis="reported_by_ally", valid_during=PER(318, 328),
  claimant="person.athanasius", tradition_scope="pre_division_patristic")
E("party.nicene", "advocates", DP_HOMOOUSIOS, CR325, attribution_basis="conciliar_record", valid_during=PER(325, 381),
  claimant="party.nicene")   # round 2 (D4): no tradition_scope; a party joins a tradition only by an owner-listed or reviewed membership edge
E("person.basil_ancyra", "advocates", DP_HOMOIOUSIOS, W_EPIPH, conf="medium", attribution_basis="conciliar_record", valid_during=PER(358, 360),
  claimant="person.epiphanius", tradition_scope="pre_division_patristic", locator="Panarion 73 (letter of the synod of Ancyra, 358)")
E("person.valens_mursa", "advocates", DP_HOMOIOS, W_ASYN, attribution_basis="reported_by_opponent", valid_during=PER(357, 366),
  claimant="person.athanasius", tradition_scope="pre_division_patristic", locator="De Synodis 8 (text of the Dated Creed)")
E("person.ursacius", "advocates", DP_HOMOIOS, W_ASYN, attribution_basis="reported_by_opponent", valid_during=PER(357, 366),
  claimant="person.athanasius", tradition_scope="pre_division_patristic")
E("party.homoians", "advocates", DP_HOMOIOS, CRDATED, attribution_basis="conciliar_record", valid_during=PER(357, 381),
  claimant="party.homoians")   # round 2 (D4): no tradition_scope
E("person.eunomius", "advocates", DP_ANOMOIOS, W_EUNOM, attribution_basis="own_writing", valid_during=PER(360, 394),
  claimant="person.eunomius", tradition_scope="pre_division_patristic")
E("party.eusebians", "advocates", DP_BEGIN, W_EUSNIC, conf="low", attribution_basis="reported_by_opponent", valid_during=PER(318, 337),
  claimant="person.athanasius", tradition_scope="pre_division_patristic",
  note="Group-level attribution comes from opponents; individual members differed.")
# relations among positions
E(DP_HOMOOUSIOS, "tensionsWith", DP_HOMOIOS, W_ASYN, claimant="person.athanasius", tradition_scope="pre_division_patristic")
E(DP_HOMOIOS, "tensionsWith", DP_HOMOOUSIOS, CRDATED, conf="medium", claimant="party.homoians",
  note="The Dated Creed forbids the word 'substance' (ousia) as unscriptural.")
E(DP_HOMOIOUSIOS, "partiallyAlignsWith", DP_HOMOOUSIOS, W_ASYN, claimant="person.athanasius", tradition_scope="pre_division_patristic",
  agreed_point="Athanasius (De Synodis 41) treats those who accept all but the word homoousios as brothers.",
  remaining_difference="The word homoousios itself.")
E(DP_ANOMOIOS, "tensionsWith", DP_HOMOIOUSIOS, W_EPIPH, conf="medium", claimant="person.basil_ancyra", tradition_scope="pre_division_patristic")

# Nicaea: convener, attendees, subscribers, refusers, condemnations
_attend = [
    ("person.constantine", "emperor", "high", W_VC, None),
    ("person.hosius", "president", "medium", W_AHIST, "Athanasius says Hosius presided; other accounts differ."),
    ("person.alexander_alexandria", "bishop", "high", W_LISTS, None),
    ("person.athanasius", "deacon", "high", W_SOZ, "Attended as deacon in the train of Alexander."),
    ("person.arius", "presbyter", "high", W_SOC, "Summoned to be examined; not a voting member."),
    ("person.eusebius_nicomedia", "bishop", "high", W_LISTS, None),
    ("person.eusebius_caesarea", "bishop", "high", W_LISTS, None),
    ("person.eustathius_antioch", "bishop", "high", W_LISTS, None),
    ("person.macarius_jerusalem", "bishop", "high", W_LISTS, None),
    ("person.marcellus_ancyra", "bishop", "medium", W_LISTS, None),
    ("person.secundus", "bishop", "high", W_LISTS, None),
    ("person.theonas", "bishop", "high", W_LISTS, None),
    ("person.vitus", "legate", "medium", W_LISTS, "Present for the bishop of Rome, who did not attend."),
    ("person.vincentius", "legate", "medium", W_LISTS, "Present for the bishop of Rome, who did not attend."),
]
for _p, _role, _cf, _ev, _n in _attend:
    kw = {"note": _n} if _n else {}
    E(_p, "participatesIn", C_NICAEA, _ev, conf=_cf, attendee_role=_role, **kw)
for _p, _ev, _cf, _n in [("person.hosius", W_AHIST, "medium", None), ("person.alexander_alexandria", W_ADECR, "high", None),
                         ("person.eusebius_caesarea", W_ADECR, "high", "His letter to his church (in Athanasius, De Decretis 33) explains how he signed."),
                         ("person.eusebius_nicomedia", W_SOC, "high", "Signed the creed but not the condemnation of Arius; exiled in 325."),
                         ("person.eustathius_antioch", W_LISTS, "medium", None), ("person.macarius_jerusalem", W_LISTS, "medium", None),
                         ("person.marcellus_ancyra", W_LISTS, "medium", None), ("person.vitus", W_LISTS, "medium", None),
                         ("person.vincentius", W_LISTS, "medium", None)]:
    kw = {"note": _n} if _n else {}
    _auth = [e["s"] for e in edges if e["p"] == "authorOf" and e["o"] == _ev]
    E(_p, "subscribesTo", CR325, _ev, conf=_cf, valid_during=S325, claimant=(_auth[0] if _auth else _ev), tradition_scope="pre_division_patristic", **kw)
for _p in ("person.secundus", "person.theonas"):
    E(_p, "rejects", CR325, W_SOC, conf="high", valid_during=S325, claimant="person.socrates_scholasticus",
      tradition_scope="pre_division_patristic", note="Refused to sign and was exiled with Arius (Socrates, Church History 1.8).")
E(C_NICAEA, "condemns", DP_BEGIN, CR325, valid_during=S325, condemnation_kind="anathema", claimant=CR325, tradition_scope="pre_division_patristic",
  quote="ἦν ποτε ὅτε οὐκ ἦν", quote_lang="grc")
E(C_NICAEA, "condemns", "person.arius", W_SOC, conf="medium", valid_during=S325, condemnation_kind="excommunication",
  claimant="person.socrates_scholasticus", tradition_scope="pre_division_patristic")
# an authority's act: the Agent issues a Decree and the Decree condemns the target (OD-2: condemns takes a Council or a Decree)
DEC_EXILE_ARIUS = N("dec.constantine_exile_of_arius", "Decree", "Imperial sentence exiling Arius after Nicaea (325 to 327)", decree_kind="edict", not_before=325, not_after=327)
DEC_BURN_ARIUS = N("dec.constantine_edict_on_the_writings_of_arius", "Decree", "Imperial edict ordering the writings of Arius to be burned (as reported by Socrates)", decree_kind="edict",
                   not_before=325, not_after=325)
E("person.constantine", "issues", DEC_EXILE_ARIUS, W_SOC, conf="medium", claimant=W_SOC)
E("person.constantine", "issues", DEC_BURN_ARIUS, W_SOC, conf="medium", claimant=W_SOC)
E(DEC_EXILE_ARIUS, "condemns", "person.arius", W_SOC, conf="medium", valid_during=PER(325, 327), condemnation_kind="exile",
  claimant="person.socrates_scholasticus", tradition_scope="pre_division_patristic")
E(DEC_BURN_ARIUS, "condemns", W_THAL, W_SOC, conf="medium", valid_during=S325, condemnation_kind="book_condemnation",
  claimant="person.socrates_scholasticus", tradition_scope="pre_division_patristic",
  note="Edict ordering the writings of Arius to be burned (Church History 1.9); it names Arius's writings in general.")
E(C_NICAEA, "occasionedBy", CTRV_ARIAN, W_VC, conf="high", claimant="person.eusebius_caesarea", tradition_scope="pre_division_patristic")

# number of bishops: later tradition vs reports close to the time (two claimants)
TH318 = N("thesis.nicaea_318_bishops", "Thesis", "318 bishops attended Nicaea")
TH250 = N("thesis.nicaea_more_than_250_bishops", "Thesis", "More than 250 bishops attended Nicaea (a lower bound only)",
          note="Node id kept from an earlier build that read the figure as 250 to 300; Eusebius gives a lower bound and no ceiling. The 318 of Athanasius is a separate attributed tradition.")
E(TH318, "hasSubject", C_NICAEA, W_AAFR)
E(TH250, "hasSubject", C_NICAEA, W_VC, conf="medium", locator="Life of Constantine III.8", needs_review=True)
E("person.athanasius", "advocates", TH318, W_AAFR, attribution_basis="own_writing", valid_during=PER(369, 373),
  claimant="person.athanasius", tradition_scope="pre_division_patristic", locator="Letter to the Bishops of Africa 2")
E("person.eusebius_caesarea", "advocates", TH250, W_VC, conf="medium", attribution_basis="own_writing", valid_during=PER(337, 340),
  claimant="person.eusebius_caesarea", tradition_scope="pre_division_patristic", locator="Life of Constantine III.8 ('more than 250')",
  needs_review=True, note="Lower bound only: the text says more than 250 and gives no upper limit. Recalled from the printed text, not checked in a held copy. The figure 318 is a separate tradition, attributed to Athanasius.")

# Party membership over time (time-indexed alignment)
E("person.eusebius_nicomedia", "sidesWith", "party.eusebians", W_SOC, conf="medium", valid_during=PER(318, 325),
  claimant="person.socrates_scholasticus", tradition_scope="pre_division_patristic")
E("person.eusebius_nicomedia", "sidesWith", "party.eusebians", W_SOZ, conf="medium", valid_during=PER(328, 341),
  claimant="person.sozomen", tradition_scope="pre_division_patristic",
  note="Returned from exile in 328; bishop of Constantinople from 338 or 339.")
E("person.valens_mursa", "sidesWith", "party.homoians", W_ASYN, valid_during=PER(357, 366), claimant="person.athanasius",
  tradition_scope="pre_division_patristic")
E("person.ursacius", "sidesWith", "party.homoians", W_ASYN, valid_during=PER(357, 366), claimant="person.athanasius",
  tradition_scope="pre_division_patristic")
E("person.basil_ancyra", "sidesWith", "party.homoiousians", W_EPIPH, conf="medium", valid_during=PER(357, 360),
  claimant="person.epiphanius", tradition_scope="pre_division_patristic")
E("person.athanasius", "sidesWith", "party.nicene", W_ADECR, valid_during=PER(325, 373), claimant="person.athanasius",
  tradition_scope="pre_division_patristic")
E("person.alexander_alexandria", "sidesWith", "party.nicene", W_ADECR, conf="medium", valid_during=PER(318, 328),
  claimant="person.athanasius", tradition_scope="pre_division_patristic")
E("person.eustathius_antioch", "sidesWith", "party.nicene", W_LISTS, conf="medium", valid_during=PER(325, 337),
  claimant="person.athanasius", tradition_scope="pre_division_patristic")
E("person.hosius", "sidesWith", "party.nicene", W_AHIST, conf="medium", valid_during=PER(325, 357),
  claimant="person.athanasius", tradition_scope="pre_division_patristic")
E("person.hosius", "sidesWith", "party.homoians", W_AHIST, conf="low", valid_during=PER(357, 359),
  claimant="person.athanasius", tradition_scope="pre_division_patristic",
  note="Athanasius reports that Hosius signed a Sirmium formula in 357 under pressure; this is his account, and Hosius's own view is not recorded.")
E("person.marcellus_ancyra", "sidesWith", "party.nicene", W_LISTS, conf="medium", valid_during=PER(325, 336),
  claimant="person.athanasius", tradition_scope="pre_division_patristic")

# ================================================================ CREED OF 381 AND THE FILIOQUE
PERSON("augustine", "Augustine of Hippo", nb=354, na=430)
PERSON("photius", "Photius of Constantinople", nb=810, na=893)
PERSON("leo_3", "Pope Leo III", nb=750, na=816)
PERSON("benedict_8", "Pope Benedict VIII", nb=970, na=1024)
PERSON("mark_ephesus", "Mark of Ephesus", nb=1392, na=1444)
THINK("aquinas", "Thomas Aquinas")
THINK("siecienski", "A. Edward Siecienski")
THINK("kelly", "J. N. D. Kelly")
THINK("hanson", "R. P. C. Hanson")

W_AUGTRIN = W("augustine_de_trinitate", "Augustine, On the Trinity", "person.augustine", "extant_direct", nb=399, na=419)
W_MYST = W("photius_mystagogy", "Photius, Mystagogy of the Holy Spirit", "person.photius", "extant_direct", nb=880, na=886)
W_MARK = W("mark_of_ephesus_florence_speeches", "Mark of Ephesus, speeches and writings at Florence", "person.mark_ephesus", "extant_direct", nb=1438, na=1439)
W_SUMMA = W("aquinas_summa_theologiae", "Thomas Aquinas, Summa Theologiae", "thinker.aquinas", "extant_direct", nb=1265, na=1274)
W_SIEC = W("siecienski_filioque_2010", "A. E. Siecienski, The Filioque: History of a Doctrinal Controversy (2010)", "thinker.siecienski", "extant_direct", nb=2010)
W_KELLYCR = W("kelly_early_christian_creeds", "J. N. D. Kelly, Early Christian Creeds", "thinker.kelly", "extant_direct", nb=1950, na=1972)
W_KELLYCD = W("kelly_early_christian_doctrines", "J. N. D. Kelly, Early Christian Doctrines", "thinker.kelly", "extant_direct", nb=1958)
W_HANSON = W("hanson_search_1988", "R. P. C. Hanson, The Search for the Christian Doctrine of God (1988)", "thinker.hanson", "extant_direct", nb=1988)
W_BOC = W("book_of_concord", "Book of Concord (1580), including the three ecumenical creeds", None, "extant_direct", nb=1580, cls="CreedalText")
W_BELGIC = W("belgic_confession", "Belgic Confession (1561)", None, "extant_direct", nb=1561, cls="CreedalText")
W_DORDRECHT = W("dordrecht_confession_of_faith", "Dordrecht Confession of Faith (1632), a Mennonite confession", None, "extant_direct", nb=1632)
W_HELV2 = W("second_helvetic_confession", "Second Helvetic Confession (1566), a Reformed confession", None, "extant_direct", nb=1566)
W_SYNOD_E = W("synodicon_orientale", "Synodicon Orientale (acts of East Syriac synods, collected)", None, "extant_direct", nb=410, na=800)
W_NPNF = W("seven_ecumenical_councils_npnf", "Schaff and Wace (eds.), The Seven Ecumenical Councils (NPNF 2.14)", None, "extant_direct", nb=1900)
W_COD = W("conciliorum_oecumenicorum_decreta", "Conciliorum Oecumenicorum Decreta (ed. Alberigo, 1962)", None, "extant_direct", nb=1962)

DEC_EPH7 = N("dec.ephesus_431_canon_7", "Decree", "Council of Ephesus (431), canon 7: no other creed may be composed", decree_kind="canon",
             not_before=431, not_after=431)
DEC_FLOR = N("dec.laetentur_caeli_1439", "Decree", "Laetentur caeli, decree of union of the Council of Florence (1439)", decree_kind="bull",
             not_before=1439, not_after=1439)
E("council.florence", "issues", DEC_FLOR, DEC_FLOR)
E(C_EPH, "issues", DEC_EPH7, DEC_EPH7, conf="medium", claimant=DEC_EPH7, note="Canon 7 is part of the collected Ephesine canons; whether it was a canon of the council itself or a decree of the session is noted in the literature.")

CTRV_FIL = N("controversy.filioque", "Controversy", "Filioque controversy (procession of the Holy Spirit, 6th to 15th century)", not_before=589, not_after=1439)
DP_PROC_F = N("dp.procession_from_the_father", "DoctrinalPosition", "The Spirit proceeds from the Father (as principal cause)")
DP_PROC_FS = N("dp.procession_from_father_and_son", "DoctrinalPosition", "The Spirit proceeds from the Father and the Son (Filioque)")
for _d in (DP_PROC_F, DP_PROC_FS):
    E(_d, "debatedIn", CTRV_FIL, W_SIEC, claimant="thinker.siecienski", tradition_scope="academic_biblical_studies")
E("person.photius", "advocates", DP_PROC_F, W_MYST, attribution_basis="own_writing", valid_during=PER(867, 893), claimant="person.photius", tradition_scope="eastern_orthodox")
E("person.augustine", "advocates", DP_PROC_FS, W_AUGTRIN, attribution_basis="own_writing", valid_during=PER(399, 430), claimant="person.augustine", tradition_scope="latin_western",
  locator="De Trinitate 15.17.29 and 15.26.47")
E("thinker.aquinas", "advocates", DP_PROC_FS, W_SUMMA, attribution_basis="own_writing", valid_during=PER(1265, 1274), claimant="thinker.aquinas", tradition_scope="roman_catholic",
  locator="Summa Theologiae I q.36")

# 325 / 381 / Latin: three texts, the Latin form modifies 381 (adds), clarifies (Latin claim), altered (Eastern claim)
E(CRLAT, "modifies", CR381, W_MYST, conf="high", change_kind="added", claimant="person.photius", tradition_scope="eastern_orthodox",
  quote="καὶ ἐκ τοῦ Υἱοῦ", quote_lang="grc", note="Eastern claim: the added words alter the creed. See the clarifies edge for the Latin claim.")
E(CRLAT, "clarifies", CR381, DEC_FLOR, conf="high", claimant=DEC_FLOR, tradition_scope="roman_catholic",
  note="Latin claim: the addition is an explanation of the creed's meaning (Florence, 1439).")
ARG_E7 = N("arg.filioque_forbidden_by_ephesus_canon_7", "Argument", "The Filioque breaks the Ephesine ban on composing another creed")
ARG_AQ = N("arg.filioque_explanatory_addition_allowed", "Argument", "An explanatory addition to the creed by lawful authority is not 'another creed'")
E(ARG_E7, "citesAuthority", DEC_EPH7, W_MARK, claimant="person.mark_ephesus", tradition_scope="eastern_orthodox")
E("person.mark_ephesus", "advocates", ARG_E7, W_MARK, attribution_basis="own_writing", valid_during=PER(1438, 1439), claimant="person.mark_ephesus", tradition_scope="eastern_orthodox")
E("thinker.aquinas", "advocates", ARG_AQ, W_SUMMA, attribution_basis="own_writing", valid_during=PER(1265, 1274), claimant="thinker.aquinas", tradition_scope="roman_catholic",
  locator="Summa Theologiae II-II q.1 a.10")
E(ARG_AQ, "counters", ARG_E7, W_SUMMA, conf="medium", claimant="thinker.aquinas", tradition_scope="roman_catholic")
E(ARG_E7, "counters", ARG_AQ, W_MARK, conf="medium", claimant="person.mark_ephesus", tradition_scope="eastern_orthodox")
E("communion.eastern_orthodox", "rejects", CRLAT, W_MYST, valid_during=PER(867, NOW), claimant="person.photius", tradition_scope="eastern_orthodox",
  conf="high", note="Does not use the Latin form; objects both to the words and to the way they were added.")
E("communion.oriental_orthodox", "rejects", CRLAT, CR381, conf="medium", valid_during=PER(589, NOW), **TR("oriental_orthodox"),
  note="Does not use the Latin form; no separate formal act of condemnation is recorded here.")
E("communion.church_of_the_east", "rejects", CRLAT, CR381, conf="medium", valid_during=PER(589, NOW), **TR("church_of_the_east"),
  note="Does not use the Latin form; no separate formal act of condemnation is recorded here.")
E("communion.catholic_church", "receives", CRLAT, DEC_FLOR, reception_status="received", valid_during=PER(1014, NOW), **TR("roman_catholic"))
E("tradition.lutheran", "receives", CRLAT, W_BOC, reception_status="received", valid_during=PER(1580, NOW), **TR("lutheran"), conf="medium")
E("tradition.reformed", "receives", CRLAT, W_BELGIC, reception_status="received", valid_during=PER(1561, NOW), **TR("reformed"), conf="medium")
# whether 381 revises 325: a claim and a counter-claim
ARG_REV = N("arg.381_revises_325", "Argument", "The creed of 381 is the creed of 325 revised and enlarged")
ARG_NOTREV = N("arg.381_not_a_revision_of_325", "Argument", "The creed of 381 descends from a separate baptismal creed with Nicene terms inserted")
E(CR381, "revisionOf", CR325, W_CHAL_ACTS, conf="medium", claimant=W_CHAL_ACTS, tradition_scope="pre_division_patristic",
  note="Chalcedon (451, session 2) reads the 381 text as confirming Nicaea; this is that council's own framing.", needs_review=True)
E("thinker.kelly", "advocates", ARG_NOTREV, W_KELLYCR, attribution_basis="own_writing", valid_during=PER(1950, 1972), claimant="thinker.kelly", tradition_scope="academic_biblical_studies")
E(ARG_NOTREV, "counters", ARG_REV, W_KELLYCR, conf="medium", claimant="thinker.kelly", tradition_scope="academic_biblical_studies")
# timeline of the insertion
E(C_TOLEDO3, "issues", CRLAT, W_SIEC, conf="disputed", claimant=W_SIEC, note="Whether Toledo III (589) put the words into the creed text, or only into a profession of faith, is disputed; earlier Toledo texts are also argued.")
EV_ROME1014 = N("event.rome_creed_sung_1014", "Event", "Creed with Filioque sung at the coronation Mass in Rome (1014)", not_before=1014, not_after=1014)
E("person.benedict_8", "participatesIn", EV_ROME1014, W_SIEC, conf="medium")
E(EV_ROME1014, "locatedAt", "place.rome", W_SIEC, conf="medium")
E("person.leo_3", "rejects", CRLAT, W_SIEC, conf="medium", valid_during=PER(809, 810), claimant="thinker.siecienski", tradition_scope="academic_biblical_studies",
  note="Approved the teaching but declined to have the words added to the creed text.")
E(C_TOLEDO3, "precedes", C_AACHEN, W_SIEC)
E(C_AACHEN, "precedes", EV_ROME1014, W_SIEC)
E(W_CHAL_ACTS, "advocates", ARG_REV, W_CHAL_ACTS, conf="medium", attribution_basis="conciliar_record", valid_during=PER(451), claimant=W_CHAL_ACTS,
  tradition_scope="pre_division_patristic", needs_review=True)

# ================================================================ CHALCEDON AND THE ORIENTAL ORTHODOX; CHURCH OF THE EAST
for _slug, _label, _a, _b in [("cyril", "Cyril of Alexandria", 376, 444), ("nestorius", "Nestorius", 381, 451),
                              ("leo_1", "Pope Leo I", 400, 461), ("flavian", "Flavian of Constantinople", 400, 449),
                              ("eutyches", "Eutyches", 378, 454), ("dioscorus", "Dioscorus of Alexandria", 400, 454),
                              ("severus", "Severus of Antioch", 465, 538), ("babai", "Babai the Great", 551, 628),
                              ("paschasinus", "Paschasinus of Lilybaeum (legate of Rome)", 440, 470),
                              ("anatolius", "Anatolius of Constantinople", 400, 458), ("john_antioch", "John of Antioch", 400, 441),
                              ("candidianus", "Candidianus (imperial count at Ephesus)", 431, 431)]:
    PERSON(_slug, _label, nb=_a, na=_b)
THINK("frend", "W. H. C. Frend")
THINK("price", "Richard Price")
W_CYR2 = W("cyril_second_letter_to_nestorius", "Cyril, Second Letter to Nestorius (Ep. 4)", "person.cyril", "extant_direct", nb=430, na=430)
W_CYR39 = W("cyril_letter_to_john_of_antioch", "Cyril, Letter to John of Antioch (Ep. 39)", "person.cyril", "extant_direct", nb=433, na=433)
W_CYRSUC = W("cyril_letters_to_succensus", "Cyril, Letters to Succensus (Epp. 45 and 46)", "person.cyril", "extant_direct", nb=433, na=440)
W_TOME = W("leo_tome_to_flavian", "Leo I, Tome to Flavian (Ep. 28)", "person.leo_1", "extant_direct", nb=449, na=449)
W_NESTLET = W("nestorius_second_letter_to_cyril", "Nestorius, Second Letter to Cyril", "person.nestorius", "extant_direct", nb=430, na=430)
W_HERAC = W("nestorius_bazaar_of_heracleides", "Nestorius, Bazaar of Heracleides", "person.nestorius", "extant_in_translation", nb=450, na=451,
            note="Survives in Syriac only; the Greek original is lost.")
W_SEVLET = W("severus_select_letters", "Severus of Antioch, Select Letters", "person.severus", "extant_in_translation", nb=512, na=538,
             note="Survive chiefly in Syriac translation.")
W_BABAI = W("babai_book_of_the_union", "Babai the Great, Book of the Union", "person.babai", "extant_direct", nb=600, na=628)
W_FLAV448 = W("acts_of_flavian_synod_448", "Acts of the synod of Flavian at Constantinople (448), preserved in the acts of Chalcedon", None, "extant_direct", nb=448, na=448)
W_FREND = W("frend_monophysite_movement_1972", "W. H. C. Frend, The Rise of the Monophysite Movement (1972)", "thinker.frend", "extant_direct", nb=1972)
W_PRICE = W("price_acts_constantinople_553", "R. Price, The Acts of the Council of Constantinople of 553 (2009)", "thinker.price", "extant_direct", nb=2009)
DEC_CHRISTOLOGICAL_1990 = N("dec.agreed_statement_chambesy_1990", "Decree", "Second Agreed Statement of the Eastern and Oriental Orthodox Joint Commission (Chambesy, 1990)",
                            decree_kind="joint_declaration", not_before=1990, not_after=1990)
DEC_ANBA_1989 = N("dec.agreed_statement_anba_bishoy_1989", "Decree", "First Agreed Statement of the Eastern and Oriental Orthodox Joint Commission (Anba Bishoy, 1989)",
                  decree_kind="joint_declaration", not_before=1989, not_after=1989)
DEC_COMMON_1973 = N("dec.common_declaration_paul_vi_shenouda_1973", "Decree", "Common Declaration of Pope Paul VI and Pope Shenouda III (1973)",
                    decree_kind="joint_declaration", not_before=1973, not_after=1973)
DEC_COMMON_1994 = N("dec.common_christological_declaration_1994", "Decree", "Common Christological Declaration of the Catholic Church and the Assyrian Church of the East (1994)",
                    decree_kind="joint_declaration", not_before=1994, not_after=1994)

CTRV_CHR = N("controversy.christological", "Controversy", "Christological controversy (431 to 451 and after)", not_before=428, not_after=553)
DP_THEOTOKOS = N("dp.theotokos", "DoctrinalPosition", "Mary is the God-bearer (Theotokos)")
DP_CHRISTOTOKOS = N("dp.christotokos", "DoctrinalPosition", "Mary is the Christ-bearer (Christotokos), not God-bearer")
DP_MIAPHYSIS = N("dp.one_incarnate_nature", "DoctrinalPosition", "One incarnate nature of God the Word (mia physis tou theou logou sesarkomene)")
DP_TWONAT = N("dp.two_natures_one_person", "DoctrinalPosition", "One person in two natures, unconfused, unchanged, undivided, unseparated")
DP_EUTYCH = N("dp.humanity_absorbed_one_nature_after_union", "DoctrinalPosition",
              "After the union there is one nature, and Christ's humanity is not of one substance with ours")
DP_TWOQ = N("dp.two_natures_two_qnome_one_prosopon", "DoctrinalPosition", "Two natures with their two qnome united in one prosopon")
for _d in (DP_THEOTOKOS, DP_CHRISTOTOKOS, DP_MIAPHYSIS, DP_TWONAT, DP_EUTYCH, DP_TWOQ):
    E(_d, "debatedIn", CTRV_CHR, W_FREND, claimant="thinker.frend", tradition_scope="academic_biblical_studies")

E("person.cyril", "advocates", DP_THEOTOKOS, W_CYR2, attribution_basis="own_writing", valid_during=PER(428, 444), claimant="person.cyril", tradition_scope="pre_division_patristic")
E("person.cyril", "advocates", DP_MIAPHYSIS, W_CYRSUC, attribution_basis="own_writing", valid_during=PER(433, 444), claimant="person.cyril", tradition_scope="pre_division_patristic",
  quote="μία φύσις τοῦ θεοῦ λόγου σεσαρκωμένη", quote_lang="grc")
E("person.severus", "advocates", DP_MIAPHYSIS, W_SEVLET, attribution_basis="own_writing", valid_during=PER(512, 538), claimant="person.severus", tradition_scope="oriental_orthodox")
E("communion.coptic_orthodox", "advocates", DP_MIAPHYSIS, DEC_COMMON_1973, attribution_basis="own_writing", valid_during=PER(1973), claimant="communion.coptic_orthodox",
  conf="medium", needs_review=True,
  note="Evidence is the Coptic pope's own statement of faith in the 1973 common declaration (Paul VI and Shenouda III). It is the act of the Coptic Orthodox Church only; it is not recorded as the act of the other Oriental Orthodox churches.")
E("person.nestorius", "advocates", DP_CHRISTOTOKOS, W_NESTLET, attribution_basis="own_writing", valid_during=PER(428, 431), claimant="person.nestorius", tradition_scope="church_of_the_east")
E("person.leo_1", "advocates", DP_TWONAT, W_TOME, conf="medium", attribution_basis="own_writing", valid_during=PER(449, 461), claimant="person.leo_1", tradition_scope="roman_catholic",
  quote="salva igitur proprietate utriusque naturae et substantiae, et in unam coeunte personam", quote_lang="lat", needs_review=True,
  note="Quotation recalled, not checked against a text.")
E("party.chalcedonians", "advocates", DP_TWONAT, CRCHAL, attribution_basis="conciliar_record", valid_during=PER(451, NOW), claimant="party.chalcedonians",
  quote="ἐν δύο φύσεσιν ἀσυγχύτως, ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως", quote_lang="grc")
E("person.babai", "advocates", DP_TWOQ, W_BABAI, attribution_basis="own_writing", valid_during=PER(600, 628), claimant="person.babai", tradition_scope="church_of_the_east")
E("person.eutyches", "advocates", DP_EUTYCH, W_FLAV448, conf="medium", attribution_basis="reported_by_opponent", valid_during=PER(448, 451), claimant="person.flavian",
  tradition_scope="pre_division_patristic", note="Known through the record of Flavian's synod and Leo's letters; no text by Eutyches is used here.")
# Miaphysite and Eutychian are different positions; Oriental Orthodox condemn Eutyches too
E(DP_MIAPHYSIS, "tensionsWith", DP_EUTYCH, W_SEVLET, conf="medium", claimant="person.severus", tradition_scope="oriental_orthodox",
  note="Severus holds that Christ's humanity is consubstantial with ours, which Eutyches is reported to have denied.")
# The Oriental Orthodox refusal of Eutyches: a communion has no decree here, so it is a dated rejection with a standing claim (OD-1), not a condemns edge.
E("communion.oriental_orthodox", "rejects", DP_EUTYCH, DEC_CHRISTOLOGICAL_1990, conf="medium", valid_during=PER(1990, NOW),
  review_status="unreviewed", claim_role="normative_position", claimant="communion.oriental_orthodox", tradition_scope="oriental_orthodox", needs_review=True,
  note="Recalled: the 1990 agreed statement of the Eastern and Oriental Orthodox joint commission records both families refusing Eutyches. A joint-commission text is not a synodal act of either communion, so no doctrinal_standing is recorded (round 2, see GAPS). Severus of Antioch had anathematised him earlier (see his letters).")
E(C_CHAL, "condemns", DP_EUTYCH, CRCHAL, conf="medium", valid_during=PER(451), condemnation_kind="anathema", claimant=CRCHAL, tradition_scope="eastern_orthodox")
DEC_FLAV = N("dec.flavian_synod_448_deposition_of_eutyches", "Decree", "Sentence of the synod of Flavian deposing Eutyches (448)", decree_kind="deposition",
             not_before=448, not_after=448)
E("person.flavian", "issues", DEC_FLAV, W_FLAV448, conf="high")
E(DEC_FLAV, "condemns", "person.eutyches", W_FLAV448, valid_during=PER(448), condemnation_kind="deposition", claimant=W_FLAV448, tradition_scope="eastern_orthodox")
E(C_CHAL, "condemns", "person.dioscorus", W_CHAL_ACTS, valid_during=PER(451), condemnation_kind="deposition", claimant=W_CHAL_ACTS, tradition_scope="roman_catholic",
  note="Session 3. The Oriental Orthodox regard this deposition as unjust; see their rejects edge against Chalcedon.")
E(DP_TWONAT, "tensionsWith", DP_MIAPHYSIS, W_TOME, conf="medium", claimant="person.leo_1", tradition_scope="roman_catholic")
E(DP_MIAPHYSIS, "tensionsWith", DP_TWONAT, W_SEVLET, conf="medium", claimant="person.severus", tradition_scope="oriental_orthodox")
E(DP_MIAPHYSIS, "partiallyAlignsWith", DP_TWONAT, DEC_ANBA_1989, claimant=DEC_ANBA_1989, tradition_scope="eastern_orthodox", conf="medium",
  agreed_point="One Christ, perfect God and perfect man.", remaining_difference="Whether Chalcedon and later councils are received as ecumenical.")
E(DP_MIAPHYSIS, "partiallyAlignsWith", DP_TWONAT, DEC_COMMON_1973, claimant=DEC_COMMON_1973, tradition_scope="roman_catholic", conf="medium",
  agreed_point="A common profession of faith in Christ's one divinity and humanity.", remaining_difference="Reception of Chalcedon and the later councils.",
  needs_review=True, note="The declaration of Paul VI and Shenouda III concerns the Coptic Orthodox Church only; it does not establish a formal act of all Oriental Orthodox bodies.")
E(DP_TWOQ, "partiallyAlignsWith", DP_TWONAT, DEC_COMMON_1994, claimant=DEC_COMMON_1994, tradition_scope="roman_catholic", conf="medium",
  agreed_point="Each side's formulas express the same faith.", remaining_difference="Mary's title is accepted in different words, and Ephesus and Chalcedon are not shared.")
E(DP_TWOQ, "partiallyAlignsWith", DP_TWONAT, DEC_COMMON_1994, claimant=DEC_COMMON_1994, tradition_scope="church_of_the_east", conf="medium",
  agreed_point="The Assyrian Church of the East reads the declaration as agreeing that each side's formulas express the same faith.",
  remaining_difference="The Assyrian Church of the East's own reading of the same declaration; the councils after Ephesus are not shared.")
E(DP_CHRISTOTOKOS, "tensionsWith", DP_THEOTOKOS, W_CYR2, claimant="person.cyril", tradition_scope="pre_division_patristic")
E(C_EPH, "condemns", "person.nestorius", W_SOC, conf="medium", valid_during=PER(431), condemnation_kind="deposition", claimant=W_SOC, tradition_scope="pre_division_patristic")
E(C_EPH, "condemns", DP_CHRISTOTOKOS, W_CYR2, conf="medium", valid_during=PER(431), condemnation_kind="anathema", claimant=W_CYR2, tradition_scope="pre_division_patristic",
  note="The council approved Cyril's Second Letter as agreeing with Nicaea and deposed Nestorius; a separate anathema on the title is debated.", needs_review=True)
# Ephesus 431 and Chalcedon attendance
for _p, _c, _role, _cf in [("person.cyril", C_EPH, "president", "high"), ("person.nestorius", C_EPH, "bishop", "high"),
                           ("person.john_antioch", C_EPH, "bishop", "high"), ("person.candidianus", C_EPH, "imperial_official", "high"),
                           ("person.paschasinus", C_CHAL, "legate", "high"), ("person.anatolius", C_CHAL, "bishop", "high"),
                           ("person.dioscorus", C_CHAL, "bishop", "high"), ("person.marcian", C_CHAL, "emperor", "high")]:
    E(_p, "participatesIn", _c, W_CHAL_ACTS if _c == C_CHAL else W_SOC, conf=_cf, attendee_role=_role)
E("person.theodosius_1", "participatesIn", C_CP1, W_SOZ, conf="medium", attendee_role="emperor", note="Convened the council; presence at sessions is not claimed.")

# Definition cites authorities and develops from them
for _w, _cf in [(W_CYR2, "high"), (W_CYR39, "high"), (W_TOME, "high")]:
    E(CRCHAL, "citesAuthority", _w, CRCHAL, conf=_cf, claimant=CRCHAL, tradition_scope="pre_division_patristic")
for _c in (CR325, CR381):
    E(CRCHAL, "citesAuthority", _c, CRCHAL, claimant=CRCHAL, tradition_scope="pre_division_patristic")
E(CRCHAL, "derivesFrom", W_CYR2, CRCHAL, claimant=CRCHAL, tradition_scope="pre_division_patristic")
E(CRCHAL, "derivesFrom", W_TOME, CRCHAL, claimant=CRCHAL, tradition_scope="pre_division_patristic")
E(CRCHAL, "derivesFrom", CR381, CRCHAL, claimant=CRCHAL, tradition_scope="pre_division_patristic")

# ---- who belongs to which tradition (joins communions and parties to tradition scope labels)
_BT = [("communion.catholic_church", "roman_catholic", W_COD), ("communion.church_of_rome", "roman_catholic", W_COD),
       ("communion.eastern_orthodox", "eastern_orthodox", W_NPNF), ("communion.church_of_constantinople", "eastern_orthodox", W_NPNF),
       ("communion.oriental_orthodox", "oriental_orthodox", DEC_ANBA_1989), ("communion.ethiopian_orthodox", "ethiopian_orthodox", DEC_ANBA_1989),
       ("communion.church_of_the_east", "church_of_the_east", W_SYNOD_E),
       ("party.chalcedonians", "eastern_orthodox", CRCHAL), ("party.chalcedonians", "roman_catholic", CRCHAL),
       ("party.miaphysites", "oriental_orthodox", W_SEVLET), ("party.east_syriac_dyophysites", "church_of_the_east", W_BABAI)]
for _s, _t, _ev in _BT:
    E(_s, "belongsToTradition", f"tradition.{_t}", _ev, valid_during=PER(451, NOW), claimant=f"tradition.{_t}", tradition_scope=_t,
      conf="high" if not _s.startswith("party.") else "medium")
# Round 2 (data 4): a membership of a church in the Oriental Orthodox family names a body, so it has a claimant (the family's own self-understanding) and is needs_review;
# the 1989 agreed statement is a joint text cited as the nearest recalled source, not as proof (its venue is not evidence).
E("communion.ethiopian_orthodox", "memberOf", "communion.oriental_orthodox", DEC_ANBA_1989, conf="medium", needs_review=True, claimant="communion.oriental_orthodox",
  note="Recalled: the Ethiopian Orthodox Church is one of the Oriental Orthodox churches. No held Oriental Orthodox text states the membership.")
E("communion.coptic_orthodox", "memberOf", "communion.oriental_orthodox", DEC_ANBA_1989, conf="medium", needs_review=True, claimant="communion.oriental_orthodox",
  note="Recalled: the Coptic Orthodox Church is one of the Oriental Orthodox churches. No held Oriental Orthodox text states the membership; the 1989 statement is a joint text and its Coptic venue is not evidence.")

# ---- stance of each tradition toward each council (B1, K: ecumenical counts)
_COUNCILS_EARLY = {"325": C_NICAEA, "381": C_CP1, "431": C_EPH, "451": C_CHAL, "553": C_CP2}
_YEAR = {C_NICAEA: 325, C_CP1: 381, C_EPH: 431, C_CHAL: 451, C_CP2: 553, C_CP3: 680, C_NIC2: 787}
_NOTE_AN = "The Anabaptist confessions do not rule on this council; recorded as not addressed, not inferred."
_ST = []  # (subject, tradition, council, predicate, reception_status, standing, conf, note, evidence)
for _c in (C_NICAEA, C_CP1, C_EPH, C_CHAL, C_CP2, C_CP3, C_NIC2):
    _ST.append(("communion.catholic_church", "roman_catholic", _c, "receives", "received", "ecumenical", "high", None, W_COD))
    _ST.append(("communion.eastern_orthodox", "eastern_orthodox", _c, "receives", "received", "ecumenical", "high", None, W_NPNF))
_OO_NOTE = ("Recalled, not checked in a held text: the Oriental Orthodox churches count the first three ecumenical councils. The cited 1990 agreed statement is a joint "
            "Eastern and Oriental Orthodox text, not an act of the Oriental Orthodox alone, and it does not date their reception (codex review section 5).")
for _c in (C_NICAEA, C_CP1, C_EPH):
    _ST.append(("communion.oriental_orthodox", "oriental_orthodox", _c, "receives", "received", "ecumenical", "medium", _OO_NOTE, DEC_CHRISTOLOGICAL_1990))
for _c in (C_CHAL, C_CP2):
    _ST.append(("communion.oriental_orthodox", "oriental_orthodox", _c, "rejects", None, "not_binding", "medium",
                ("Counts three ecumenical councils (Nicaea, Constantinople I, Ephesus). " if _c == C_CHAL else
                 "Not counted among the councils it receives; its anathemas are not treated as binding. ") + _OO_NOTE, DEC_CHRISTOLOGICAL_1990))
for _c in (C_NICAEA, C_CP1):
    _ST.append(("communion.church_of_the_east", "church_of_the_east", _c, "receives", "received", "ecumenical", "high", None, W_SYNOD_E))
for _c in (C_EPH, C_CHAL, C_CP2):
    _ST.append(("communion.church_of_the_east", "church_of_the_east", _c, "rejects", None, "not_binding", "medium",
                {C_EPH: "Rejects the condemnation of Nestorius.", C_CHAL: "Own stance: it was not represented at Chalcedon and does not take its position from the Oriental Orthodox.",
                 C_CP2: "Counts two ecumenical councils (Nicaea, Constantinople I)."}[_c], W_SYNOD_E))
for _c, _st in [(C_NICAEA, "received"), (C_CP1, "received"), (C_EPH, "received"), (C_CHAL, "received"), (C_CP2, "not_addressed")]:
    _na = "The confessions do not rule on this council; recorded as not addressed, not inferred."
    _ST.append(("tradition.lutheran", "lutheran", _c, "receives", _st, None, "high" if _c in (C_NICAEA, C_CP1) else ("medium" if _st == "received" else "low"),
                None if _st != "not_addressed" else _na, W_BOC))
    _ST.append(("tradition.reformed", "reformed", _c, "receives", _st, None, "high" if _c in (C_NICAEA, C_CP1) else ("medium" if _st == "received" else "low"),
                None if _st != "not_addressed" else _na, W_BELGIC))
    _ST.append(("tradition.anabaptist", "anabaptist", _c, "receives", "not_addressed", None, "low", _NOTE_AN, W_DORDRECHT))
for _s, _t, _c, _p, _rs, _sd, _cf, _n, _ev in _ST:
    kw = {}
    if _rs:
        kw["reception_status"] = _rs
    if _sd:
        kw["council_standing"] = _sd
    if _n:
        kw["note"] = _n
    if _t == "anabaptist" or _rs == "not_addressed" or _t == "oriental_orthodox":
        kw["needs_review"] = True
    E(_s, _p, _c, _ev, conf=_cf, valid_during=PER(_YEAR[_c], NOW), claimant=f"tradition.{_t}", tradition_scope=_t, **kw)
# Catholic reception of the later councils (21 in all)
_LATER = [("council.lateran_1", 1123), ("council.lateran_2", 1139), ("council.lateran_3", 1179), ("council.lateran_4", 1215), ("council.lyons_1", 1245),
          ("council.lyons_2", 1274), ("council.vienne", 1311), ("council.constance", 1414), ("council.florence", 1431), ("council.lateran_5", 1512),
          ("council.trent", 1545), ("council.vatican_1", 1869), ("council.vatican_2", 1962)]
for _c, _y in _LATER:
    E("communion.catholic_church", "receives", _c, W_COD, valid_during=PER(_y, NOW), reception_status="received", council_standing="ecumenical",
      **TR("roman_catholic"))
E("communion.catholic_church", "receives", C_CP4, W_COD, valid_during=PER(869, NOW), reception_status="received", council_standing="ecumenical", **TR("roman_catholic"),
  note="Counted as the eighth by the Catholic Church; the Eastern Orthodox Church does not count it.")
E("communion.eastern_orthodox", "rejects", C_CP4, W_NPNF, conf="medium", valid_during=PER(869, NOW), council_standing="not_binding", **TR("eastern_orthodox"),
  note="Not counted among the seven; some Orthodox accept a later council of 879-880 instead.")
E("tradition.reformed", "rejects", C_NIC2, W_HELV2, conf="medium", valid_during=PER(1566, NOW), **TR("reformed"), council_standing="not_binding", needs_review=True,
  note="Inferred from the Reformed confessions' rejection of images in worship; whether they name the council is not checked.")
E("communion.catholic_church", "receives", C_TOLEDO3, W_SIEC, conf="medium", valid_during=PER(589, NOW), reception_status="partially_received", council_standing="local_binding",
  **TR("roman_catholic"), note="A regional council of Visigothic Spain; accepted as a local synod.")


# ================================================================ SCHISMS: 451 and 1054
for _slug, _label, _a, _b in [("humbert", "Humbert of Silva Candida", 1000, 1061), ("cerularius", "Michael Cerularius", 1000, 1059),
                              ("leo_ohrid", "Leo of Ohrid", 1000, 1060), ("frederick_lotharingia", "Frederick of Lotharingia", 1000, 1058),
                              ("peter_amalfi", "Peter of Amalfi", 1000, 1060), ("paul_6", "Pope Paul VI", 1897, 1978),
                              ("athenagoras_1", "Patriarch Athenagoras I", 1886, 1972), ("leo_9", "Pope Leo IX", 1002, 1054),
                              ("gregory_nazianzus", "Gregory of Nazianzus", 329, 390), ("meletius", "Meletius of Antioch", 300, 381)]:
    PERSON(_slug, _label, nb=_a, na=_b)
E("person.meletius", "participatesIn", C_CP1, W_SOZ, conf="medium", attendee_role="president", note="Presided at the opening and died during the council.")
E("person.gregory_nazianzus", "participatesIn", C_CP1, W_SOZ, conf="medium", attendee_role="president", note="Presided after Meletius died, then resigned.")
THINK("runciman", "Steven Runciman")
THINK("chadwick", "Henry Chadwick")
W_RUNC = W("runciman_eastern_schism_1955", "S. Runciman, The Eastern Schism (1955)", "thinker.runciman", "extant_direct", nb=1955)
W_CHADW = W("chadwick_east_and_west_2003", "H. Chadwick, East and West: The Making of a Rift in the Church (2003)", "thinker.chadwick", "extant_direct", nb=2003)
DEC_HUMB = N("dec.bull_of_excommunication_1054", "Decree", "Bull of excommunication left on the altar of Hagia Sophia (16 July 1054)", decree_kind="excommunication",
             not_before=1054, not_after=1054)
DEC_KER = N("dec.synodal_sentence_constantinople_1054", "Decree", "Sentence of the synod of Constantinople against the legates (24 July 1054)", decree_kind="excommunication",
            not_before=1054, not_after=1054)
DEC_1965 = N("dec.joint_declaration_1965", "Decree", "Catholic-Orthodox Joint Declaration of Paul VI and Athenagoras I (7 December 1965)", decree_kind="joint_declaration",
             not_before=1965, not_after=1965)
E("person.humbert", "issues", DEC_HUMB, DEC_HUMB, note="Issued as legate of Rome; Leo IX had died on 19 April 1054, a point later Greek writers press.")
E("person.cerularius", "issues", DEC_KER, DEC_KER)
E("person.paul_6", "issues", DEC_1965, DEC_1965)
E("person.athenagoras_1", "issues", DEC_1965, DEC_1965)
E("person.humbert", "memberOf", "communion.church_of_rome", DEC_HUMB, claimant=DEC_HUMB)
E("person.frederick_lotharingia", "memberOf", "communion.church_of_rome", DEC_HUMB, claimant=DEC_HUMB)
E("person.peter_amalfi", "memberOf", "communion.church_of_rome", DEC_HUMB, claimant=DEC_HUMB)
E("person.cerularius", "memberOf", "communion.church_of_constantinople", DEC_KER, claimant=DEC_KER)
E("person.leo_ohrid", "memberOf", "communion.church_of_constantinople", DEC_KER, conf="medium", claimant=DEC_KER)
E("person.paul_6", "memberOf", "communion.church_of_rome", DEC_1965, claimant=DEC_1965)
E("person.athenagoras_1", "memberOf", "communion.church_of_constantinople", DEC_1965, claimant=DEC_1965)
E(DEC_HUMB, "condemns", "person.cerularius", DEC_HUMB, valid_during=PER(1054, 1965), condemnation_kind="excommunication", claimant=DEC_HUMB, tradition_scope="roman_catholic")
E(DEC_HUMB, "condemns", "person.leo_ohrid", DEC_HUMB, conf="medium", valid_during=PER(1054, 1965), condemnation_kind="excommunication", claimant=DEC_HUMB, tradition_scope="roman_catholic")
for _p in ("person.humbert", "person.frederick_lotharingia", "person.peter_amalfi"):
    E(DEC_KER, "condemns", _p, DEC_KER, valid_during=PER(1054, 1965), condemnation_kind="excommunication", claimant=DEC_KER, tradition_scope="eastern_orthodox")
E(DEC_1965, "revokes", DEC_HUMB, DEC_1965, claimant=DEC_1965, tradition_scope="roman_catholic",
  note="Removes the sentences from memory and consigns them to oblivion; it does not restore communion.")
E(DEC_1965, "revokes", DEC_KER, DEC_1965, claimant=DEC_1965, tradition_scope="eastern_orthodox",
  note="Removes the sentences from memory and consigns them to oblivion; it does not restore communion.")
E("communion.church_of_rome", "inCommunionWith", "communion.church_of_constantinople", W_RUNC, conf="medium", valid_during=PER(519, 1053), claimant=W_RUNC,
  note="Interruptions (Acacian 484-519, Photian 863-867) are not modelled; the date of the last common communion is itself disputed.")

# the 1054 schism
SCH1054 = N("schism.east_west_1054", "Schism", "East-West Schism (conventionally dated 1054)", not_before=1054, not_after=1204)
for _s, _w, _c, _sc in [("communion.church_of_rome", W_RUNC, "thinker.runciman", "academic_biblical_studies"),
                        ("communion.church_of_constantinople", W_RUNC, "thinker.runciman", "academic_biblical_studies")]:
    E(SCH1054, "separates", _s, _w, claimant=_c, tradition_scope=_sc)
E(SCH1054, "datedTo", PER(1054), DEC_HUMB, conf="medium", chronology="chronology.ce", claimant=DEC_HUMB, tradition_scope="roman_catholic",
  note="Conventional date: the mutual excommunications of July 1054.")
E(SCH1054, "datedTo", PER(1054, 1204), W_RUNC, conf="medium", chronology="chronology.ce", claimant="thinker.runciman", tradition_scope="academic_biblical_studies",
  note="Process claim: the break came about gradually and was sealed by the Fourth Crusade in 1204.")
E(SCH1054, "datedTo", PER(800, 1300), W_CHADW, conf="medium", chronology="chronology.ce", claimant="thinker.chadwick", tradition_scope="academic_biblical_studies",
  note="Process claim: a long estrangement; 1054 is a marker, not the cause.")
EV_1053 = N("event.cerularius_closes_latin_churches_1053", "Event", "Reported closing of the Latin churches in Constantinople by Cerularius (1053)", not_before=1053, not_after=1053)
EV_BULL = N("event.legates_deposit_bull_1054", "Event", "The papal legates deposit the bull on the altar of Hagia Sophia (16 July 1054)", not_before=1054, not_after=1054)
E(SCH1054, "occasionedBy", EV_1053, DEC_HUMB, conf="medium", **TR("roman_catholic"), note="Latin claim: the dispute began with Greek actions against Latin usage.")
E(SCH1054, "occasionedBy", EV_BULL, DEC_KER, conf="medium", **TR("eastern_orthodox"), note="Eastern claim: the legates' bull, issued after the pope's death, started the rupture.")
E(SCH1054, "occasionedBy", CTRV_FIL, W_CHADW, conf="medium", claimant="thinker.chadwick", tradition_scope="academic_biblical_studies",
  note="Historian's claim: the Filioque and the use of unleavened bread were symptoms of a longer estrangement.")

# the 451 schism
SCH451 = N("schism.chalcedonian_451", "Schism", "Division over Chalcedon (from 451)", not_before=451, not_after=700)
E(SCH451, "separates", "party.chalcedonians", W_FREND, claimant="thinker.frend", tradition_scope="academic_biblical_studies")
E(SCH451, "separates", "party.miaphysites", W_FREND, claimant="thinker.frend", tradition_scope="academic_biblical_studies")
E(SCH451, "separates", "communion.church_of_the_east", W_FREND, conf="low", claimant="thinker.frend", tradition_scope="academic_biblical_studies",
  note="The Church of the East was already apart after Ephesus; this edge records only that it stood outside both sides.")
E(SCH451, "occasionedBy", CTRV_CHR, W_CHAL_ACTS, **TR("eastern_orthodox"), note="Chalcedonian claim: the schism arose from refusal of the Definition's rejection of both Nestorius and Eutyches.")
E(SCH451, "occasionedBy", C_CHAL, W_SEVLET, conf="medium", **TR("oriental_orthodox"), note="Oriental Orthodox claim: the council deposed Dioscorus and adopted a two-nature formula against Cyril's formula.")
EV_ENFORCE = N("event.imperial_enforcement_of_chalcedon_6th_c", "Event", "Imperial enforcement of the Chalcedonian settlement (6th century)", not_before=500, not_after=600)
E(SCH451, "occasionedBy", EV_ENFORCE, W_FREND, conf="medium", claimant="thinker.frend", tradition_scope="academic_biblical_studies")
E(SCH451, "datedTo", PER(451), W_CHAL_ACTS, conf="medium", chronology="chronology.ce", **TR("eastern_orthodox"), note="Conventional date of the council that opened the dispute.")
E(SCH451, "datedTo", PER(451, 700), W_FREND, conf="medium", chronology="chronology.ce", claimant="thinker.frend", tradition_scope="academic_biblical_studies",
  note="Process claim: communion was broken in stages and finally in the 6th and 7th centuries.")

# who continues the apostolic church
for _s, _t, _w in [("communion.catholic_church", "roman_catholic", W_COD), ("communion.eastern_orthodox", "eastern_orthodox", W_NPNF),
                   ("communion.oriental_orthodox", "oriental_orthodox", DEC_CHRISTOLOGICAL_1990), ("communion.church_of_the_east", "church_of_the_east", DEC_COMMON_1994)]:
    E(_s, "continues", "group.apostolic_church", _w, conf="medium", valid_during=PER(33, NOW), claimant=f"tradition.{_t}", tradition_scope=_t,
      note="Self-understanding of the body; the other claims are kept beside it.")


# ================================================================ ORIGEN
PERSON("origen", "Origen", nb=185, na=254)
PERSON("rufinus", "Rufinus of Aquileia", nb=345, na=411)
PERSON("jerome", "Jerome", nb=347, na=420)
PERSON("justinian", "Justinian I", nb=482, na=565)
THINK("diekamp", "Franz Diekamp")
THINK("hefele", "Karl Josef von Hefele")
THINK("theodore_mopsuestia", "Theodore of Mopsuestia")
THINK("theodoret", "Theodoret of Cyrrhus")
W_HEFELE = W("hefele_conciliengeschichte", "C. J. Hefele, Conciliengeschichte (1855-1874)", "thinker.hefele", "extant_direct", nb=1855, na=1874)
W_DIEK = W("diekamp_origenistische_streitigkeiten_1899", "F. Diekamp, Die origenistischen Streitigkeiten im sechsten Jahrhundert (1899)", "thinker.diekamp", "extant_direct", nb=1899)
W_PA = W("origen_peri_archon", "Origen, On First Principles (Peri archon)", "person.origen", "extant_in_translation", nb=220, na=230,
         note="Complete only in Rufinus's Latin (c. 398); Greek survives in quotations, notably the Philocalia and Justinian's letter.")
E("person.rufinus", "translatorOf", W_PA, W_PA, note="Latin translation c. 398, which Jerome charged with softening Origen.")
W_J124 = W("jerome_letter_124_to_avitus", "Jerome, Letter 124 to Avitus", "person.jerome", "extant_direct", nb=409, na=410,
           note="Gives a hostile Latin rendering of passages from On First Principles.")
E(W_J124, "quotesWork", W_PA, W_J124, conf="high")
W_FLOR = W("justinian_excerpts_from_origen_543", "Excerpts from Origen compiled for Justinian's letter to Menas (543)", None, "extant_direct", nb=543,
           note="A florilegium of passages from On First Principles and other works, attached to the imperial edict.")
E(W_FLOR, "quotesWork", W_PA, W_FLOR)
DEC543 = N("dec.justinian_edict_against_origen_543", "Decree", "Justinian's edict against Origen, letter to Patriarch Menas (543)", decree_kind="edict", not_before=543, not_after=543)
E("person.justinian", "issues", DEC543, DEC543)
E(DEC543, "citesWork", W_FLOR, DEC543)
E(DEC543, "citesWork", W_PA, DEC543)
DEC553 = N("dec.constantinople_553_fourteen_anathemas", "Decree", "The fourteen anathemas of the Council of Constantinople (553)", decree_kind="anathema", not_before=553, not_after=553)
DEC15 = N("dec.origen_fifteen_anathemas", "Decree", "The fifteen anathemas against Origen", decree_kind="anathema", not_before=543, not_after=553)
E(C_CP2, "issues", DEC553, W_PRICE)
CTRV_ORI = N("controversy.origenist", "Controversy", "Origenist controversies (4th to 6th century)", not_before=394, not_after=553)
DP_PREEX = N("dp.pre_existence_of_souls", "DoctrinalPosition", "Souls exist before their bodies")
DP_APOK = N("dp.universal_restoration", "DoctrinalPosition", "All rational creatures are finally restored (apokatastasis)")
for _d in (DP_PREEX, DP_APOK):
    E(_d, "debatedIn", CTRV_ORI, W_PRICE, claimant="thinker.price", tradition_scope="academic_biblical_studies")
E("person.origen", "advocates", DP_PREEX, DEC543, attribution_basis="reported_by_opponent", valid_during=PER(200, 254), claimant="person.justinian", tradition_scope="pre_division_patristic",
  note="Attribution made three centuries later, from excerpts.")
E("person.origen", "advocates", DP_PREEX, W_J124, attribution_basis="reported_by_opponent", valid_during=PER(200, 254), claimant="person.jerome", tradition_scope="pre_division_patristic")
E("person.origen", "advocates", DP_APOK, DEC543, attribution_basis="later_attribution", valid_during=PER(200, 254), claimant="person.justinian", tradition_scope="pre_division_patristic",
  note="The 6th-century Origenist form of the doctrine is attributed back to Origen; Origen's own wording is exploratory.")
E("person.origen", "advocates", DP_APOK, W_PA, conf="low", attribution_basis="own_writing", valid_during=PER(220, 230), claimant="person.origen", tradition_scope="pre_division_patristic",
  note="Stated as inquiry in the Rufinus text; the Latin may soften the Greek.")
E(DEC543, "condemns", "person.origen", W_FLOR, valid_during=PER(543), condemnation_kind="anathema", claimant="person.justinian", tradition_scope="pre_division_patristic")
E(DEC543, "condemns", DP_PREEX, W_FLOR, valid_during=PER(543), condemnation_kind="anathema", claimant="person.justinian", tradition_scope="pre_division_patristic")
E(DEC543, "condemns", DP_APOK, W_FLOR, valid_during=PER(543), condemnation_kind="anathema", claimant="person.justinian", tradition_scope="pre_division_patristic")
E(C_CP2, "condemns", "person.origen", DEC553, conf="high", valid_during=PER(553), condemnation_kind="anathema", claimant=DEC553, tradition_scope="eastern_orthodox",
  note="Anathema 11 names Origen with Arius, Eunomius, Macedonius, Apollinarius, Nestorius and Eutyches.")
E(C_CP2, "condemns", "thinker.theodore_mopsuestia", DEC553, valid_during=PER(553), condemnation_kind="anathema", claimant=DEC553, tradition_scope="eastern_orthodox",
  note="Person and writings. One of the Three Chapters.")
W_THAGAINST = W("theodoret_writings_against_cyril", "Theodoret's writings against Cyril and Ephesus", "thinker.theodoret", "fragments_in_quotation", nb=430, na=435)
W_IBAS = W("ibas_letter_to_maris", "Letter of Ibas of Edessa to Maris", None, "extant_direct", nb=433, na=435)
E(C_CP2, "condemns", W_THAGAINST, DEC553, conf="high", valid_during=PER(553), condemnation_kind="book_condemnation", claimant=DEC553, tradition_scope="eastern_orthodox")
E(C_CP2, "condemns", W_IBAS, DEC553, conf="high", valid_during=PER(553), condemnation_kind="book_condemnation", claimant=DEC553, tradition_scope="eastern_orthodox",
  note="Chalcedon had accepted this letter in 451.")
# the fifteen anathemas: whose are they? (disputed)
E(C_HOME543, "issues", DEC15, W_HEFELE, conf="medium", claimant="thinker.hefele", tradition_scope="academic_biblical_studies", note="Claim (Hefele): the fifteen anathemas belong to the home synod of 543.", needs_review=True)
C_PRE553 = N("council.pre_council_gathering_553", "Council", "Gathering of bishops at Constantinople before the formal opening of the council of 553 (as claimed; not in the council's acts)",
             not_before=553, not_after=553,
             note="Named apart from the Council of Constantinople (553) because the claim is that these bishops acted before the council opened; whether this was a distinct body is part of the claim, not settled here.")
E(C_PRE553, "issues", DEC15, W_DIEK, conf="medium", claimant="thinker.diekamp", tradition_scope="academic_biblical_studies", note="Claim (Diekamp, 1899): the bishops gathered in 553 drew them up before the council formally opened; not in the council's acts.", needs_review=True)
E(C_PRE553, "issues", DEC15, W_PRICE, conf="low", claimant="thinker.price", tradition_scope="academic_biblical_studies", needs_review=True, note="Price follows Diekamp: the anathemas were drawn up by the bishops in 553 before the opening and are not in the council's acts.")
E(DEC15, "condemns", "person.origen", W_FLOR, valid_during=PER(543, 553), condemnation_kind="anathema", claimant=DEC15, tradition_scope="eastern_orthodox")
E("communion.eastern_orthodox", "receives", DEC553, W_NPNF, reception_status="received", valid_during=PER(553, NOW), **TR("eastern_orthodox"))
E("communion.catholic_church", "receives", DEC553, W_COD, reception_status="received", valid_during=PER(553, NOW), **TR("roman_catholic"))
W_EUSHE = W("eusebius_church_history", "Eusebius, Church History", "person.eusebius_caesarea", "extant_direct", nb=325, na=326)
E("person.origen", "datedTo", PER(253, 254), W_EUSHE, conf="medium", chronology="chronology.ce", claimant=W_EUSHE, tradition_scope="pre_division_patristic",
  note="Death about 254 (Church History 7.1 and later tradition).")
E("person.origen", "diedAt", "place.tyre", W_EUSHE, conf="low", note="Later tradition places death and burial at Tyre.")
W_ORIFLOR = W("origen_florilegium_philocalia", "Philocalia of Origen (excerpts compiled by Basil and Gregory of Nazianzus)", None, "extant_direct", nb=360, na=380)
E(W_ORIFLOR, "quotesWork", W_PA, W_ORIFLOR, conf="medium", needs_review=True)

# ================================================================ CODEX SINAITICUS
PERSON("tischendorf", "Constantin von Tischendorf", nb=1815, na=1874)
THINK("milne", "H. J. M. Milne")
THINK("skeat", "T. C. Skeat")
THINK("lake", "Kirsopp Lake")
for _s, _l in [("british_library", "British Library"), ("british_museum", "British Museum (library department)"), ("leipzig_ub", "Leipzig University Library"),
               ("nlr", "Russian National Library, St Petersburg (earlier the Imperial Public Library)"),
               ("russian_foreign_ministry", "Ministry of Foreign Affairs of the Russian Empire (St Petersburg)"), ("st_catherine", "St Catherine's Monastery, Sinai")]:
    N(f"repo.{_s}", "Repository", _l)
N("scriptorium.caesarea", "Scriptorium", "The library and scriptorium at Caesarea Maritima")
W_MS = W("milne_skeat_scribes_and_correctors_1938", "H. J. M. Milne and T. C. Skeat, Scribes and Correctors of the Codex Sinaiticus (1938)", "thinker.milne", "extant_direct", nb=1938)
E("thinker.skeat", "authorOf", W_MS, W_MS)
W_TISCH = W("tischendorf_die_sinaibibel_1871", "Tischendorf, Die Sinaibibel (1871)", "person.tischendorf", "extant_direct", nb=1871)
W_CSHIST = W("codex_sinaiticus_project_history", "Codex Sinaiticus Project, history of the codex (codexsinaiticus.org)", None, "extant_direct", nb=2009)
W_TECEIPT = W("receipt_of_1859", "The receipt of 1859 said by the monastery's side to record a loan", None, "extant_direct", nb=1859,
              note="Its existence and wording are asserted by one side; no copy is used here.")
MS = N("ms.codex_sinaiticus", "Manuscript", "Codex Sinaiticus", siglum="01 (GA); aleph (Tischendorf)", writing_material="parchment", book_format="codex",
       script_style="majuscule", writing_system="greek", manuscript_content="continuous_text", not_before=330, not_after=360)
LEAF = {}
for _slug, _label, _sm in [("london", "Codex Sinaiticus, London leaves", "British Library Add MS 43725"), ("leipzig", "Codex Sinaiticus, Leipzig leaves", "Leipzig University Library Cod. Gr. 1"),
                           ("st_petersburg", "Codex Sinaiticus, St Petersburg fragments", None), ("sinai", "Codex Sinaiticus, Sinai New Finds (1975)", None)]:
    props = {"shelfmark": _sm} if _sm else {}
    LEAF[_slug] = N(f"ms.codex_sinaiticus_{_slug}", "Manuscript", _label, writing_material="parchment", book_format="codex", writing_system="greek", **props)
    E(LEAF[_slug], "isComponentOf", MS, W_CSHIST)
# claims on place of production
E("scriptorium.caesarea", "partOf", "place.caesarea_maritima", W_MS, conf="high")
E(MS, "producedAt", "scriptorium.caesarea", W_MS, conf="medium", claimant="thinker.milne", tradition_scope="academic_biblical_studies",
  note="Milne and Skeat argued for Caesarea; the later Pamphilus colophon is part of their case.")
E(MS, "producedAt", "place.alexandria", W_TISCH, conf="low", claimant="person.tischendorf", tradition_scope="academic_biblical_studies", needs_review=True,
  note="Egypt or Alexandria was the older proposal; Tischendorf's own view is recorded here as reported.")
# scribes and correctors
for _s, _label in [("a", "Scribe A of Codex Sinaiticus"), ("b", "Scribe B of Codex Sinaiticus"), ("d", "Scribe D of Codex Sinaiticus")]:
    N(f"scribe.sinaiticus_{_s}", "Scribe", _label)
    E(MS, "copiedBy", f"scribe.sinaiticus_{_s}", W_MS, conf="high", witness_hand="first_hand")
N("scribe.sinaiticus_corrector_ca", "Scribe", "Corrector ca of Codex Sinaiticus (6th or 7th century)", note="Identified by Tischendorf and later by Milne and Skeat as working in a scriptorium at Caesarea.")
E(MS, "copiedBy", "scribe.sinaiticus_corrector_ca", W_MS, conf="medium", witness_hand="corrector")
MS_PAM = N("ms.pamphilus_exemplar", "Manuscript", "The ancient copy corrected by Pamphilus (lost)", writing_system="greek",
           note="Lost; known only from the colophons in Codex Sinaiticus.")
E(MS, "copiedFrom", MS_PAM, MS, conf="medium", claimant="thinker.milne", tradition_scope="academic_biblical_studies", witness_hand="corrector",
  note="Colophons at the end of Esdras and Esther say the corrector worked from a copy corrected by the martyr Pamphilus; recorded for the corrections, not the main text.")
# custody events in order
CE = {}
_ce_data = [("copied", "copied", "Copying of Codex Sinaiticus", 330, 360), ("corrected", "corrected", "Correction at Caesarea (6th or 7th century)", 500, 700),
            ("1844", "discovered", "1844: 43 leaves taken from St Catherine's to Leipzig", 1844, 1844), ("1859", "moved", "1859: Tischendorf removes the main body from St Catherine's (to Cairo, then St Petersburg); the terms are disputed", 1859, 1859),
            ("1862", "deposited", "1862: the codex is presented to Tsar Alexander II and held by the Ministry of Foreign Affairs", 1862, 1862),
            ("1869", "moved", "1869: the codex moves from the Ministry of Foreign Affairs to the Imperial Public Library; documents with the monastery are signed (their effect on title is disputed)", 1869, 1869), ("1933", "sold", "1933: Soviet government sells the St Petersburg leaves to the British Museum", 1933, 1933),
            ("1975", "discovered", "1975: further leaves found at St Catherine's", 1975, 1975), ("2009", "digitized", "2009: Codex Sinaiticus Project publishes the digital edition", 2009, 2009)]
_prev = None
for _k, _t, _l, _a, _b in _ce_data:
    CE[_k] = N(f"ce.sinaiticus_{_k}", "CustodyEvent", _l, custody_event_type=_t, not_before=_a, not_after=_b)
    E(CE[_k], "actsOn", MS, W_CSHIST)
    if _k in ("1844", "1975"):
        E(CE[_k], "locatedAt", "place.sinai", W_CSHIST)
    if _prev:
        E(_prev, "precedes", CE[_k], W_CSHIST)
    _prev = CE[_k]
E(CE["1844"], "transfersTo", "repo.leipzig_ub", W_TISCH, conf="high", claimant="person.tischendorf", tradition_scope="academic_biblical_studies")
E(CE["1859"], "transfersTo", "person.tischendorf", W_TISCH, conf="medium", claimant="person.tischendorf", tradition_scope="academic_biblical_studies",
  note="Tischendorf's account: he took the codex from the monastery to Cairo and then to St Petersburg to publish it. The 1859 removal went to Tischendorf, not to the Imperial Public Library, which received the codex only in 1869.")
E(CE["1859"], "transfersTo", "person.tischendorf", W_TECEIPT, conf="low", claimant="repo.st_catherine", tradition_scope="eastern_orthodox", needs_review=True,
  note="The monastery's account: the codex went to Tischendorf on loan, on a promise to return it. The monastery's own wording is not reproduced here.")
E(CE["1862"], "transfersTo", "repo.russian_foreign_ministry", W_CSHIST, conf="medium", needs_review=True, claimant=W_CSHIST,
  note="Recalled from the project history, not checked in a held copy: after the 1862 presentation to the Tsar the main body was held by the Ministry of Foreign Affairs until 1869. A presentation, a loan and a transfer of title are different acts and are not decided here.")
E(CE["1869"], "transfersTo", "repo.nlr", W_CSHIST, conf="medium", needs_review=True, claimant=W_CSHIST,
  note="Recalled from the project history, not checked in a held copy: in 1869 the codex was moved from the Ministry of Foreign Affairs to the Imperial Public Library (physical movement; title is a separate and disputed question).")
E(CE["1869"], "transfersTo", "repo.nlr", W_TISCH, conf="medium", claimant="person.tischendorf", tradition_scope="academic_biblical_studies",
  note="Tischendorf and the Russian state: the monastery gave the codex to the Tsar and received payment and honours.")
E(CE["1869"], "transfersTo", "repo.st_catherine", W_TECEIPT, conf="low", claimant="repo.st_catherine", tradition_scope="eastern_orthodox", needs_review=True,
  note="The monastery's account: the 1869 documents did not change the codex from a loan into a gift; the monastery treats ownership as unsettled.")
E(CE["1933"], "transfersTo", "repo.british_museum", W_CSHIST, conf="high", claimant="repo.british_museum", tradition_scope="academic_biblical_studies")
E(CE["1975"], "transfersTo", "repo.st_catherine", W_CSHIST, conf="high", claimant="repo.st_catherine", tradition_scope="eastern_orthodox")
# holders (time-indexed)
E(LEAF["london"], "keptAt", "repo.russian_foreign_ministry", W_CSHIST, conf="medium", valid_during=PER(1862, 1869), needs_review=True,
  note="Recalled from the project history, not checked in a held copy.")
E(LEAF["london"], "keptAt", "repo.nlr", W_CSHIST, valid_during=PER(1869, 1933))
E(LEAF["london"], "keptAt", "repo.british_museum", W_CSHIST, valid_during=PER(1933, 1972))
E(LEAF["london"], "keptAt", "repo.british_library", W_CSHIST, valid_during=PER(1973, NOW))
E(LEAF["leipzig"], "keptAt", "repo.leipzig_ub", W_CSHIST, valid_during=PER(1844, NOW))
E(LEAF["st_petersburg"], "keptAt", "repo.nlr", W_CSHIST, conf="medium", valid_during=PER(1869, NOW), needs_review=True,
  note="The main-body portion in St Petersburg from 1869. The fragments acquired in 1883 and the lot identified in 1911 are separate lots with their own nodes and events; the arrival date of each is not checked.")
# separate lots of fragments (codex review section 5): each its own object and event, never folded into the 1859 or 1869 transfers
LOT83 = N("ms.codex_sinaiticus_st_petersburg_lot_1883", "Manuscript", "Codex Sinaiticus, fragments acquired by the St Petersburg library in 1883 (lot recalled, not identified)",
          writing_material="parchment", book_format="codex", writing_system="greek")
LOT11 = N("ms.codex_sinaiticus_st_petersburg_lot_1911", "Manuscript", "Codex Sinaiticus, fragments identified in 1911 (lot recalled, not identified)",
          writing_material="parchment", book_format="codex", writing_system="greek")
CE_L83 = N("ce.sinaiticus_lot_1883", "CustodyEvent", "1883: a separate lot of fragments is acquired by the St Petersburg library", custody_event_type="acquired", not_before=1883, not_after=1883)
CE_L11 = N("ce.sinaiticus_lot_1911", "CustodyEvent", "1911: a separate lot of fragments is identified as part of the codex", custody_event_type="catalogued", not_before=1911, not_after=1911)
for _lot, _ce in [(LOT83, CE_L83), (LOT11, CE_L11)]:
    E(_lot, "isComponentOf", LEAF["st_petersburg"], W_CSHIST, conf="low", needs_review=True,
      note="Recalled from the codexsinaiticus.org history (the review of 2026-12), not checked in a held copy; which leaves belong to which lot is not recorded.")
    E(_ce, "actsOn", _lot, W_CSHIST, conf="low", needs_review=True)
E(LOT83, "keptAt", "repo.nlr", W_CSHIST, conf="low", needs_review=True, valid_during=PER(1883, NOW),
  note="Recalled, not checked: an acquisition separate from the 1859 removal and the 1869 transfer.")
E(MS, "keptAt", "repo.st_catherine", W_TISCH, conf="medium", valid_during=PER(1844, 1859), needs_review=True,
  note="Before 1859 the codex was at St Catherine's. The date it arrived there is unknown; the period given is the span of Tischendorf's visits.")
E(LEAF["sinai"], "keptAt", "repo.st_catherine", W_CSHIST, valid_during=PER(1975, NOW))
# facsimiles and images
FAC_LAKE = N("fac.lake_1911_new_testament", "Facsimile", "Lake, Codex Sinaiticus Petropolitanus: the New Testament (1911)", image_rights="public_domain", not_before=1911, not_after=1911,
             rights_holder="none (published 1911)")
FAC_DIG = N("fac.codexsinaiticus_org", "Facsimile", "Codex Sinaiticus Project digital edition (codexsinaiticus.org)", image_rights="unknown", rights_class="link_only", capture_date="2005-2009",
            rights_holder="Codex Sinaiticus Project partners")
FAC_TISCH = N("fac.tischendorf_1862", "Facsimile", "Tischendorf, Bibliorum Codex Sinaiticus Petropolitanus (1862)", image_rights="public_domain", not_before=1862, not_after=1862)
E("thinker.lake", "authorOf", FAC_LAKE, FAC_LAKE, note="Lake prepared the 1911 facsimile and wrote its introduction.")
E(FAC_LAKE, "depicts", LEAF["london"], W_CSHIST, conf="medium", note="The New Testament portion, now in London.")
E(FAC_TISCH, "depicts", LEAF["st_petersburg"], W_TISCH, conf="medium", needs_review=True, note="Published when the main body was in St Petersburg.")
for _k in LEAF:
    E(FAC_DIG, "depicts", LEAF[_k], W_CSHIST)
    N(f"img.cs_digital_{_k}", "ManuscriptImage", f"Digital canvas of the {_k} leaves", image_rights="unknown", rights_class="link_only", imaging_mode="visible_light", folio="representative leaf",
      capture_date="2005-2009", rights_holder="Codex Sinaiticus Project partners")
    E(f"img.cs_digital_{_k}", "depicts", LEAF[_k], W_CSHIST)
    E(f"img.cs_digital_{_k}", "isComponentOf", FAC_DIG, W_CSHIST)
N("img.lake_1911_plate", "ManuscriptImage", "Plate from Lake 1911 (a New Testament leaf)", image_rights="public_domain", imaging_mode="print_plate", folio="representative leaf")
E("img.lake_1911_plate", "depicts", LEAF["london"], W_CSHIST)
E("img.lake_1911_plate", "isComponentOf", FAC_LAKE, W_CSHIST)
E(FAC_DIG, "hostedBy", "repo.british_library", W_CSHIST, conf="medium", valid_during=PER(2009, NOW), note="Hosting institution for the digital edition's British Library partner; the project is a partnership. The British Library also keeps part of the codex itself (keptAt on the leaves), which is a separate fact.")


# ================================================================ SCRIPTURE ANCHORS
NT_BOOKS = [("Matt", "Matthew"), ("Mark", "Mark"), ("Luke", "Luke"), ("John", "John"), ("Acts", "Acts"), ("Rom", "Romans"), ("1Cor", "1 Corinthians"),
            ("2Cor", "2 Corinthians"), ("Gal", "Galatians"), ("Eph", "Ephesians"), ("Phil", "Philippians"), ("Col", "Colossians"), ("1Thess", "1 Thessalonians"),
            ("2Thess", "2 Thessalonians"), ("1Tim", "1 Timothy"), ("2Tim", "2 Timothy"), ("Titus", "Titus"), ("Phlm", "Philemon"), ("Heb", "Hebrews"),
            ("Jas", "James"), ("1Pet", "1 Peter"), ("2Pet", "2 Peter"), ("1John", "1 John"), ("2John", "2 John"), ("3John", "3 John"), ("Jude", "Jude"), ("Rev", "Revelation")]
for _o, _l in NT_BOOKS:
    N(f"book.{_o}", "Book", _l, osis_ref=_o)
for _o, _l in [("Gen", "Genesis"), ("Ps", "Psalms"), ("Isa", "Isaiah"), ("Esth", "Esther")]:
    N(f"book.{_o}", "Book", _l, osis_ref=_o)
N("verse.eng.1John.5.7", "Verse", "1 John 5:7 (English versification)", osis_ref="1John.5.7")
N("verse.eng.1John.5.8", "Verse", "1 John 5:8 (English versification)", osis_ref="1John.5.8")
E("verse.eng.1John.5.7", "liesWithin", "book.1John", W_CAL, am="structural_deterministic")
E("verse.eng.1John.5.8", "liesWithin", "book.1John", W_CAL, am="structural_deterministic")

# ================================================================ TEXT TYPES
TT_ALEX = N("tt.alexandrian", "TextType", "Alexandrian text type")
TT_WEST = N("tt.western", "TextType", "Western text type")
TT_BYZ = N("tt.byzantine", "TextType", "Byzantine text type")
TT_CAES = N("tt.caesarean", "TextType", "Caesarean text type", note="Widely abandoned as a distinct type; kept because older literature uses it.")
THINK("metzger", "Bruce M. Metzger")
THINK("streeter", "B. H. Streeter")
THINK("fee", "Gordon D. Fee")
W_METZ = W("metzger_text_of_the_new_testament", "B. M. Metzger and B. D. Ehrman, The Text of the New Testament (4th ed., 2005)", "thinker.metzger", "extant_direct", nb=1964, na=2005)
W_STREETER = W("streeter_the_four_gospels_1924", "B. H. Streeter, The Four Gospels (1924)", "thinker.streeter", "extant_direct", nb=1924)
W_FEE = W("fee_codex_sinaiticus_in_the_gospel_of_john_1968", "G. D. Fee, Codex Sinaiticus in the Gospel of John (1968)", "thinker.fee", "extant_direct", nb=1968)
MS_ALEX = N("ms.codex_alexandrinus", "Manuscript", "Codex Alexandrinus", siglum="02 (GA); A", writing_material="parchment", book_format="codex", script_style="majuscule",
            writing_system="greek", not_before=400, not_after=450)
MS_VAT = N("ms.codex_vaticanus", "Manuscript", "Codex Vaticanus", siglum="03 (GA); B", writing_material="parchment", book_format="codex", script_style="majuscule",
           writing_system="greek", not_before=325, not_after=350)
MS_BEZAE = N("ms.codex_bezae", "Manuscript", "Codex Bezae", siglum="05 (GA); D", writing_material="parchment", book_format="codex", script_style="majuscule",
             writing_system="greek", not_before=400, not_after=450)
MS_KOR = N("ms.codex_koridethi", "Manuscript", "Codex Koridethi", siglum="038 (GA); Theta", writing_material="parchment", book_format="codex", script_style="majuscule",
           writing_system="greek", not_before=800, not_after=899)
N("passage.John.1.1-8.38", "ScripturePassage", "John 1:1 to 8:38", osis_ref="John.1.1-John.8.38")
for _ms, _tt, _bk, _who, _w, _cf in [(MS_ALEX, TT_BYZ, "book.Matt", "thinker.metzger", W_METZ, "medium"), (MS_ALEX, TT_ALEX, "book.Acts", "thinker.metzger", W_METZ, "medium"),
                                    (MS_ALEX, TT_ALEX, "book.Rev", "thinker.metzger", W_METZ, "medium"), (MS, TT_ALEX, "book.Rom", "thinker.metzger", W_METZ, "medium"),
                                    (MS, TT_WEST, "passage.John.1.1-8.38", "thinker.fee", W_FEE, "medium"), (MS_VAT, TT_ALEX, "book.Rom", "thinker.metzger", W_METZ, "medium"),
                                    (MS_BEZAE, TT_WEST, "book.Acts", "thinker.metzger", W_METZ, "high"), (MS_KOR, TT_CAES, "book.Mark", "thinker.streeter", W_STREETER, "low")]:
    E(_ms, "belongsToTextType", _tt, _w, conf=_cf, valid_during=PER(1900, NOW), scope_ref=_bk, claimant=_who, tradition_scope="academic_biblical_studies")

# ================================================================ COMMA JOHANNEUM
THINK("dejonge", "Henk Jan de Jonge")
THINK("ehrman", "Bart D. Ehrman")
THINK("wallace", "Daniel B. Wallace")
THINK("parker", "D. C. Parker")
THINK("hills", "Edward F. Hills")
THINK("westcott_hort", "B. F. Westcott and F. J. A. Hort")
PERSON("erasmus", "Desiderius Erasmus", nb=1466, na=1536)
PERSON("stephanus", "Robert Estienne (Stephanus)", nb=1503, na=1559)
PERSON("beza", "Theodore Beza", nb=1519, na=1605)
W_DEJONGE = W("dejonge_erasmus_and_the_comma_johanneum_1980", "H. J. de Jonge, 'Erasmus and the Comma Johanneum' (1980)", "thinker.dejonge", "extant_direct", nb=1980)
W_ERANN = W("erasmus_annotationes_1522", "Erasmus, Annotations on the New Testament (1522 edition)", "person.erasmus", "extant_direct", nb=1522)
for _s, _l, _a, _b in [("erasmus_1516", "Erasmus, Novum Instrumentum (1516)", 1516, 1516), ("erasmus_1519", "Erasmus, second edition (1519)", 1519, 1519),
                       ("erasmus_1522", "Erasmus, third edition (1522)", 1522, 1522), ("stephanus_1550", "Stephanus, Editio Regia (1550)", 1550, 1550),
                       ("beza_1598", "Beza, fifth edition (1598)", 1598, 1598), ("na28", "Nestle-Aland, Novum Testamentum Graece, 28th edition (2012)", 2012, 2012)]:
    N(f"ed.{_s}", "CriticalEdition" if _s == "na28" else "Edition", _l, not_before=_a, not_after=_b, writing_system="greek")
N("tr.kjv_1611", "Translation", "King James Version (1611)", translation_approach="formal_equivalence", not_before=1611, not_after=1611)
N("tr.bishops_1568", "Translation", "Bishops' Bible (1568)", translation_approach="formal_equivalence", not_before=1568, not_after=1568)
for _s, _l, _gn, _a, _b, _sy in [("ga1", "Minuscule GA 1", "1", 1100, 1199, "greek"), ("ga2", "Minuscule GA 2", "2", 1100, 1199, "greek"),
                                ("ga2814", "Minuscule GA 2814 (the Reuchlin Revelation)", "2814", 1100, 1199, "greek"),
                                ("ga61", "Codex Montfortianus, minuscule GA 61", "61", 1500, 1520, "greek"),
                                ("ga629", "Minuscule GA 629", "629", 1300, 1399, "greek"), ("ga918", "Minuscule GA 918", "918", 1500, 1599, "greek")]:
    N(f"ms.{_s}", "Manuscript", _l, siglum=_gn, not_before=_a, not_after=_b, writing_system=_sy, script_style="minuscule", writing_material="paper" if _s in ("ga61", "ga918") else "parchment")
N("ms.codex_cavensis", "Manuscript", "Codex Cavensis (Latin Vulgate, Spain)", not_before=800, not_after=899, writing_system="latin", writing_material="parchment")
N("witness.priscillian_liber_apologeticus", "Witness", "Priscillian, Liber apologeticus (a patristic witness to the Latin form)", not_before=380, not_after=385, writing_system="latin")
VAR = N("var.1john_5_7_8", "TextualVariant", "1 John 5:7-8, the 'three heavenly witnesses'")
RS = N("reading.1john5_7_short", "Reading", "Short text: the Spirit, the water and the blood")
RL = N("reading.1john5_7_long", "Reading", "Long text with 'in heaven, the Father, the Word and the Holy Spirit; and these three are one'")
# Checked quotations (contract 1): each is a (held-copy evidence node, locator, quote[, markup rule]) triple, verified at the end of the build
# against the archive member named in _MEMBER_OF. Quotes are verse-bounded so no verse label or footnote sits inside a quotation.
_T7, _T8 = "ὅτι τρεῖς εἰσιν οἱ μαρτυροῦντες,", "τὸ πνεῦμα καὶ τὸ ὕδωρ καὶ τὸ αἷμα"
_TR7 = "Ὅτι τρεῖς εἰσὶν οἱ μαρτυροῦντες ἐν τῷ οὐρανῷ, ὁ πατήρ, ὁ λόγος, καὶ τὸ ἅγιον πνεῦμα· καὶ οὗτοι οἱ τρεῖς ἕν εἰσι."
_TR8 = "Καὶ τρεῖς εἰσὶν οἱ μαρτυροῦντες ἐν τῇ γῇ, τὸ πνεῦμα, καὶ τὸ ὕδωρ, καὶ τὸ αἷμα"
_V7 = "Quoniam tres sunt, qui testimonium dant in cælo: Pater, Verbum, et Spiritus Sanctus: et hi tres unum sunt."
E(VAR, "affects", "verse.eng.1John.5.7", [ED_TISCH8, ED_TRB], locator="1 John 5:7", evidence_checked=True,
  cq=[(ED_TISCH8, "1 John 5:7", _T7), (ED_TRB, "1 John 5:7", _TR7)])
E(VAR, "affects", "verse.eng.1John.5.8", [ED_TISCH8, ED_TRB], locator="1 John 5:8", evidence_checked=True,
  cq=[(ED_TISCH8, "1 John 5:8", _T8), (ED_TRB, "1 John 5:8", _TR8)])
E(VAR, "hasReading", RS, ED_TISCH8,
  locator="1 John 5:7-8", evidence_checked=True, cq=[(ED_TISCH8, "1 John 5:7", _T7), (ED_TISCH8, "1 John 5:8", _T8)],
  note="Read in the stored copy of Tischendorf 8: verse 7 reads 'ὅτι τρεῖς εἰσιν οἱ μαρτυροῦντες,' and verse 8 begins 'τὸ πνεῦμα καὶ τὸ ὕδωρ καὶ τὸ αἷμα'.")
E(VAR, "hasReading", RL, ED_CLEM,
  locator="1 John 5:7", evidence_checked=True, cq=[(ED_CLEM, "1 John 5:7", _V7)], note="Read in the stored copy of the Clementine Vulgate.")
for _m in (MS, MS_VAT, MS_ALEX):
    E(_m, "attests", RS, W_METZ)
for _m, _cf in [("ms.ga629", "high"), ("ms.ga61", "high"), ("ms.ga918", "high"), ("ms.codex_cavensis", "medium"), ("witness.priscillian_liber_apologeticus", "medium")]:
    E(_m, "attests", RL, W_METZ, conf=_cf)
# editions and translation
for _e, _r, _cf in [("ed.erasmus_1516", RS, "high"), ("ed.erasmus_1519", RS, "high"), ("ed.erasmus_1522", RL, "high"), ("ed.stephanus_1550", RL, "high"),
                    ("ed.beza_1598", RL, "high"), ("ed.na28", RS, "high"), ("tr.kjv_1611", RL, "high")]:
    E(_e, "prefersReading", _r, _e, conf=_cf, claimant=_e, tradition_scope={"ed.beza_1598": "reformed", "tr.kjv_1611": "anglican"}.get(_e, "academic_biblical_studies"),
      note="Records what the edition prints; not a verdict.")
E("ed.erasmus_1516", "basedOnWitness", "ms.ga1", W_METZ, conf="high")
E("ed.erasmus_1516", "basedOnWitness", "ms.ga2", W_METZ, conf="high")
E("ed.erasmus_1516", "basedOnWitness", "ms.ga2814", W_METZ, conf="high", note="The only Greek manuscript Erasmus had for most of Revelation; its last verses he back-translated from the Vulgate.")
E("ed.erasmus_1519", "basedOnWitness", "ed.erasmus_1516", W_METZ, conf="high")
E("ed.erasmus_1522", "basedOnWitness", "ed.erasmus_1519", W_METZ, conf="high")
E("ed.erasmus_1522", "basedOnWitness", "ms.ga61", W_ERANN, conf="low", needs_review=True,
  note="Whether the Montfort manuscript was the source of the added words is itself the question of the 'promise' story.")
E("ed.stephanus_1550", "basedOnWitness", "ed.erasmus_1522", W_METZ, conf="medium")
E("ed.stephanus_1550", "basedOnWitness", MS_BEZAE, W_METZ, conf="medium", note="Collated in the margins; rarely followed.")
E("ed.beza_1598", "basedOnWitness", "ed.stephanus_1550", W_METZ, conf="high")
E("tr.kjv_1611", "translatedFrom", "ed.beza_1598", W_METZ, conf="high")
E("tr.kjv_1611", "translatedFrom", "ed.stephanus_1550", W_METZ, conf="high")
W_KJVRULES = W("kjv_translators_rules_1604", "Rules for the translators of the King James Version (1604)", None, "extant_direct", nb=1604)
E("tr.kjv_1611", "revisionOf", "tr.bishops_1568", W_KJVRULES, conf="high", claimant=W_KJVRULES, tradition_scope="anglican",
  note="Rule 1 names the Bishops' Bible as the base text to be altered as little as the original allows.")
# the added words: two separate claims
TH_PROM = N("thesis.erasmus_added_the_comma_on_a_promise", "Thesis", "Erasmus added the words in 1522 because he had promised to if a Greek manuscript showed them")
TH_NOPROM = N("thesis.no_promise_is_documented", "Thesis", "No promise by Erasmus is documented, and the addition has other causes")
TH_OWN = N("thesis.erasmus_added_the_comma_to_avoid_accusation", "Thesis", "Erasmus inserted the words from a British codex so that no one could accuse him")
E(TH_PROM, "hasSubject", "ed.erasmus_1522", W_METZ, conf="medium")
E(TH_NOPROM, "hasSubject", "ed.erasmus_1522", W_DEJONGE)
E(TH_OWN, "hasSubject", "ed.erasmus_1522", W_ERANN, conf="medium")
E("thinker.metzger", "advocates", TH_PROM, W_METZ, conf="medium", attribution_basis="later_attribution", valid_during=PER(1964, 1992), claimant="thinker.metzger", tradition_scope="academic_biblical_studies",
  needs_review=True, note="The promise story is retold in the later handbook tradition (Metzger, earlier editions); Erasmus himself does not state a promise (de Jonge). Later editions record de Jonge's correction; the cited 2005 edition is not the place of the uncorrected story (recalled, unverified).")
E("person.erasmus", "advocates", TH_OWN, W_ERANN, conf="medium", attribution_basis="own_writing", valid_during=PER(1522), claimant="person.erasmus", tradition_scope="roman_catholic",
  needs_review=True, locator="Annotations on 1 John 5:7 (1522)", note="Erasmus's own stated reason in the 1522 Annotations, as recalled; the Latin wording is not reproduced.")
E("thinker.dejonge", "advocates", TH_NOPROM, W_DEJONGE, attribution_basis="own_writing", valid_during=PER(1980), claimant="thinker.dejonge", tradition_scope="academic_biblical_studies")
# arguments that rest on the longer reading
DEC_L4 = N("dec.lateran_4_constitution_2_against_joachim", "Decree", "Fourth Lateran Council, constitution 2, on the error of Abbot Joachim (1215)", decree_kind="dogmatic_definition",
           not_before=1215, not_after=1215)
E("council.lateran_4", "issues", DEC_L4, DEC_L4)
ARG_COMMA = N("arg.trinity_from_the_three_heavenly_witnesses", "Argument", "The Trinity is shown by 1 John 5:7: three in heaven, and these three are one")
E(DEC_L4, "advocates", ARG_COMMA, DEC_L4, conf="medium", attribution_basis="conciliar_record", valid_during=PER(1215), claimant=DEC_L4, tradition_scope="roman_catholic",
  note="The constitution quotes the verse against Joachim's reading of Peter Lombard.", needs_review=True)
E(ARG_COMMA, "dependsOnReading", RL, DEC_L4, claimant=DEC_L4, tradition_scope="roman_catholic", has_independent_support=True,
  note="The Trinity also rests on Matthew 28:19 and many other texts; only this proof depends on the longer reading.")
E(ARG_COMMA, "citesAuthority", "verse.eng.1John.5.7", DEC_L4, claimant=DEC_L4, tradition_scope="roman_catholic")


# ================================================================ CANON LISTS
for _s, _l in [("tobit", "Tobit"), ("judith", "Judith"), ("wisdom", "Wisdom of Solomon"), ("sirach", "Sirach"), ("baruch", "Baruch"),
               ("1macc", "1 Maccabees"), ("2macc", "2 Maccabees"), ("1enoch", "1 Enoch"), ("jubilees", "Jubilees"), ("didache", "Didache"),
               ("shepherd", "Shepherd of Hermas"), ("apoc_peter", "Apocalypse of Peter"), ("laodiceans", "Letter to the Laodiceans (the forged letter named in the Muratorian list)"),
               ("alexandrians", "Letter to the Alexandrians (the forged letter named in the Muratorian list)")]:
    N(f"work.{_s}", "Work", _l, note="Outside the 66-book canon of the core Book class; a Work node so that no list's verdict is built in.")
CL_MUR = N("canon.muratorian", "CanonList", "Muratorian Fragment (canon list)", not_before=170, not_after=400, original_language="latin",
           note="Author and place unknown; the fragment is damaged at the start.", writing_system="latin")
CL_ATH = N("canon.athanasius_festal_letter_39", "CanonList", "Athanasius, Festal Letter 39 (367)", not_before=367, not_after=367)
CL_TRENT = N("canon.trent_session_4", "CanonList", "Council of Trent, session 4 decree on the canonical Scriptures (1546)", decree_kind="canon", not_before=1546, not_after=1546)
CL_WCF = N("canon.westminster_confession_1", "CanonList", "Westminster Confession of Faith, chapter 1 (1646)", not_before=1646, not_after=1647)
CL_ETH = N("canon.ethiopian_orthodox", "CanonList", "Canon of the Ethiopian Orthodox Tewahedo Church", list_completeness="enumeration_disputed",
           note="The exact enumeration of the broader canon (commonly given as 81 books) is not given here; sources differ.")
E("person.athanasius", "issues", CL_ATH, CL_ATH)
E("council.trent", "issues", CL_TRENT, CL_TRENT)
E("council.westminster_assembly", "issues", CL_WCF, CL_WCF)
E("communion.ethiopian_orthodox", "issues", CL_ETH, CL_ETH, conf="medium", claimant=CL_ETH)
E(CL_ATH, "datedTo", PER(367), CL_ATH, chronology="chronology.ce", claimant=CL_ATH, tradition_scope="pre_division_patristic")
E(CL_TRENT, "datedTo", PER(1546), CL_TRENT, chronology="chronology.ce", claimant=CL_TRENT, tradition_scope="roman_catholic")
E(CL_WCF, "datedTo", PER(1646, 1647), CL_WCF, chronology="chronology.ce", claimant=CL_WCF, tradition_scope="reformed", conf="medium")
THINK("sundberg", "Albert C. Sundberg")
THINK("hahneman", "Geoffrey Mark Hahneman")
W_SUND = W("sundberg_canon_muratori_1973", "A. C. Sundberg, 'Canon Muratori: A Fourth-Century List' (1973)", "thinker.sundberg", "extant_direct", nb=1973)
W_HAHN = W("hahneman_muratorian_fragment_1992", "G. M. Hahneman, The Muratorian Fragment and the Development of the Canon (1992)", "thinker.hahneman", "extant_direct", nb=1992)
W_METZCAN = W("metzger_canon_of_the_new_testament_1987", "B. M. Metzger, The Canon of the New Testament (1987)", "thinker.metzger", "extant_direct", nb=1987)
E(CL_MUR, "datedTo", PER(170, 200), W_METZCAN, conf="medium", chronology="chronology.ce", **SC("thinker.metzger"), note="Late second century, Rome: the older view.")
E(CL_MUR, "datedTo", PER(300, 400), W_SUND, conf="medium", chronology="chronology.ce", **SC("thinker.sundberg"), note="Fourth century, probably in the East.")
E(CL_MUR, "datedTo", PER(300, 400), W_HAHN, conf="medium", chronology="chronology.ce", **SC("thinker.hahneman"))
for _cl, _t, _cf in [(CL_MUR, "latin_western", "low"), (CL_ATH, "pre_division_patristic", "high"), (CL_TRENT, "roman_catholic", "high"), (CL_WCF, "reformed", "high"),
                     (CL_ETH, "ethiopian_orthodox", "high")]:
    E(_cl, "belongsToTradition", f"tradition.{_t}", _cl, conf=_cf, valid_during=PER(100, NOW) if _cl == CL_MUR else PER(nodes[_cl].get("not_before", 500), NOW),
      claimant=f"tradition.{_t}", tradition_scope=_t)
_NT = [b for b, _ in NT_BOOKS]
_MUR_ACC = ["Luke", "John", "Acts", "Rom", "1Cor", "2Cor", "Gal", "Eph", "Phil", "Col", "1Thess", "2Thess", "1Tim", "2Tim", "Titus", "Phlm", "Jude", "1John", "2John", "Rev"]
_MUR_NOT = ["Heb", "Jas", "1Pet", "2Pet"]
def LB(cl, book, status, cf="high", **kw):
    E(cl, "listsBook", book if book.startswith(("work.", "book.")) else f"book.{book}", cl, conf=cf, canon_status_in_list=status, **kw)
for _b in _MUR_ACC:
    LB(CL_MUR, _b, "accepted", "medium" if _b in ("1John", "2John") else "high")
for _b in _MUR_NOT:
    LB(CL_MUR, _b, "not_mentioned", "medium")
LB(CL_MUR, "work.wisdom", "accepted", "high", note="Named as written by friends of Solomon in his honour.")
LB(CL_MUR, "work.apoc_peter", "disputed", "high", note="Accepted, with the note that some do not want it read in church.")
LB(CL_MUR, "work.shepherd", "accepted_secondary", "high", note="Allowed for private reading, not for public reading in church.")
LB(CL_MUR, "work.laodiceans", "rejected", "high")
LB(CL_MUR, "work.alexandrians", "rejected", "high")
for _b in _NT:
    LB(CL_ATH, _b, "accepted")
for _b in ("Gen", "Ps", "Isa"):
    LB(CL_ATH, _b, "accepted")
LB(CL_ATH, "work.baruch", "accepted", "medium", note="Listed with Jeremiah.")
for _b in ("book.Esth", "work.wisdom", "work.sirach", "work.judith", "work.tobit", "work.didache", "work.shepherd"):
    LB(CL_ATH, _b, "accepted_secondary", "high", note="Named as not canonised but appointed to be read by those joining the church.")
for _b in ("work.1macc", "work.2macc"):
    LB(CL_ATH, _b, "not_mentioned", "medium")
for _b in _NT:
    LB(CL_TRENT, _b, "accepted")
for _b in ("Gen", "Ps", "Isa", "Esth"):
    LB(CL_TRENT, _b, "accepted")
for _b in ("work.tobit", "work.judith", "work.wisdom", "work.sirach", "work.baruch", "work.1macc", "work.2macc"):
    LB(CL_TRENT, _b, "accepted")
for _b in ("work.1enoch", "work.jubilees"):
    LB(CL_TRENT, _b, "not_mentioned", "medium")
    LB(CL_WCF, _b, "not_mentioned", "medium")
for _b in _NT:
    LB(CL_WCF, _b, "accepted")
for _b in ("Gen", "Ps", "Isa", "Esth"):
    LB(CL_WCF, _b, "accepted")
for _b in ("work.tobit", "work.judith", "work.wisdom", "work.sirach", "work.baruch", "work.1macc", "work.2macc"):
    LB(CL_WCF, _b, "rejected", "medium", note="Named only as 'the books commonly called Apocrypha'; the confession does not list them.")
LB(CL_ETH, "work.1enoch", "accepted", "high")
LB(CL_ETH, "work.jubilees", "accepted", "high")
# stated totals (only where the list itself states or enumerates a total)
nodes[CL_WCF]["stated_book_count"] = 66
nodes[CL_WCF]["count_scope"] = "computed_from_enumeration_not_a_stated_total"
nodes[CL_WCF]["note"] = "Chapter 1 names each book; 66 is the count of the names, not a figure the confession states."
nodes[CL_ATH]["stated_book_count"] = 22
nodes[CL_ATH]["count_scope"] = "old_testament_grouping_only_not_a_canon_total"
nodes[CL_ATH]["note"] = ("Festal Letter 39 section 4 gives 22 as the number of the Old Testament books in its grouping and lists the 27 of the New separately; 22 is not a canon total "
                         "and must not be returned as one. Recalled from the printed text, not checked in a held copy.")

# ================================================================ RELIABILITY OF THE NEW TESTAMENT TEXT; P52; TR
TH_REL = N("thesis.nt_text_reliably_transmitted", "Thesis", "The New Testament text has been transmitted reliably enough that the original wording can be recovered")
W_EHRMAN = W("ehrman_orthodox_corruption_1993", "B. D. Ehrman, The Orthodox Corruption of Scripture (1993)", "thinker.ehrman", "extant_direct", nb=1993)
ARGS_SUP = [("arg.number_and_age_of_witnesses", "Argument", "The New Testament has far more, and earlier, witnesses than other ancient texts", "thinker.wallace", W_METZ),
            ("arg.patristic_citation", "Argument", "The fathers quote the text so widely that most of it could be rebuilt from their citations", "thinker.metzger", W_METZ),
            ("arg.most_variants_are_trivial", "Argument", "Most variants are spelling and word order and affect no teaching", "thinker.westcott_hort", W_METZ)]
ARGS_CH = [("arg.earliest_period_least_controlled", "Argument", "Copying in the first two centuries was the least controlled, and its changes are the least visible", "thinker.ehrman", W_METZ),
           ("arg.theologically_motivated_changes", "Argument", "Some scribes altered the text for doctrinal reasons", "thinker.ehrman", W_METZ),
           ("arg.most_witnesses_are_late", "Argument", "The great majority of the witnesses are medieval and tell little about the earliest text", "thinker.parker", W_METZ)]
for _id, _c, _l, _who, _w in ARGS_SUP + ARGS_CH:
    N(_id, _c, _l)
    if _who == "thinker.ehrman":
        E(_who, "advocates", _id, W_EHRMAN, conf="medium", attribution_basis="own_writing", valid_during=PER(1993), claimant=_who, tradition_scope="academic_biblical_studies",
          note="Position as stated by the scholar named; the wording is the graph's summary.")
    else:
        E(_who, "advocates", _id, _w, conf="medium", attribution_basis="later_attribution", valid_during=PER(1964, 2005), claimant=_who, tradition_scope="academic_biblical_studies",
          needs_review=True, note="Position as reported in Metzger's handbook; the wording is the graph's summary, and the scholar's own work is not cited.")
for _id, *_r in ARGS_SUP:
    E(_id, "supportsThesis", TH_REL, W_METZ, conf="medium", argument_strength="moderate", claimant="thinker.metzger", tradition_scope="academic_biblical_studies")
for _id, *_r in ARGS_CH:
    E(_id, "challengesThesis", TH_REL, W_METZ, conf="medium", argument_strength="moderate", claimant="thinker.ehrman", tradition_scope="academic_biblical_studies")
MS_P52 = N("ms.p52", "Manuscript", "Papyrus 52 (Rylands Greek Papyrus 457)", siglum="P52", writing_material="papyrus", book_format="codex", writing_system="greek", not_before=100, not_after=225)
MS_P75 = N("ms.p75", "Manuscript", "Papyrus 75", siglum="P75", writing_material="papyrus", book_format="codex", writing_system="greek", not_before=175, not_after=225)
THINK("roberts", "C. H. Roberts")
THINK("nongbri", "Brent Nongbri")
W_ROBERTS = W("roberts_an_unpublished_fragment_1935", "C. H. Roberts, An Unpublished Fragment of the Fourth Gospel (1935)", "thinker.roberts", "extant_direct", nb=1935)
W_NONGBRI = W("nongbri_use_and_abuse_of_p52_2005", "B. Nongbri, 'The Use and Abuse of P52' (2005)", "thinker.nongbri", "extant_direct", nb=2005)
E(MS_P52, "datedTo", PER(100, 150), W_ROBERTS, conf="medium", chronology="chronology.ce", **SC("thinker.roberts"), note="First half of the second century.")
E(MS_P52, "datedTo", PER(125, 225), W_NONGBRI, conf="medium", chronology="chronology.ce", **SC("thinker.nongbri"), note="Comparison hands allow a wider range, to about 200.")
for _id, _m in [("arg.number_and_age_of_witnesses", MS_P52), ("arg.number_and_age_of_witnesses", MS_P75), ("arg.number_and_age_of_witnesses", MS), ("arg.number_and_age_of_witnesses", MS_VAT),
                ("arg.patristic_citation", W_AORA), ("arg.most_variants_are_trivial", VAR),
                ("arg.earliest_period_least_controlled", MS_P75), ("arg.theologically_motivated_changes", W_EHRMAN), ("arg.theologically_motivated_changes", VAR),
                ("arg.most_witnesses_are_late", MS_P52), ("arg.most_witnesses_are_late", "ms.ga629")]:
    E(_id, "citesEvidence", _m, W_METZ, conf="medium", claimant=("thinker.ehrman" if _id in [a[0] for a in ARGS_CH] else "thinker.metzger"), tradition_scope="academic_biblical_studies")
# counters both ways
for _s, _o, _c in [("arg.most_variants_are_trivial", "arg.theologically_motivated_changes", "thinker.westcott_hort"),
                   ("arg.theologically_motivated_changes", "arg.most_variants_are_trivial", "thinker.ehrman"),
                   ("arg.number_and_age_of_witnesses", "arg.most_witnesses_are_late", "thinker.wallace"),
                   ("arg.most_witnesses_are_late", "arg.number_and_age_of_witnesses", "thinker.parker"),
                   ("arg.patristic_citation", "arg.earliest_period_least_controlled", "thinker.metzger"),
                   ("arg.earliest_period_least_controlled", "arg.patristic_citation", "thinker.ehrman")]:
    E(_s, "counters", _o, W_METZ, conf="medium", claimant=_c, tradition_scope="academic_biblical_studies")
# Textus Receptus as the preserved text
TH_TR = N("thesis.textus_receptus_is_the_preserved_text", "Thesis", "The Textus Receptus is the providentially preserved text of the New Testament")
ARG_TRSUP = N("arg.providential_preservation", "Argument", "God's providence has kept the Scriptures pure in all ages, and the church received the Textus Receptus")
ARG_TRCH = N("arg.tr_rests_on_few_late_manuscripts", "Argument", "The Textus Receptus rests on a handful of late manuscripts and was edited by humanists")
W_WCF = W("westminster_confession_of_faith_1646", "Westminster Confession of Faith (1646)", None, "extant_direct", nb=1646, na=1647)
W_HILLS = W("hills_king_james_version_defended_1956", "E. F. Hills, The King James Version Defended (1956)", "thinker.hills", "extant_direct", nb=1956)
E(ARG_TRSUP, "citesAuthority", W_WCF, W_HILLS, conf="medium", claimant="thinker.hills", needs_review=True,
  note="The argument appeals to the Westminster Confession (chapter 1) on the providential preservation of the Scriptures; a confession cannot advocate an argument written three centuries later.")
E("thinker.hills", "advocates", ARG_TRSUP, W_HILLS, attribution_basis="own_writing", valid_during=PER(1956, 1981), claimant="thinker.hills")
E("thinker.metzger", "advocates", ARG_TRCH, W_METZ, attribution_basis="own_writing", valid_during=PER(1964, 2005), claimant="thinker.metzger", tradition_scope="academic_biblical_studies")
E(ARG_TRSUP, "supportsThesis", TH_TR, W_HILLS, conf="medium", argument_strength="contested", claimant="thinker.hills")
E(ARG_TRCH, "challengesThesis", TH_TR, W_METZ, conf="medium", argument_strength="strong", claimant="thinker.metzger", tradition_scope="academic_biblical_studies")
E(ARG_TRCH, "counters", ARG_TRSUP, W_METZ, conf="medium", claimant="thinker.metzger", tradition_scope="academic_biblical_studies")
E(ARG_TRSUP, "counters", ARG_TRCH, W_HILLS, conf="medium", claimant="thinker.hills")
E(ARG_TRCH, "citesEvidence", "ed.erasmus_1516", W_METZ, conf="medium", claimant="thinker.metzger", tradition_scope="academic_biblical_studies")
E(ARG_TRSUP, "citesEvidence", "ed.beza_1598", W_HILLS, conf="medium", claimant="thinker.hills")

# ================================================================ WHO PRESERVES ARIUS'S WORDS (transmission of non-biblical works)
W_THEODORET_HE = W("theodoret_church_history", "Theodoret, Church History", "thinker.theodoret", "extant_direct", nb=449, na=450)
E(W_ASYN, "quotesWork", W_THAL, W_ASYN, conf="high")
E(W_AORA, "quotesWork", W_THAL, W_AORA, conf="high", locator="Orations 1.5-6")
E(W_ASYN, "quotesWork", W_ALEX, W_ASYN, conf="high", locator="De Synodis 16")
E(W_EPIPH, "quotesWork", W_ALEX, W_EPIPH, conf="high", locator="Panarion 69.7")
E(W_THEODORET_HE, "quotesWork", W_AEUS, W_THEODORET_HE, conf="high", locator="Church History 1.5")
E(W_THEODORET_HE, "quotesWork", W_EUSNIC, W_THEODORET_HE, conf="high", locator="Church History 1.6")
for _slug, _label, _w in [("athanasius_orations", "Manuscript tradition of Athanasius, Orations against the Arians", W_AORA),
                          ("athanasius_de_synodis", "Manuscript tradition of Athanasius, De Synodis", W_ASYN),
                          ("epiphanius_panarion", "Manuscript tradition of Epiphanius, Panarion", W_EPIPH),
                          ("theodoret_church_history", "Manuscript tradition of Theodoret, Church History", W_THEODORET_HE)]:
    N(f"witness.{_slug}", "Witness", _label, writing_system="greek", note="Collective node for the medieval manuscripts of the work; no single shelfmark is given.")
    E(f"witness.{_slug}", "transmitsWork", _w, _w, conf="high")

# ================================================================ VULGATE (CUQ25)
N("tr.vulgate", "Translation", "Vulgate (Jerome, 382 to 405)", translation_approach="mediating", not_before=382, not_after=405)
N("tr.vetus_latina", "Translation", "Old Latin (Vetus Latina) Gospels", translation_approach="formal_equivalence", not_before=150, not_after=350)
N("witness.hebrew_text_known_to_jerome", "Witness", "The Hebrew Scriptures as Jerome knew them (late 4th century)", writing_system="hebrew_square")
N("witness.hexaplaric_septuagint", "Witness", "The Hexaplaric Septuagint text used for the Gallican Psalter", writing_system="greek")
W_JPREF = W("jerome_preface_to_the_gospels", "Jerome, Preface to the Gospels (to Damasus)", "person.jerome", "extant_direct", nb=383, na=384)
W_JGALL = W("jerome_prologus_galeatus", "Jerome, Prologus galeatus (preface to Samuel and Kings)", "person.jerome", "extant_direct", nb=391, na=392)
W_METZV = W("metzger_early_versions_1977", "B. M. Metzger, The Early Versions of the New Testament (1977)", "thinker.metzger", "extant_direct", nb=1977)
E("person.jerome", "translatorOf", "tr.vulgate", W_JPREF, conf="high")
E("tr.vulgate", "translatedFrom", "witness.hebrew_text_known_to_jerome", W_JGALL, conf="high", note="Old Testament books other than the Psalter in common use.")
E("tr.vulgate", "translatedFrom", "witness.hexaplaric_septuagint", W_METZV, conf="medium", note="The Gallican Psalter is a revision of the Old Latin made against the Hexaplaric Septuagint.")
E("tr.vulgate", "revisionOf", "tr.vetus_latina", W_JPREF, conf="high", claimant=W_JPREF, tradition_scope="latin_western",
  note="The Gospels, revised against Greek manuscripts.")
E("tr.vulgate", "revisionOf", "tr.vetus_latina", W_METZV, conf="medium", claimant=W_METZV, tradition_scope="academic_biblical_studies",
  note="Scholarly claim: the Vulgate Gospels are a light revision, and the revision of the rest of the New Testament is less certain.")

# ================================================================ PSALM 22
N("vprofile.eng", "VersificationProfile", "English versification")
N("vprofile.bhs", "VersificationProfile", "Hebrew versification (BHS)")
N("vprofile.lxx", "VersificationProfile", "Septuagint versification")
N("chapter.eng.Ps.22", "Chapter", "Psalm 22 (English and Hebrew chapter number)", osis_ref="Ps.22")
N("chapter.lxx.Ps.21", "Chapter", "Psalm 21 (Septuagint chapter number)", osis_ref="Ps.21", versification="lxx")
E("chapter.eng.Ps.22", "liesWithin", "book.Ps", W_CAL, am="structural_deterministic")
_VP = {}
for _k, (_e, _h, _l) in {"1": ("Ps.22.1", "Ps.22.2", "Ps.21.2"), "16": ("Ps.22.16", "Ps.22.17", "Ps.21.17"), "18": ("Ps.22.18", "Ps.22.19", "Ps.21.19")}.items():
    _VP[_k] = []
    for _prof, _ref in [("eng", _e), ("bhs", _h), ("lxx", _l)]:
        _vid = f"verse.{_prof}.{_ref}"
        N(_vid, "Verse", f"{_ref} ({_prof})", osis_ref=_ref, **({} if _prof == "eng" else {"versification": _prof}))   # D7: the numbering is data, not an id segment
        E(_vid, "usesVersification", f"vprofile.{_prof}", W_CAL, am="structural_deterministic")
        E(_vid, "liesWithin", "chapter.lxx.Ps.21" if _prof == "lxx" else "chapter.eng.Ps.22", W_CAL, am="structural_deterministic")
        _VP[_k].append(_vid)
    E(_VP[_k][0], "correspondsToVerse", _VP[_k][1], W_CAL, am="structural_deterministic")
    E(_VP[_k][1], "correspondsToVerse", _VP[_k][2], W_CAL, am="structural_deterministic")
V1, V16, V18 = "verse.eng.Ps.22.1", "verse.eng.Ps.22.16", "verse.eng.Ps.22.18"
THINK("didymus", "Didymus the Blind")
THINK("young", "Frances Young")
THINK("gunkel", "Hermann Gunkel")
PERSON("justin", "Justin Martyr", nb=100, na=165)
W_DID = W("didymus_commentary_on_the_psalms", "Didymus the Blind, Commentary on the Psalms (Tura papyri)", "thinker.didymus", "extant_direct", nb=370, na=390)
W_THEOD_PS = W("theodore_commentary_on_the_psalms", "Theodore of Mopsuestia, Commentary on the Psalms", "thinker.theodore_mopsuestia", "extant_in_translation", nb=380, na=392,
               note="Survives in a Latin rendering and in fragments; recorded as translation survival.")
W_THDRT_PS = W("theodoret_commentary_on_the_psalms", "Theodoret, Commentary on the Psalms", "thinker.theodoret", "extant_direct", nb=435, na=450)
for _id, _l in [("com.didymus_psalms", "Didymus on the Psalms"), ("com.theodore_psalms", "Theodore on the Psalms"), ("com.theodoret_psalms", "Theodoret on the Psalms")]:
    N(_id, "Commentary", _l)
E("com.didymus_psalms", "commentsOn", "chapter.eng.Ps.22", W_DID, conf="medium", needs_review=True, note="The Tura commentary covers the Psalms in Septuagint numbering, so this psalm appears as Psalm 21.")
E("com.theodore_psalms", "commentsOn", "chapter.eng.Ps.22", W_THEOD_PS, conf="medium")
HERM_PROS = N("hermeneutic.prosopological", "Hermeneutic", "Prosopological reading (the speaker is Christ)")
HERM_HIST = N("hermeneutic.historical", "Hermeneutic", "Historical reading in David's setting")
HERM_TYPO = N("hermeneutic.typological", "Hermeneutic", "Typological reading (David's suffering as a type of Christ's)")
HERM_MID = N("hermeneutic.midrashic", "Hermeneutic", "Rabbinic midrashic reading")
for _i, _l in [("interp.ps22_christ_speaks", "Psalm 22:1 is spoken by Christ in his own voice"),
               ("interp.ps22_david_in_distress", "Psalm 22:1 is the cry of David in his own distress"),
               ("interp.ps22_david_type_of_christ", "Psalm 22:1 is David's cry that prefigures Christ's"),
               ("interp.ps22_esther", "Psalm 22:1 is Esther's prayer before Ahasuerus"),
               ("interp.ps22_16_passion_proof", "Psalm 22:16 ('they pierced my hands and feet') foretells the crucifixion")]:
    N(_i, "Interpretation", _l)
E("interp.ps22_christ_speaks", "interprets", V1, W_DID, conf="medium", claimant=W_DID, tradition_scope="pre_division_patristic", needs_review=True)
E("interp.ps22_david_in_distress", "interprets", V1, W_THEOD_PS, conf="medium", claimant=W_THEOD_PS, tradition_scope="pre_division_patristic")
E("interp.ps22_david_type_of_christ", "interprets", V1, W_THDRT_PS, conf="medium", claimant=W_THDRT_PS, tradition_scope="pre_division_patristic", needs_review=True)
W_MEG = W("bavli_megillah", "Babylonian Talmud, Megillah", None, "extant_direct", nb=400, na=600)
E("interp.ps22_esther", "interprets", V1, W_MEG, conf="high", claimant=W_MEG, tradition_scope="jewish_rabbinic", locator="Megillah 15b")
W_JUSTIN = W("justin_dialogue_with_trypho", "Justin Martyr, Dialogue with Trypho", "person.justin", "extant_direct", nb=155, na=165)
THINK("flint", "Peter W. Flint")
W_FLINT = W("flint_dead_sea_psalms_scrolls_1997", "P. W. Flint, The Dead Sea Psalms Scrolls and the Book of Psalms (1997)", "thinker.flint", "extant_direct", nb=1997)
E("interp.ps22_16_passion_proof", "interprets", V16, W_JUSTIN, conf="high", claimant=W_JUSTIN, tradition_scope="pre_division_patristic", locator="Dialogue 97")
for _i, _h, _w in [("interp.ps22_christ_speaks", HERM_PROS, W_DID), ("interp.ps22_david_in_distress", HERM_HIST, W_THEOD_PS), ("interp.ps22_david_type_of_christ", HERM_TYPO, W_THDRT_PS),
                   ("interp.ps22_esther", HERM_MID, W_MEG), ("interp.ps22_16_passion_proof", HERM_TYPO, W_JUSTIN)]:
    # round 2 (D3): the method is the builder's classification, not a claim of the work's author, so the edge is a model candidate and carries no claimant
    E(_i, "usesHermeneutic", _h, _w, conf="medium", am="model_inferred_candidate", needs_review=True, note="Method classified by the builder from the work cited; the work is not quoted.")
E("interp.ps22_christ_speaks", "heldBy", "thinker.didymus", W_DID, conf="medium", claimant=W_DID, tradition_scope="pre_division_patristic", needs_review=True)
# (dropped: heldBy a Tradition needs a creed, decree or canon list; see SKIPPED)
E("interp.ps22_david_in_distress", "heldBy", "thinker.theodore_mopsuestia", W_THEOD_PS, conf="medium", claimant=W_THEOD_PS, tradition_scope="pre_division_patristic")
# (dropped: heldBy a Tradition needs a creed, decree or canon list; see SKIPPED)
E("interp.ps22_david_type_of_christ", "heldBy", "thinker.theodoret", W_THDRT_PS, conf="medium", claimant=W_THDRT_PS, tradition_scope="pre_division_patristic", needs_review=True)
# (dropped: heldBy a Tradition needs a creed, decree or canon list; see SKIPPED)
# (dropped: heldBy a Tradition needs a creed, decree or canon list; see SKIPPED)
# school classification: the division is itself a claim
for _a, _b, _c in [("com.didymus_psalms", "school.alexandrian", "thinker.kelly"), ("com.theodore_psalms", "school.antiochene", "thinker.kelly"),
                   ("com.theodoret_psalms", "school.antiochene", "thinker.kelly")]:
    E(_a, "belongsToTradition", _b, W_KELLYCD, conf="medium", valid_during=PER(370, 460), claimant=_c, tradition_scope="academic_biblical_studies")
E("thinker.theodore_mopsuestia", "belongsToTradition", "school.antiochene", W_KELLYCD, conf="medium", valid_during=PER(370, 428), claimant="thinker.kelly", tradition_scope="academic_biblical_studies")
E("thinker.theodoret", "belongsToTradition", "school.antiochene", W_KELLYCD, conf="medium", valid_during=PER(393, 460), claimant="thinker.kelly", tradition_scope="academic_biblical_studies")
E("thinker.didymus", "belongsToTradition", "school.alexandrian", W_KELLYCD, conf="medium", valid_during=PER(313, 398), claimant="thinker.kelly", tradition_scope="academic_biblical_studies")
W_YOUNG = W("young_biblical_exegesis_1997", "F. Young, Biblical Exegesis and the Formation of Christian Culture (1997)", "thinker.young", "extant_direct", nb=1997)
TH_SCH = N("thesis.alexandria_and_antioch_were_two_opposed_schools", "Thesis", "Alexandria and Antioch were two opposed schools of interpretation")
ARG_SCH_Y = N("arg.school_contrast_is_real", "Argument", "The two cities taught distinct methods, allegory against the historical sense")
ARG_SCH_N = N("arg.school_contrast_is_overdrawn", "Argument", "The contrast is a later construction; exegetes in both cities used both methods")
E("thinker.kelly", "advocates", ARG_SCH_Y, W_KELLYCD, conf="medium", attribution_basis="own_writing", valid_during=PER(1958, 1978), claimant="thinker.kelly", tradition_scope="academic_biblical_studies")
E("thinker.young", "advocates", ARG_SCH_N, W_YOUNG, attribution_basis="own_writing", valid_during=PER(1997), claimant="thinker.young", tradition_scope="academic_biblical_studies")
E(ARG_SCH_Y, "supportsThesis", TH_SCH, W_KELLYCD, conf="medium", argument_strength="moderate", claimant="thinker.kelly", tradition_scope="academic_biblical_studies")
E(ARG_SCH_N, "challengesThesis", TH_SCH, W_YOUNG, conf="medium", argument_strength="moderate", claimant="thinker.young", tradition_scope="academic_biblical_studies")
E(ARG_SCH_N, "counters", ARG_SCH_Y, W_YOUNG, conf="medium", claimant="thinker.young", tradition_scope="academic_biblical_studies")
E(ARG_SCH_Y, "counters", ARG_SCH_N, W_KELLYCD, conf="medium", claimant="thinker.kelly", tradition_scope="academic_biblical_studies")
E("interp.ps22_christ_speaks", "contrastsWith", "interp.ps22_david_in_distress", [W_DID, W_THEOD_PS], conf="medium", am="model_inferred_candidate", needs_review=True, note="Each reading is attested in the work cited for it; the contrast is the builder's (a model candidate).")
E("interp.ps22_christ_speaks", "contrastsWith", "interp.ps22_esther", [W_DID, W_MEG], conf="medium", am="model_inferred_candidate", needs_review=True, note="Each reading is attested in the work cited for it; the contrast is the builder's (a model candidate).")
# read-back claims
E("interp.ps22_christ_speaks", "readsBackInto", V1, W_THEOD_PS, conf="medium", claimant="thinker.theodore_mopsuestia", tradition_scope="pre_division_patristic",
  note="Theodore's view: the psalm is David's, and a Christ-voiced reading adds later doctrine.", needs_review=True)
W_GUNKEL = W("gunkel_die_psalmen_1926", "H. Gunkel, Die Psalmen (1926)", "thinker.gunkel", "extant_direct", nb=1926)
E("interp.ps22_christ_speaks", "readsBackInto", V1, W_GUNKEL, conf="medium", claimant="thinker.gunkel", tradition_scope="academic_biblical_studies", needs_review=True,
  note="Gunkel reads the psalm as an individual lament; the claim here is his, as summarised by the graph.")
# variant at v.16
_P_HEB, _P_LXX, _P_VUL = "כָּ֝אֲרִ֗י יָדַ֥י וְרַגְלָֽי׃", "ὤρυξαν χεῖράς μου, καὶ πόδας", "Foderunt manus meas et pedes meos"
VAR22 = N("var.ps22_16", "TextualVariant", "Psalm 22:16, 'like a lion' or 'they dug (pierced)'")
RK = N("reading.ps22_16_kaari", "Reading", "'Like a lion my hands and feet'")
RP = N("reading.ps22_16_karu", "Reading", "'They dug (pierced) my hands and feet'")
E(VAR22, "affects", V16, [ED_UXLC, ED_LXXB], locator="Psalms 22:17 (Hebrew numbering); Psalm 21:17 (Septuagint numbering)", evidence_checked=True,
  cq=[(ED_UXLC, "Psalms 22:17 (Hebrew numbering)", _P_HEB), (ED_LXXB, "Psalm 21:17 (Septuagint numbering)", _P_LXX)],
  note="The Hebrew verse 22:17 of the stored Leningrad Codex text is the verse whose reading is in question; the English verse number is 22:16.")
E(VAR22, "hasReading", RK, ED_UXLC, locator="Psalms 22:17 (Hebrew numbering)", evidence_checked=True,
  cq=[(ED_UXLC, "Psalms 22:17 (Hebrew numbering)", _P_HEB)], note="Read in the stored UXLC text: the word before 'my hands' is כָּאֲרִי.")
E(VAR22, "hasReading", RP, ED_LXXB, locator="Psalm 21:17 (Septuagint numbering)", evidence_checked=True,
  cq=[(ED_LXXB, "Psalm 21:17 (Septuagint numbering)", _P_LXX)], note="Read in the stored Brenton Septuagint text. The Hebrew-text form of this reading (כארו) is not in the stored Leningrad text.")
N("ms.leningrad_codex", "Manuscript", "Leningrad Codex (Masoretic text)", siglum="B 19a (L)", not_before=1008, not_after=1009, writing_system="hebrew_square", writing_material="parchment")
N("witness.septuagint_psalter", "Witness", "Septuagint Psalter", writing_system="greek")
N("ms.5_6hev_psalms", "Manuscript", "Nahal Hever Psalms scroll (5/6HevPs)", writing_system="hebrew_square", not_before=50, not_after=135)
N("witness.vulgate_psalter", "Witness", "Latin Psalter (Gallican and Roman forms)", writing_system="latin")
E("ms.leningrad_codex", "attests", RK, ED_UXLC, conf="high", locator="Psalms 22:17 (Hebrew numbering)", evidence_checked=True,
  cq=[(ED_UXLC, "Psalms 22:17 (Hebrew numbering)", _P_HEB)], note="Read in the stored UXLC text, a transcription of the Leningrad Codex.")
E("witness.septuagint_psalter", "attests", RP, ED_LXXB, conf="high", locator="Psalm 21:17 (Septuagint numbering)", evidence_checked=True,
  cq=[(ED_LXXB, "Psalm 21:17 (Septuagint numbering)", _P_LXX)], note="Read in the stored Brenton Septuagint text.")
E("witness.vulgate_psalter", "attests", RP, ED_CLEM, conf="high", locator="Psalm 21:17 (Vulgate numbering)", evidence_checked=True,
  cq=[(ED_CLEM, "Psalm 21:17 (Vulgate numbering)", _P_VUL)], note="Read in the stored Clementine Vulgate.")
E("ms.5_6hev_psalms", "attests", RP, W_FLINT, conf="low", needs_review=True,
  note="Reported in the literature on the Dead Sea Psalms scrolls; not read in any stored text. The reading is a matter of how the consonants are read.")
E("interp.ps22_16_passion_proof", "dependsOnReading", RP, W_JUSTIN, claimant=W_JUSTIN, tradition_scope="pre_division_patristic", has_independent_support=True,
  note="The crucifixion narratives and the other verses of the psalm cited in them stand without this reading.")


# ---- late additions: dependency and systematization edges
TH_RECOVER = N("thesis.original_wording_is_recoverable", "Thesis", "There is a single original wording that textual criticism can recover")
for _a in ("arg.number_and_age_of_witnesses", "arg.patristic_citation", "arg.most_variants_are_trivial"):
    E(_a, "presupposes", TH_RECOVER, W_METZ, conf="medium", claimant="thinker.parker", tradition_scope="academic_biblical_studies",
      note="Parker's challenge: the premise of one original text is itself debated.")
E(W_SUMMA, "systematizes", DP_PROC_FS, W_SUMMA, claimant="thinker.aquinas", tradition_scope="roman_catholic")
E(W_AUGTRIN, "systematizes", DP_PROC_FS, W_AUGTRIN, conf="medium", claimant="thinker.aquinas", tradition_scope="roman_catholic",
  note="Aquinas builds on Augustine's account; the claim of a line from Augustine to the Filioque is the Latin tradition's own.")

# ---- late additions: side membership and one own-writing position per side of the 1054 break
E("person.leo_1", "sidesWith", "party.chalcedonians", W_TOME, valid_during=PER(449, 461), claimant="person.leo_1", tradition_scope="roman_catholic")
E("person.severus", "sidesWith", "party.miaphysites", W_SEVLET, valid_during=PER(512, 538), claimant="person.severus", tradition_scope="oriental_orthodox")
E("person.babai", "memberOf", "communion.church_of_the_east", W_BABAI, claimant=W_BABAI)
CTRV_AZ = N("controversy.unleavened_bread", "Controversy", "Controversy over leavened and unleavened bread in the Eucharist (11th century)", not_before=1050, not_after=1054)
DP_AZ_YES = N("dp.unleavened_bread_is_valid", "DoctrinalPosition", "Unleavened bread is valid matter for the Eucharist")
DP_AZ_NO = N("dp.leavened_bread_is_required", "DoctrinalPosition", "Only leavened bread is valid matter for the Eucharist")
W_HUMB = W("humbert_dialogue_with_a_constantinopolitan_1054", "Humbert of Silva Candida, Dialogue between a Roman and a Constantinopolitan (1054)", "person.humbert", "extant_direct", nb=1054, na=1054)
W_CERLET = W("cerularius_letter_to_peter_of_antioch_1054", "Michael Cerularius, Letter to Peter of Antioch (1054)", "person.cerularius", "extant_direct", nb=1054, na=1054)
for _d in (DP_AZ_YES, DP_AZ_NO):
    E(_d, "debatedIn", CTRV_AZ, W_CHADW, claimant="thinker.chadwick", tradition_scope="academic_biblical_studies")
E("person.humbert", "advocates", DP_AZ_YES, W_HUMB, conf="medium", attribution_basis="own_writing", valid_during=PER(1053, 1054), claimant="person.humbert", tradition_scope="roman_catholic", needs_review=True)
E("person.cerularius", "advocates", DP_AZ_NO, W_CERLET, conf="medium", attribution_basis="own_writing", valid_during=PER(1053, 1054), claimant="person.cerularius", tradition_scope="eastern_orthodox", needs_review=True)
E(DP_AZ_YES, "tensionsWith", DP_AZ_NO, W_HUMB, conf="medium", claimant="person.humbert", tradition_scope="roman_catholic")
E(DP_AZ_NO, "tensionsWith", DP_AZ_YES, W_CERLET, conf="medium", claimant="person.cerularius", tradition_scope="eastern_orthodox")
E(SCH1054, "occasionedBy", CTRV_AZ, W_CHADW, conf="medium", claimant="thinker.chadwick", tradition_scope="academic_biblical_studies")
E("person.humbert", "advocates", DP_PROC_FS, W_HUMB, conf="low", attribution_basis="own_writing", valid_during=PER(1053, 1054), claimant="person.humbert", tradition_scope="roman_catholic", needs_review=True)
E("person.cerularius", "advocates", DP_PROC_F, W_CERLET, conf="low", attribution_basis="own_writing", valid_during=PER(1053, 1054), claimant="person.cerularius", tradition_scope="eastern_orthodox", needs_review=True)


# ================================================================ late additions (G2 orphans, G1 locations, section 3 provenance)
# Where each council met: a real source for each place, not the calendar convention.
for _c, _p, _w, _cf in [(C_NICAEA, "nicaea", W_SOC, "high"), (C_CP1, "constantinople", W_SOZ, "high"), (C_EPH, "ephesus", W_SOC, "high"),
                        (C_CHAL, "chalcedon", W_CHAL_ACTS, "high"), (C_CP2, "constantinople", W_PRICE, "high"), (C_TOLEDO3, "toledo", W_SIEC, "high"),
                        (C_AACHEN, "aachen", W_SIEC, "high"), (C_WESTM, "westminster", W_WCF, "medium"), ("council.trent", "trent", W_COD, "high"),
                        ("council.florence", "florence", DEC_FLOR, "high")]:
    E(_c, "locatedAt", f"place.{_p}", _w, conf=_cf)
E("person.leo_9", "memberOf", "communion.church_of_rome", W_RUNC, conf="medium", claimant=W_RUNC, note="Bishop of Rome until his death on 19 April 1054, before the legates' bull.")
for _p, _t in [("person.stephanus", "reformed"), ("person.beza", "reformed")]:
    E(_p, "belongsToTradition", f"tradition.{_t}", W_METZ, conf="medium", valid_during=PER(1550 if _p.endswith("stephanus") else 1548, nodes[_p]["not_after"]),
      claimant=f"tradition.{_t}", tradition_scope=_t, needs_review=True,
      note="Recalled from the handbook's account of the editors; the date given is when each is said to have joined the Reformed church at Geneva or Lausanne.")
E("person.erasmus", "belongsToTradition", "tradition.roman_catholic", W_METZ, conf="medium", valid_during=PER(1466, 1536), claimant="tradition.roman_catholic",
  tradition_scope="roman_catholic", needs_review=True, note="Remained in communion with Rome; recalled, not checked.")

# ---- provenance: one SourceCopy per stored source, built from the manifests (via load_provenance), never hard-coded
THINK("scrivener", "F. H. A. Scrivener")
W_SCRIV = W("scrivener_authorized_edition_1884", "F. H. A. Scrivener, The Authorized Edition of the English Bible (1611), its subsequent reprints and modern representatives (1884)",
            "thinker.scrivener", "extant_direct", nb=1884)
E("tr.kjv_1769", "revisionOf", "tr.kjv_1611", W_SCRIV, conf="medium", claimant=W_SCRIV, tradition_scope="academic_biblical_studies", needs_review=True,
  note="The 1769 Oxford text is a later standardised revision of the 1611 text; recalled, not checked in a copy.")
_PROV = load_provenance(Path(REPO))
_COPIES = [("grc-tischendorf8", ED_TISCH8), ("eng-kjv1769", "tr.kjv_1769"), ("lat-vulgate-clementine", ED_CLEM), ("tanach_us_uxlc", ED_UXLC),
           ("grc-lxx-brenton", ED_LXXB), ("sblgnt", ED_SBL), ("grc-tr-boyd", ED_TRB)]
_MIRROR = ["citation", "source_url", "download_url", "publisher", "downloaded_at", "sha256", "license", "license_url", "attribution", "manifest_path",
           "size_bytes", "resolved_commit", "rights_decision_ref"]
# rights_class for the licence strings the held manifests actually use (the table of RECONCILE 3.4: an open licence or public domain is open)
_RC_OF_LICENSE = {"public-domain": "open", "CC-BY-4.0": "open", "CC-BY-SA-4.0": "open", "CC0-1.0": "open", "unrestricted-copying-biblical-hebrew-text": "open"}
for _mid, _target in _COPIES:
    _r = _PROV[_mid]
    _cid = f"copy.{_mid}"
    _man = yaml.safe_load(open(os.path.join(REPO, _r["manifest_path"]), encoding="utf-8"))
    _dec = _man.get("owner_rights_decision") or {}
    _extra = {"copy_status": "held", "rights_class": _RC_OF_LICENSE[_r["license"]],
              # license_verified is true only where the manifest records an owner rights decision; otherwise it stays false
              "license_verified": bool(_r.get("rights_decision_ref"))}
    if _dec.get("decided_by"):
        _extra["rights_decided_by"], _extra["approved_by_owner_at"] = _dec["decided_by"], str(_dec["decided_at"])
    N(_cid, "SourceCopy", f"Stored copy of {_r['title']}", **{k: _r[k] for k in _MIRROR if _r.get(k) is not None}, **_extra)
    _pslug = re.sub(r"[^a-z0-9]+", "_", _r["publisher"].lower()).strip("_")
    N(f"provider.{_pslug}", "Repository", _r["publisher"])
    _yr = int(str(_r["downloaded_at"])[:4])
    _loc = _r["manifest_path"]
    E(_cid, "reproduces", _target, W_REPO, locator=_loc)
    E(_cid, "obtainedFrom", f"provider.{_pslug}", W_REPO, locator=_loc)
    # the project's own storage is the manifest_path property, not a keptAt edge (keptAt is physical custody only)
    _ce = N(f"ce.download_{_mid}", "CustodyEvent", f"Download of {_r['title']} on {str(_r['downloaded_at'])[:10]}", custody_event_type="downloaded", not_before=_yr, not_after=_yr)
    E(_ce, "actsOn", _cid, W_REPO, locator=_loc)
# editions behind the copies, each with its own witness chain
E(ED_TISCH8, "basedOnWitness", "ms.codex_sinaiticus", W_REPO, conf="medium", locator=_PROV["grc-tischendorf8"]["manifest_path"],
  note="The manifest notes read 'Major 19th-century critical edition, strongly based on Codex Sinaiticus.'")
E(ED_UXLC, "basedOnWitness", "ms.leningrad_codex", W_REPO, locator=_PROV["tanach_us_uxlc"]["manifest_path"], note="The manifest title is 'Unicode/XML Leningrad Codex'.")
E(ED_LXXB, "basedOnWitness", MS_VAT, W_REPO, conf="medium", locator=_PROV["grc-lxx-brenton"]["manifest_path"],
  note="The manifest notes read 'based mainly on Codex Vaticanus via the Sixtine edition'.")
E(ED_CLEM, "basedOnWitness", "tr.vulgate", W_REPO, locator=_PROV["lat-vulgate-clementine"]["manifest_path"], note="The manifest title is 'Clementine Vulgate (1592/1598)'.")
# what each stored copy prints at 1 John 5:7-8 (read in the stored copy; every checked edge carries its own checked_quotes)
_KJV7 = "For there are three that bear record in heaven, the Father, the Word, and the Holy Ghost: and these three are one."
for _e, _r, _qs, _sc, _loc in [
        (ED_TISCH8, RS, [("1 John 5:7", _T7), ("1 John 5:8", _T8)], "academic_biblical_studies", "1 John 5:7-8"),
        (ED_SBL, RS, [("1 John 5:7", _T7), ("1 John 5:8", _T8)], "academic_biblical_studies", "1 John 5:7-8"),
        (ED_TRB, RL, [("1 John 5:7", _TR7)], "academic_biblical_studies", "1 John 5:7"),
        (ED_CLEM, RL, [("1 John 5:7", _V7)], "roman_catholic", "1 John 5:7"),
        ("tr.kjv_1769", RL, [("1 John 5:7", _KJV7)], "anglican", "1 John 5:7")]:
    E(_e, "prefersReading", _r, _e, claimant=_e, tradition_scope=_sc, locator=_loc, evidence_checked=True,
      cq=[(_e, _l, _qq) for _l, _qq in _qs],
      note="Records what the stored copy prints; not a verdict.")


# ================================================================ PRIOR ARCHIVES (T990 reconcile): four real records, read through the legacy map
# The fixtures are copies of records from the trustworthiness archive, the manuscript photo archive, the boundary-literature
# PROVENANCE.yaml and the church-fathers manifest (fixtures/prior_archives/, each with a header naming its source and copy date).
# import_prior_archives.apply() turns each field into a property or relation by the legacy map; this block places the edges.
_RC_ORDER = ["blocked", "link_only", "permission_needed", "personal_use", "noncommercial", "open"]  # most restrictive first; unknown beats all


def _manifest_node(nid, label, source):
    wrapper, _rec = IMP.load_fixture(source)
    return N(nid, "Work", label, citation=f"{label}. {wrapper['_header'].lstrip('# ').rstrip('.')}.", source_access="project_record")


def _repo(slug, label):
    return N(f"repo.{slug}", "Repository", label)


_IA = _repo("internet_archive", "Internet Archive (archive.org)")
_WS = _repo("wikisource", "English Wikisource")
_GB = _repo("google_books", "Google Books")
_CCEL = _repo("ccel", "CCEL (Christian Classics Ethereal Library)")

# ---- 1. Westcott and Hort, Introduction and Appendix: the trustworthiness archive manifest (host Internet Archive, holder Wellesley)
_T = IMP.apply("trust_archive_manifest")
W_TM = _manifest_node("work.nas_trust_manifest", "Trustworthiness-archive manifest (trust_manifest.json, item westcott-hort-introduction)", "trust_archive_manifest")
_tw, _tc, _ts, _tr = _T["roles"]["work"], _T["roles"]["copy"], _T["roles"]["scan"], _T["rec"]
_tscan = _tr["custody"]["scans"][0]
_tcat = re.fullmatch(r"(\d{4}-\d{2}-\d{2}) by (.+?), from the owner-approved list", _tr["custody"]["catalogued"])
assert _tcat, _tr["custody"]["catalogued"]
_tid = _tscan["archive_org_identifier"]
WH_WORK = N("work.westcott_hort_introduction", "Work", _tw["preferred_label"], citation=_tr["custody"]["citation"], source_access="cited_secondhand",
            evidence_role=_T["facets"]["work"]["evidence_role"], importance_tier=_tw["importance_tier"], acquisition_priority=_tw["acquisition_priority"],
            date_label=_tw["date_label"], date_precision=_tw["date_precision"])
E("thinker.westcott_hort", "authorOf", WH_WORK, W_TM, note="Authors as named in the manifest's name field.")
WH_ED = N("ed.westcott_hort_introduction_1882", "Edition", f"{_ts['title_at_source']} ({_ts['publisher']}, {_ts['publication_date']})",
          citation=_ts["title_at_source"], source_access="cited_secondhand", not_before=int(_ts["publication_date"]), not_after=int(_ts["publication_date"]))
E(WH_ED, "transmitsWork", WH_WORK, W_TM)
WH_SCAN = N(f"copy.ia_{_tid}", "SourceCopy", f"Internet Archive scan: {_ts['title_at_source']}",
            **{k: v for k, v in _ts.items() if k != "preferred_label"}, copy_status="upstream", rights_class=_T["facets"]["scan"]["rights_class"],
            external_ids={"archive_org": _tid},
            license_layers=[{"layer": "underlying_text", "license": _ts["license"], "rights_class": _T["facets"]["scan"]["rights_class"]}])
E(WH_SCAN, "reproduces", WH_ED, W_TM)
E(WH_SCAN, "hostedBy", _IA, W_TM, note="Internet Archive serves the scan; the physical book is held by the library named in physical_copy_held_by (a property, not a node).")
WH_PROJ = N("copy.project_westcott_hort_introduction", "SourceCopy", "Project file for the Westcott and Hort Introduction (planned download)",
            **{k: v for k, v in _tc.items()}, citation=_tr["custody"]["citation"], source_url=_ts["source_url"], copy_status="planned",
            rights_class=_T["facets"]["scan"]["rights_class"], license_verified=_ts["license_verified"], license=_ts["license"],
            catalogued_at=_tcat.group(1), catalogued_by=_tcat.group(2),
            metadata_snapshot_url=_tr["custody"]["metadata_snapshot"].split(",")[0].replace("<identifier>", _tid),
            metadata_read_at=re.search(r"read (\d{4}-\d{2}-\d{2})", _tr["custody"]["metadata_snapshot"]).group(1),
            external_ids={"archive_org": _tid})
E(WH_PROJ, "copyOf", WH_SCAN, W_TM, copy_method="download", note=_tr["notes"])
E(WH_PROJ, "obtainedFrom", _IA, W_TM)
for _k, _t, _src, _tgt, _yr, _lab in [("scanned", "scanned", W_TM, WH_SCAN, int(_ts["scan_date"][:4]), "Scan of the Wellesley College copy at the Boston scanning centre"),
                                      ("catalogued", "catalogued", W_TM, WH_PROJ, 2026, "Catalogued in the trustworthiness archive manifest"),
                                      ("owner_approved", "owner_approved", W_TM, WH_PROJ, 2026, "Owner approval of the item on 2026-12-14")]:
    _ev = N(f"ce.westcott_hort_{_k}", "CustodyEvent", _lab, custody_event_type=_t, not_before=_yr, not_after=_yr)
    E(_ev, "actsOn", _tgt, _src)

# ---- 2. Lake facsimile of Sinaiticus: the manuscript photo catalog (host Internet Archive vs holder British Library)
_P = IMP.apply("manuscript_photo_catalog")
W_PC = _manifest_node("work.nas_photo_catalog", "Manuscript photo archive catalog (catalog.json, item sinaiticus_lake_nt_1911)", "manuscript_photo_catalog")
_pf, _pr = _P["roles"]["facsimile"], _P["rec"]
N(FAC_LAKE, "Facsimile", None, alt_labels=[_pf["preferred_label"]], collection_group=_pf["collection_group"], acquisition_priority=_pf["acquisition_priority"],
  rights_class=_P["facets"]["facsimile"]["rights_class"], holder_note=_pr["holder"], license_url=_pf["license_url"], terms_note=_pf["terms_note"],
  nas_path=_pf["nas_path"], fetch_kind=_pf["fetch_kind"], external_ids={"archive_org": _pr["fetch"]["identifiers"][0]})
E(FAC_LAKE, "hostedBy", _IA, W_PC, note=_pr["why"])

# ---- 3. Irenaeus, Against Heresies (anf01): the boundary-literature PROVENANCE.yaml (three-hop chain, two licence layers)
_B = IMP.apply("boundary_provenance_yaml")
W_BP = _manifest_node("work.boundary_irenaeus_provenance", "PROVENANCE.yaml of boundary.patristic.irenaeus.adversus_haereses.anf01 (T981)", "boundary_provenance_yaml")
_bh, _br = _B["roles"]["held"], _B["rec"]
THINK("irenaeus", "Irenaeus of Lyons")
IR_WORK = N("work.irenaeus_against_heresies", "Work", _br["work"], citation=_br["work"], source_access="recalled_unverified")
E("thinker.irenaeus", "authorOf", IR_WORK, W_BP, note="Author as named in the work field.")
ANF_ED = N("ed.anf_vol1_1885", "Edition", _br["edition"], citation=_br["edition"], source_access="recalled_unverified", not_before=1885, not_after=1885)  # 1885 is in the edition string
IR_TR = N("tr.roberts_rambaut_1868", "Translation", _br["translation"], citation=_br["translation"], source_access="recalled_unverified", not_before=1868, not_after=1869)  # '1868-69' in the string
E(ANF_ED, "transmitsWork", IR_WORK, W_BP)
E(IR_TR, "translatedFrom", IR_WORK, W_BP, conf="medium", note="The record gives the translation as Roberts and Rambaut's rendering of Irenaeus; the source-language text is not named in it.")
_bpages = [f["fetch_url"].replace("&action=raw", "") for f in _br["files"]]
_lic = _br["copy_licence"]
assert "Underlying text public domain (owner confirmed 2026-12-09)" in _lic and "CC BY-SA 4.0, credited to Wikisource contributors" in _lic
_layers = [{"layer": "underlying_text", "license": "public domain (owner confirmed 2026-12-09)", "rights_class": "open"},
           {"layer": "markup_or_transcription", "license": "CC BY-SA 4.0", "attribution": "Wikisource contributors", "rights_class": "open"}]
IR_GB = N("copy.googlebooks_anf_vol1", "SourceCopy", "Google Books scan of Ante-Nicene Fathers vol. 1 (named by the Wikisource transcription)",
          citation="Google Books scan of ANF vol. 1, as named in the copy_source field of the T981 PROVENANCE.yaml; the scan's own address is not recorded there",
          note="Known only by name: the T981 PROVENANCE.yaml gives no address for the scan, so no source_url is recorded.",
          copy_status="upstream")
IR_WS = N("copy.wikisource_anf_vol1_irenaeus", "SourceCopy", "English Wikisource transcription of ANF vol. 1: Irenaeus, Against Heresies",
          citation=f"English Wikisource, {_br['files'][1]['wikisource_page']} and sibling pages", source_url=_bpages[0], copy_status="upstream", rights_class="open",
          license_layers=_layers)
IR_HELD = N("copy.boundary_irenaeus_anf01_wikitext", "SourceCopy", "Held wikitext of Irenaeus, Against Heresies (boundary-literature copy)",
            citation=_br["work"], source_url=_bpages[0], publisher="English Wikisource", license=_lic, attribution="Wikisource contributors",
            copy_status="upstream", rights_class="open", license_verified=True, approved_by_owner_at="2026-12-09",
            note="Held in the sibling repository logos-boundary-literature, not under this repository's data/raw and with no source manifest here; recorded as an upstream copy until a manifest of this repository names it (codex review H5: a held copy needs a manifest_path).",
            local_path="logos-boundary-literature:data/texts/boundary.patristic.irenaeus.adversus_haereses.anf01",
            external_ids={"boundary_source_id": _br["source_id"]}, license_layers=_layers,
            **{k: v for k, v in _bh.items() if k in ("file_format", "downloaded_at", "fetched_by", "rights_decision_ref", "canonical_claim", "can_override_scripture", "files")})
for _c in (IR_HELD,):
    E(_c, "reproduces", IR_WORK, W_BP)
    E(_c, "reproduces", ANF_ED, W_BP)
    E(_c, "reproduces", IR_TR, W_BP)
E(IR_GB, "reproduces", ANF_ED, W_BP)
E(IR_HELD, "copyOf", IR_WS, W_BP, copy_method="download")
E(IR_WS, "copyOf", IR_GB, W_BP, copy_method="transcription", note="The record says the transcription names a Google Books scan as its source.")
E(IR_HELD, "obtainedFrom", _WS, W_BP)
E(IR_WS, "hostedBy", _WS, W_BP)
E(IR_GB, "hostedBy", _GB, W_BP, conf="medium", note="The record calls it a Google Books scan; whether it is still served there is not stated.")
_ev = N("ce.download_boundary_irenaeus_anf01", "CustodyEvent", "Download of the Irenaeus wikitext on 2026-12-09", custody_event_type="downloaded", not_before=2026, not_after=2026)
E(_ev, "actsOn", IR_HELD, W_BP)

# ---- 4. The anf01 row of the church-fathers manifest: translation open, the CCEL file personal use only (the row says both)
_F = IMP.apply("church_fathers_manifest")
W_CF = _manifest_node("work.church_fathers_nas_manifest", "Church-fathers NAS manifest (nas_manifest.tsv, row anf01)", "church_fathers_manifest")
_fc, _fr = _F["roles"]["copy"], _F["rec"]
assert "personal use only" in _fr["rights_call_needed"] and "translation itself public domain" in _fr["rights_call_needed"]
CF_COPY = N("copy.ccel_anf01_pdf", "SourceCopy", "CCEL PDF of Ante-Nicene Fathers vol. 1 (planned)", citation=_fr["edition_or_translation"], source_url=_fr["url"], download_url=_fr["url"],
            nas_path=_fc["nas_path"], terms_note=_fc["terms_note"], topic_tags=_fc["topic_tags"], importance_tier=_fc["importance_tier"], copy_status="planned",
            license_verified=False, rights_class="personal_use",
            license_layers=[{"layer": "translation", "license": "public domain (the row: translation itself public domain)", "rights_class": "open"},
                            {"layer": "digital_file", "license": "CCEL file: personal use only", "rights_class": "personal_use"}])
E(CF_COPY, "reproduces", ANF_ED, W_CF)
E(CF_COPY, "hostedBy", _CCEL, W_CF)

# The Coptic Orthodox Church's own reception of the miaphysite formula, from its pope's 1973 declaration. No doctrinal_standing: the Coptic Orthodox Church is not
# a body of the creedal list (OD-6 pending), and the 1973 declaration is not recorded as an act of the whole Oriental Orthodox family.
E("communion.coptic_orthodox", "receives", DP_MIAPHYSIS, DEC_COMMON_1973, conf="medium", valid_during=PER(1973, NOW), review_status="unreviewed", needs_review=True,
  claimant="communion.coptic_orthodox", reception_status="received",
  note="Coptic Orthodox only (Shenouda III with Paul VI, 1973); not generalised to the other Oriental Orthodox churches.")

# ---- 5. How each tradition judges a position (OD-1, CUQ37): dated claims with a claimant, never a label on a node
# Round 2 (data 3 and 7): the 1989 agreed statement is a joint-commission text without full synodal reception by either family, so the Eastern Orthodox
# reception of the narrowed formula carries no doctrinal_standing; the Eutychian rejection keeps its Chalcedonian Definition evidence and standing.
E("communion.eastern_orthodox", "receives", DP_MIAPHYSIS, DEC_ANBA_1989, conf="low", valid_during=PER(1989, NOW), review_status="unreviewed", needs_review=True,
  claim_role="normative_position", claimant="communion.eastern_orthodox", tradition_scope="eastern_orthodox", reception_status="received",
  note="Recalled: the 1989 joint-commission statement is not a synodal act of the Eastern Orthodox communion, so no doctrinal_standing is recorded (see GAPS).")
E("communion.eastern_orthodox", "rejects", DP_EUTYCH, CRCHAL, conf="medium", valid_during=PER(451, NOW), doctrinal_standing="heterodox", review_status="unreviewed",
  needs_review=True, claim_role="normative_position", claimant="communion.eastern_orthodox", tradition_scope="eastern_orthodox")


# ---- 6. Baseline guard (T990, GUARD.md). Views outside the creedal baseline are RECORDED (attributed, dated, sourced, needs_review), never made the
#         baseline. Standing is claimed only by a body that passes the pack's creedal_test; the test is derived from receives edges below, never a label.
CR_LATIN = "creed.latin_with_filioque"
_REV = dict(review_status="review_pending", needs_review=True, reviewer_ref="none; builder fixture, awaiting owner (OD-6)")


def _receives_creed(body, scope, ev, label, vd, conf="medium", review="review_pending"):
    """The body's own reception of the 381 creed (baseline). Evidence is its own CreedalText or Decree, claimant the body itself."""
    rv = _REV if review == "review_pending" else dict(review_status=review, needs_review=True)
    E(body, "receives", CR381, ev, conf=conf, reception_status="received", valid_during=vd, claimant=body, tradition_scope=scope,
      note=label, **rv)


# Reasoning of each edge (codex review section 5, owner decision OD-6 still pending; all five stay review_pending):
# - Catholic and Eastern Orthodox: reception of the 381 creed is evidenced by the Chalcedonian Definition (451), which recites it, and by each body's
#   reception of that council. Catholic liturgical use of the Latin text with the Filioque is a separate edge to creed.latin_with_filioque (above), not reception of the 381 text.
# - Oriental Orthodox: they count the first three councils, Constantinople I (381) among them. Recalled, not held; no start earlier than the 451 divide is claimed for the
#   communion as such, and no Eastern-Oriental joint document is cited as their act.
# - Lutheran and Reformed: their confessions as already cited (Book of Concord 1580; Belgic Confession 1561).
_receives_creed("communion.catholic_church", "roman_catholic", CRCHAL,
                "The Chalcedonian Definition (451) recites the creed of the 381 council, and the Catholic Church receives that council. Its later liturgical use of the Latin text with the Filioque is a separate edge to creed.latin_with_filioque and is not reception of the 381 text itself.",
                PER(451, NOW))
_receives_creed("communion.eastern_orthodox", "eastern_orthodox", CRCHAL,
                "The Chalcedonian Definition (451) recites the creed of the 381 council, and the Eastern Orthodox receive that Definition.", PER(451, NOW))
# Round 2 (data 1): the earlier evidence of this edge was the creed itself, which proves nothing. No Oriental Orthodox creedal text or decree is held, so the edge
# cites a recalled Oriental Orthodox writer, is unreviewed (not review_pending) and therefore stays OUT of the creedal test; the body stays in fixture_pending_bodies.
_receives_creed("communion.oriental_orthodox", "oriental_orthodox", W_SEVLET,
                "Recalled, not checked in a held text: the Oriental Orthodox churches accept the first three ecumenical councils (Nicaea, Constantinople I, Ephesus) and use this creed. "
                "The cited Severus letters are a recalled Oriental Orthodox writing, not a synodal act; no Oriental Orthodox creedal text or decree is held (see GAPS). "
                "Not dated from 1990 and no Eastern and Oriental Orthodox joint document is cited as their act; the start of 451 marks only the divide, not a first reception.",
                PER(451, NOW), conf="low", review="unreviewed")
_receives_creed("tradition.lutheran", "lutheran", W_BOC,
                "The Book of Concord (1580) prints the three ecumenical creeds, the Nicene among them. The Lutheran confessions receive the Western text of that creed with the Filioque "
                "(see their edge to creed.latin_with_filioque); this edge records reception of the 381 creed as the Western churches carry it, not of the Greek text without the Filioque.",
                PER(1580, NOW))
_receives_creed("tradition.reformed", "reformed", W_BELGIC,
                "Recalled: Belgic Confession art. 9 receives the three creeds, the Nicene among them. The Reformed confessions receive the Western text with the Filioque "
                "(see their edge to creed.latin_with_filioque); this edge records reception of the 381 creed as the Western churches carry it, not of the Greek text without the Filioque.",
                PER(1561, NOW))

# The three divine persons: exactly three nodes, each tied to a controversy about them by an attributed edge.
for _id, _lab in [("divine.father", "God the Father"), ("divine.son", "God the Son"), ("divine.holy_spirit", "God the Holy Spirit")]:
    N(_id, "DivinePerson", _lab)
E(CTRV_ARIAN, "hasSubject", "divine.son", W_HANSON, claimant="thinker.hanson", tradition_scope="academic_biblical_studies")
E(CTRV_ARIAN, "hasSubject", "divine.father", W_HANSON, claimant="thinker.hanson", tradition_scope="academic_biblical_studies")
E(CTRV_FIL, "hasSubject", "divine.holy_spirit", W_SIEC, claimant="thinker.siecienski", tradition_scope="academic_biblical_studies")

# Vatican I, Dei Filius (24 April 1870): a Decree recorded for the council; it does not name any position of this fixture.
DEC_VAT1 = N("dec.vatican_1_dei_filius_1870", "Decree", "Dei Filius, dogmatic constitution of the First Vatican Council (1870)",
             decree_kind="dogmatic_definition", not_before=1870, not_after=1870)
E("council.vatican_1", "issues", DEC_VAT1, W_COD, conf="medium", claimant=W_COD)

# T1: a recorded non-creedal view. The Church of Jesus Christ of Latter-day Saints states this in its own scripture; it is a view of that body, not the baseline.
LDS = N("communion.church_of_jesus_christ_of_latter_day_saints", "Communion", "The Church of Jesus Christ of Latter-day Saints",
        self_designation="The Church of Jesus Christ of Latter-day Saints")
W_DC = W("doctrine_and_covenants", "Doctrine and Covenants of The Church of Jesus Christ of Latter-day Saints", None, "extant_direct",
         citation="Doctrine and Covenants of The Church of Jesus Christ of Latter-day Saints, section 130, verse 22 (instruction of 2 April 1843)",
         note="A Work, not Scripture of this graph.")
DP_FBF = N("dp.father_body_flesh_and_bones", "DoctrinalPosition", "The Father has a body of flesh and bones as tangible as man's")
E(LDS, "advocates", DP_FBF, W_DC, conf="medium", attribution_basis="own_writing", valid_during=PER(1843), claimant=LDS, locator="130:22", needs_review=True,
  quote="The Father has a body of flesh and bones as tangible as man's", quote_lang="en",
  note="Recorded as the body's own stated teaching, cited to its own text. Not a baseline position and no tradition_scope.")
# (removed, codex review H4: no body named this position, so no church-voiced rejects edge is recorded; the absence is in GAPS.
#  Dei Filius took effect in 1870 and cannot be dated to the 1843 instruction. Both positions stay recorded with their own claimant and text.)

# T2: a recorded critical-scholarly view, with a named scholar and his own work as evidence and claimant.
THINK("bultmann", "Rudolf Bultmann")
W_BULT = W("bultmann_neues_testament_und_mythologie_1941", "Rudolf Bultmann, Neues Testament und Mythologie (1941)", "thinker.bultmann", "extant_direct", nb=1941)
DP_RES = N("dp.resurrection_not_a_bodily_event", "DoctrinalPosition",
           "The resurrection of Jesus is not a past event of bodily revival; it is the rise of Easter faith in the preached word")
E("thinker.bultmann", "advocates", DP_RES, W_BULT, conf="medium", attribution_basis="own_writing", valid_during=PER(1941), claimant=W_BULT, needs_review=True,
  note="Recalled summary of the author's own position; the Work is the claimant. Recorded, not endorsed, and no tradition_scope.")
# (removed, codex review H4: the former Catholic rejects edge against this position was the builder's inference, not an act of that body; see GAPS.)

# Translators (check 32): every Translation has a translator and a source text or a note saying why not.
for _gid, _glabel, _tr, _ev, _cf, _note in [
        ("group.kjv_translators_1611", "Translators of the King James Version (companies appointed from 1604)", "tr.kjv_1611", W_KJVRULES, "medium",
         "Named in the rules of 1604 as companies of translators; individual names are not recorded here."),
        ("group.bishops_bible_revisers_1568", "Revisers of the Bishops' Bible (bishops and scholars under Archbishop Parker)", "tr.bishops_1568", W_SCRIV, "low",
         "Recalled; the individual revisers are not recorded."),
        ("group.vetus_latina_translators", "Unnamed translators of the Old Latin texts", "tr.vetus_latina", W_METZV, "medium",
         "The Old Latin texts come from several independent translations; no translator is named.")]:
    N(_gid, "PeopleGroup", _glabel)
    E(_gid, "translatorOf", _tr, _ev, conf=_cf, needs_review=(_cf == "low"), note=_note)
PERSON("blayney", "Benjamin Blayney (Oxford)", nb=1728, na=1801)
E("person.blayney", "translatorOf", "tr.kjv_1769", W_SCRIV, conf="medium", needs_review=True,
  note="Recalled: editor of the 1769 Oxford revision of the 1611 text; the 1769 text is a revision, not a new translation.")
PERSON("alexander_roberts", "Alexander Roberts", nb=1826, na=1901)
PERSON("w_h_rambaut", "William Hautenville Rambaut", nb=1830, na=1900)
for _p in ("person.alexander_roberts", "person.w_h_rambaut"):
    E(_p, "translatorOf", IR_TR, "work.boundary_irenaeus_provenance", conf="medium",
      note="Named as the translators in the translation field of the T981 provenance record.")
N("tr.kjv_1769", "Translation", "King James Version, 1769 Oxford standard text",
  note="A revised printing of the 1611 translation; it has no source text of its own (see revisionOf).")
N("tr.bishops_1568", "Translation", "Bishops' Bible (1568)", note="Source texts not recorded in this graph (see SKIPPED).")
N("tr.vetus_latina", "Translation", "Old Latin (Vetus Latina) Gospels", note="Translated from Greek in several independent forms; no single source text is recorded.")

# Membership that makes a claimant's own scope its own (check 27).
for _s, _t, _ev, _a, _b in [("party.nicene", "pre_division_patristic", "creed.nicaea_325", 325, 381), ("party.homoians", "pre_division_patristic", "creed.sirmium_359_dated_creed", 357, 381),
                            ("thinker.theodore_mopsuestia", "pre_division_patristic", "work.theodore_commentary_on_the_psalms", 392, 428),
                            ("thinker.aquinas", "roman_catholic", W_SUMMA, 1265, 1274)]:
    E(_s, "belongsToTradition", f"tradition.{_t}", _ev, conf="medium", valid_during=PER(_a, _b), claimant=f"tradition.{_t}", tradition_scope=_t)

# authorOf needs a claimant when the work has more than one author or is an ExtraBiblicalSource: the work's own attribution is the claimant.
_nauth = {}
for _e in edges:
    if _e["p"] == "authorOf":
        _nauth[_e["o"]] = _nauth.get(_e["o"], 0) + 1
for _e in edges:
    if _e["p"] == "authorOf" and "claimant" not in _e and (_nauth[_e["o"]] > 1 or nodes[_e["o"]]["class"] == "ExtraBiblicalSource"):
        _e["claimant"] = _e["o"]

# A non-confessional scope (academic, rabbinic) is spoken by a named Thinker or Work only: where the claimant is a person, an edition or a
# repository, the claimant stands on its own and the edge carries no scope.
_NONCONF = {"academic_biblical_studies", "jewish_rabbinic"}
for _e in edges:
    if _e.get("tradition_scope") in _NONCONF and nodes.get(_e.get("claimant"), {}).get("class") not in ("Thinker", "Work") and not _e.get("claimant", "").startswith("work."):
        del _e["tradition_scope"]


# ---- every source-class node gets a citation and a source_access (the pack's required_node_properties, following broader).
# Citations are the node's own label (author, title, date as the builder wrote it); nothing is added that the builder did not recall.
# held_copy is set only for nodes a SourceCopy reproduces; everything else the builder wrote from memory is recalled_unverified.
_spec = importlib.util.spec_from_file_location("custody_validator_for_builder", os.path.join(HERE, "validate_custody_graph.py"))
_VM = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_VM)
_VOC = _VM.load_vocab()

# A Work, Person or other Agent claimant speaks for no tradition of its own (check 27): its tradition_scope survives only when it is the scope of a tradition
# its author (or it itself) belongs to via a belongsToTradition edge claimed by the Tradition, and never an umbrella scope. Otherwise the claimant stands
# on its own and the edge carries no scope (recorded in SKIPPED).
_BODIES = _VM.creedal_bodies(nodes, edges, _VOC["baseline"], _VOC["classes"])
_MEMBER, _AUTH = {}, {}
for _e in edges:
    if _e["p"] == "belongsToTradition" and _e["o"].startswith("tradition.") and _e.get("claimant") == _e["o"]:
        _MEMBER.setdefault(_e["s"], set()).add(_e["o"].split(".", 1)[1])
    if _e["p"] == "authorOf":
        _AUTH.setdefault(_e["o"], set()).add(_e["s"])
_PRUNED = 0
for _e in edges:
    _ts, _cl = _e.get("tradition_scope"), _e.get("claimant")
    if not _ts or _cl not in nodes or _ts in _NONCONF:
        continue
    _cc = set(_VM.ancestors(_VOC["classes"], nodes[_cl]["class"]))
    if not (_cc & {"Work", "Person", "Agent"}) or _cc & {"Communion", "Party", "Thinker", "Tradition"}:
        continue
    _own = set(_MEMBER.get(_cl, set()))
    if "Work" in _cc:
        for _a in _AUTH.get(_cl, ()):
            _own |= _MEMBER.get(_a, set())
    if _ts not in _own or (_ts in _VOC["baseline"]["scope_rules"]["umbrella_scopes"] and _cl not in _BODIES):
        del _e["tradition_scope"]
        _PRUNED += 1
# An Edition, Work, Translation, CanonList or SourceCopy never carries a confessional tradition_scope (codex fix W1 rule 27d): the text speaks for itself, not for a church.
_PRUNED_SRC = []
for _e in edges:
    _ts, _cl = _e.get("tradition_scope"), _e.get("claimant")
    if not _ts or _cl not in nodes or _ts in _NONCONF:
        continue
    _cc = set(_VM.ancestors(_VOC["classes"], nodes[_cl]["class"]))
    if _cc & {"Edition", "Work", "SourceCopy"} and not _cc & {"Communion", "Party", "Thinker", "Tradition"}:
        del _e["tradition_scope"]
        _PRUNED_SRC.append(_e["id"])
_SRC = set(_VOC["provenance"]["source_classes"])
_HELD = {e["o"] for e in edges if e["p"] == "reproduces"}
_CITE = {"work.conciliorum_oecumenicorum_decreta": "Conciliorum Oecumenicorum Decreta (1962)",
         "work.seven_ecumenical_councils_npnf": "The Seven Ecumenical Councils (Nicene and Post-Nicene Fathers, series 2, vol. 14)"}
for _nid, _n in nodes.items():
    if not (set(_VM.ancestors(_VOC["classes"], _n["class"])) & _SRC):
        continue
    if _nid in _CITE:
        _n["citation"] = _CITE[_nid]
    if "citation" not in _n:
        _c = _n["preferred_label"]
        if _n.get("siglum"):
            _c += f"; siglum {_n['siglum']}"
        if _n.get("shelfmark"):
            _c += f"; shelfmark {_n['shelfmark']}"
        _n["citation"] = _c
    if "source_access" not in _n:
        _n["source_access"] = "held_copy" if _nid in _HELD else "recalled_unverified"

# ---- checked_quotes (contract 1): bind every evidence_checked edge to the bytes of the held copy it cites.
# (evidence node, book of the locator) -> (manifest id, archive member, named markup rule or None). The rule is applied by evidence_binding, never silently.
_SBL_DIR = "SBLGNT-c4d241a9c1c479a55b989ba35a4976c1d0b8052c/data/sblgnt/text/"
_MEMBER_OF = {
    (ED_TISCH8, "1 John"): ("grc-tischendorf8", "68-1JNgrc-tisch.usfm", "usfm"),
    (ED_TRB, "1 John"): ("grc-tr-boyd", "68-1JNgrctr.usfm", "usfm"),
    (ED_CLEM, "1 John"): ("lat-vulgate-clementine", "92-1JNlatVUC.usfm", "usfm"),
    (ED_CLEM, "Psalm"): ("lat-vulgate-clementine", "20-PSAlatVUC.usfm", "usfm"),
    ("tr.kjv_1769", "1 John"): ("eng-kjv1769", "92-1JNeng-kjv2006.usfm", "usfm"),   # the held archive is the KJV 2006 USFM text; see GAPS
    (ED_SBL, "1 John"): ("sblgnt", _SBL_DIR + "1John.txt", None),
    (ED_UXLC, "Psalms"): ("tanach_us_uxlc", "Books/Psalms.xml", "xml"),
    (ED_LXXB, "Psalm"): ("grc-lxx-brenton", "20-PSAgrcbrent.usfm", "usfm"),
}
_USFM_CODE = {"1 John": "1JN", "Psalm": "PSA", "Psalms": "PSA"}
CHECKED_DOWNGRADED = []
for _e in edges:
    _spec = _CQ.get(_e["id"])
    if not _spec:
        continue
    _entries, _ok = [], True
    for _ev, _loc, _qt in _spec:
        _key = (_ev, "1 John" if _loc.startswith("1 John") else _loc.split(" (")[0].split(" ")[0])
        _mid, _member, _markup = _MEMBER_OF[_key]
        if _markup != "usfm" and not EB.verify_quote(_PROV[_mid], _member, _qt, markup=_markup):
            _ok = False
            break
        _ent = {"evidence": _ev, "member": _member, "locator": _loc, "quote": _qt, "quote_sha256": EB.quote_digest(_qt)}
        if _markup:
            _ent["markup"] = _markup
        if _markup == "usfm":   # D5: a USFM quotation is bound to its chapter and verse, not to the book
            _cv = re.search(r"(\d+):(\d+)", _loc)
            _ent["ref"] = f"{_USFM_CODE[_key[1]]} {_cv.group(1)}:{_cv.group(2)}"
            if not EB.verify_quote(_PROV[_mid], _member, _qt, markup=_markup, ref=_ent["ref"]):
                _ok = False
                break
        _entries.append(_ent)
    if _ok:
        _e["checked_quotes"] = _entries
        _e["assertion_sha256"] = EB.assertion_digest(_e["s"], _e["p"], _e["o"], _e.get("claimant"), _e.get("locator"))
    else:
        _e["evidence_checked"] = False
        CHECKED_DOWNGRADED.append(_e["id"])

# ================================================================ left out on purpose (unsure, or outside the test)
SKIPPED = [
    "Matthew and Mark in the Muratorian list: the fragment begins mid-text, so no status edge is recorded.",
    "3 John in the Muratorian list: 'two epistles of John' could mean 2 and 3 John or 1 and 2 John.",
    "Exact 81-book Ethiopian list: sources differ; only 1 Enoch and Jubilees are recorded (the node carries list_completeness enumeration_disputed).",
    "Trent's total (the decree enumerates 44 or 45 Old Testament books depending on how Lamentations and Baruch are counted): no stated_book_count.",
    "The date Codex Sinaiticus reached St Catherine's: unknown; the keptAt edge before 1859 uses the span of Tischendorf's visits and is marked needs_review.",
    "The Hebrew-text form of the 'they dug' reading (כארו) in a stored text: the stored Leningrad text has only the 'like a lion' form, so the Nahal Hever attestation rests on a recalled work and is not checked.",
    "Page, chapter or section numbers for works recalled from memory: only the locators already in the graph (for example Panarion 69.7) are given, and they are recalled, not checked.",
    "A confessional statement on Nicaea II for the Reformed beyond a recalled link to their rejection of images: the edge is needs_review.",
    "A Council of Ephesus 449 node: the Oriental Orthodox and Chalcedonian stances on it are not settled enough to record for five traditions.",
    "Own writings by Eutyches: the survival of his letters to Leo is not confirmed, so his position is recorded only through his opponents.",
    "Whether Hosius, Eustathius of Antioch or Eusebius of Caesarea presided at Nicaea beyond the Athanasian claim: no second claimant recorded.",
    "The exact manuscripts Erasmus used for Acts and the Epistles (GA 2815, 2816, 2817 and others): only GA 1, 2 and 2814 are recorded.",
    "A Church of the East schism node (separation after 431 or 486): the date and form of that separation were not confirmed.",
    "Photian schism (863 to 867) and the Acacian schism (484 to 519) as Schism nodes.",
    "Dates of individual Sinaiticus leaf counts (for example how many leaves are in each repository): not confirmed.",
    "Exact shelfmarks of the St Petersburg fragments and the Sinai New Finds.",
    "Licence terms of codexsinaiticus.org and the Leipzig and St Petersburg images: recorded as unknown, not guessed.",
    "The Greek text of Origen's Peri archon passages and any quotation from it (quotes limited to a few short Greek and Latin phrases).",
    "The exact text of Erasmus's alleged promise: not reproduced.",
    "Papyrus witnesses for 1 John 5:7-8 beyond the four named minuscules and Latin witnesses; Old Latin witnesses before Priscillian.",
    "Which Anabaptist confession, if any, rules on each of the five early councils.",
    "A reviewed receives edge to the 381 creed for the Church of the East and the Ethiopian Orthodox Church: no creedal text or decree of theirs is in the graph, so neither passes the creedal test and neither carries a doctrinal_standing edge.",
    "heldBy edges from the Ps 22 readings to the Alexandrian and Antiochene schools, to the Rabbinic tradition and to the patristic tradition: a tradition's holding needs a creed, decree or canon list, and none is recorded; the readings stay with their named holders and with the interprets edges.",
    "tradition_scope on edges whose claimant is a Work, Person or other Agent with no belongsToTradition edge to that tradition (check 27; the claimant stands on its own): the scope was removed from those edges, not borrowed from the author's era or church.",
    "tradition_scope on edges whose claimant is an Edition, Translation, CanonList or other Work (for example the prefersReading edges of the Beza, KJV and Clementine texts, and the datedTo edges of the canon lists): the scope was removed; a text speaks for itself, not for a church (codex fix W1 rule 27d).",
    "Edward F. Hills's tradition scope (evangelical): an umbrella scope is not given to a claimant that has not passed the creedal test, so his edges carry no scope.",
    "Scope academic_biblical_studies on edges whose claimant is a person, an edition or a repository (Tischendorf, the British Museum, printed editions): the scope was removed; a non-confessional scope is spoken only by a named Thinker or Work.",
    "The individual translators and revisers of the KJV companies, the Bishops' Bible and the Old Latin texts, and the source texts of the Bishops' Bible and the Old Latin: only the groups are recorded.",
    "Any Catholic or Reformed act that names the Latter-day Saint or the Bultmannian position: none is held, so no rejects edge is recorded for either position (the three builder-inferred edges were removed, codex review H4); each position stays recorded only with its own claimant and own text.",
    "Armenian, Georgian and Ethiopian stances toward Ephesus, Chalcedon and Constantinople II beyond the Oriental Orthodox family edge.",
    "Anglican stance on the first four councils (the 1559 Act of Supremacy) as a separate tradition edge.",
    "The other authors and works of the anf01 row (Clement, Ignatius, Polycarp; 1 Clement, Ignatius' letters, Martyrdom of Polycarp): only Irenaeus is connected, because the PROVENANCE fixture covers Irenaeus.",
    "The address of the Google Books scan behind the Wikisource transcription: the PROVENANCE.yaml names the scan but gives no URL, so none is recorded (no source_url; the node carries a note instead, as the pack allows for upstream copies).",
    "The church-fathers manifest id (anf01): the legacy map sends it to external_ids but the pack lists no scheme for it. The Westcott-Hort item's graph.event tag (textual_criticism_method): the map sends it to hasSubject and debatedIn, which need a Controversy or Schism node lookup that was not done.",
]

# What the vocabulary could not say (feeds REPORT.md)
GAPS = [
    "No held Oriental Orthodox creedal text or decree on the 381 creed: the Oriental Orthodox reception edge cites a recalled Oriental Orthodox writer, is unreviewed, and stays outside the creedal test (the body remains in fixture_pending_bodies, OD-6).",
    "The 1989 and 1990 Eastern and Oriental Orthodox joint-commission statements are not synodal acts of either family, so the edges that used them (the Eastern Orthodox reception of one incarnate nature, the Oriental Orthodox rejection of Eutyches) carry no doctrinal_standing.",
    "No family-wide Oriental Orthodox act is held for the narrowed dp.one_incarnate_nature formula: the Coptic edge cites the 1973 declaration of Shenouda III with Paul VI, which is Coptic only, and the Eastern Orthodox edge cites a joint-commission text; neither is generalised to the Oriental Orthodox family.",
    "The held archive behind tr.kjv_1769 (data/raw/library/eng-kjv1769) holds the file eng-kjv2006_usfm.zip, a KJV text with the 2006 name; whether its wording equals the 1769 Oxford standard text is not checked, so the checked quotation of 1 John 5:7 shows only what that archive prints.",
    "The Sinaiticus custody events of 1862 (presentation to the Tsar; Ministry of Foreign Affairs), the 1869 move to the Imperial Public Library, and the separate lots of 1883 and 1911 are recalled from the codexsinaiticus.org history, which this project does not hold; they are needs_review, and which leaves belong to which lot is not recorded.",
    "The boundary-literature wikitext of Irenaeus is held in a sibling repository and has no source manifest in this one, so it is recorded as an upstream copy, not a held copy, until a manifest of this repository names it.",
    "No held dated act of the Catholic Church on the position that the Father has a body of flesh and bones (D&C 130:22): Dei Filius (1870) postdates the 1843 instruction and does not name it, so no standing or normative_position is recorded for that body.",
    "No held dated act of the Reformed tradition on the position that the Father has a body of flesh and bones: the Belgic Confession (1561) does not name it, so no standing or normative_position is recorded for that tradition.",
    "No held dated act of the Catholic Church on the position that the resurrection is not a bodily event (Bultmann, 1941): the 381 creed article is a baseline text, not an act of that body against this position, so no standing or normative_position is recorded.",
    "No claimant class for a convention or a consensus (the 1054 date, the 'Caesarean text type'): the owner declined a claimant for a convention; a reference Work is cited instead.",
    "tradition_scope has no academic_historical value (owner-gated); academic_biblical_studies is used for historians.",
    "Persons are Person (Agent) or Thinker, not both; Thinker is not an Agent, so a scholar cannot be a participant and a Person cannot be heldBy a reading.",
    "datedTo does not accept Thinker, so a Thinker cannot be dated; the death of Origen is recorded on a Person.",
    "The core class Work is defined as outside the core's 66-book Book class; this pack reads that as 'not a Book', not as a canon verdict. A core wording change is owner-gated.",
    "Repository is a subclass of PeopleGroup, so a library is a possible claimant (useful for St Catherine's) but the wording is odd for a download site.",
    "No qualifier for a document's date versus the date of the events it reports (Eusebius c. 337 vs Nicaea 325): not_before and not_after on the Work are used.",
    "Interpretation cannot be the subject of belongsToTradition; the core heldBy edge covers it.",
]


def write():
    out = os.path.join(HERE, "out")
    os.makedirs(out, exist_ok=True)
    for n in nodes.values():
        for k in [k for k, v in n.items() if v is None]:
            del n[k]
    with open(os.path.join(out, "custody_graph.json"), "w", encoding="utf-8") as f:
        json.dump({"nodes": nodes, "edges": edges, "skipped": SKIPPED, "gaps": GAPS}, f, ensure_ascii=False, indent=1, sort_keys=False)
    return len(nodes), len(edges)


if __name__ == "__main__":
    n, e = write()
    print(f"wrote out/custody_graph.json: {n} nodes, {e} edges, {len(SKIPPED)} skipped, {len(GAPS)} gaps")
