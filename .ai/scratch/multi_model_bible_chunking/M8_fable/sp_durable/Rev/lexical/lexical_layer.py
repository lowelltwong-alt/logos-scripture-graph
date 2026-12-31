#!/usr/bin/env python3
"""lexical_layer.py - the original-language layer (parsing, lemmas, NT concordance, lexicon entries, Hebrew bridge)
for one book of the Greek New Testament (M8 campaign, OW-36 queue).

Built by attempt rev_lexical_build_x1_a1#e1 (lane X1, claude-opus-5-5, bounded build work, checked by Fable under OW-42).
Revised by attempt rev_lexical_revise_x1r_a1#e1 (lane X1R, claude-opus-5-5): exactly the changes R1-R16 of the Fable
boss ruling ruling_x1b.json (rev_lexical_boss_x1b_a1#e1), each marked in the code with its R number.
Revised again by attempt rev_lexical_revise_x1r2_a1#e1 (lane X1R2, claude-opus-5-5, fix-up round 2 of 2): exactly the
changes S1-S8 of the Fable boss ruling ruling_x1rb.json (rev_lexical_boss_x1rb_a1#e1), each marked with its S number.
Standard library only. Every staged file is untrusted data: each is checked against the staging receipt (size and raw
sha256) before it is read, every XML file is refused if it carries a DOCTYPE or ENTITY declaration or is not UTF-8,
and nothing read is executed. No Greek or Hebrew is typed in this file: every such string in the products is copied
by code from a staged file (the selftest asserts this file holds no Greek or Hebrew code point).

Layout, relative to HOME (this file's folder; the install folder is SP/Rev/lexical):
  HOME/../../../lexical_substrate/                      staged sets A-E and STAGING_RECEIPT.v1.json
  HOME/../../../lexical_substrate/F_code_keys/          STAGING_RECEIPT_F.v1.json and the staged MorphGNT README (set B decode)
  HOME/../../<Book>/<Book>_rp.txt, <Book>_sbl.txt        the staged RP and SBLGNT witnesses of --book
  HOME/../owner_inputs/lexical_candidates.v1.json        licences (digest checked against the receipt)
  HOME/../../<Book>/lexical_alignment/<book>_alignment_check.v1.json   orchestrator's pinned alignment (selftest)
--home DIR replaces HOME (for a run from a scratch copy); paths are then derived from DIR the same way.

Commands (each takes --book):
  lexical_layer.py build --book Rev OUTDIR
  lexical_layer.py verse --book Rev REF [--products DIR]   REF: Rev.13.1, 13.1 or 13:1
  lexical_layer.py lemma --book Rev KEY [--products DIR]   KEY: G0602, G602, 602, lemma:<form>, or a lemma form
  lexical_layer.py --selftest --book Rev --workdir DIR [--accept-undecoded CODE ...]
    (strict by default: a set A parse code that no staged file decodes FAILS the selftest unless the caller names it
     with --accept-undecoded; every such declaration and the gap itself are listed in the verdict's findings)
Write sites: build writes OUTDIR/<book>_words.v1.jsonl, OUTDIR/<book>_lemmas.v1.jsonl and OUTDIR/MANIFEST.v1.json;
--selftest writes DIR/build1/*, DIR/build2/* and DIR/selftest_result.json; verse and lemma write nothing (they read
the products in --products, default HOME, and refuse unless each product's sha256 equals its MANIFEST entry).
"""
import argparse, csv, difflib, hashlib, html, io, json, re, sys, unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

ATTEMPT = "rev_lexical_revise_x1r2_a1#e1"
PARENT = {"attempt": "rev_lexical_revise_x1r_a1#e1", "tool_sha256": "1a33365c9c294e384ea4e6eb6626cbf281738002a0813dfaff2154b59205305c",
          "revises": {"attempt": "rev_lexical_build_x1_a1#e1", "tool_sha256": "45d0d64da875631632c16315e28f72638d03ed4ff07ae2529eb8624456d8c4c8"}}
RULING = {"file": "ruling_x1b.json", "execution_id": "rev_lexical_boss_x1b_a1#e1", "changes": "R1-R16"}
RULING_2 = {"file": "ruling_x1rb.json", "execution_id": "rev_lexical_boss_x1rb_a1#e1", "changes": "S1-S8"}  # S7: round-2 ruling
D1_ACCEPTED = ("HEB", "N-NPM-S")  # R11: the two set A codes decision D1 of RULING accepts undecoded for install, by declaration
RECEIPT_NAME = "STAGING_RECEIPT.v1.json"
RECEIPT_SHA256 = "4f7d3f8508dfdf40c482d98846605fac93f8efb9dc82dfcb11b36f4b55b4630c"
# R9: the receipt of set F (code keys), pinned; its files join the receipt table and are checked like every staged file.
RECEIPT_F_NAME = "F_code_keys/STAGING_RECEIPT_F.v1.json"
RECEIPT_F_SHA256 = "95cd202feb685b9afc0f69193e4d9689773df4c0ef7fcc981cce73a3eb04aab1"
README_B = "morphgnt_sblgnt_README.md"

# The one table that names a book: its set A file and set B file (looked up in the receipt by file name), the
# pinned raw sha256 of its two staged witnesses with the tier and source of those pins, and (R15) the pinned sha256 of
# the orchestrator's alignment-check result. A book whose witness digests are None is refused until pinned here.
BOOKS = {
    "Rev": {"A": "REV.csv", "B": "87-Re-morphgnt.txt",
            "witness_sha256": {"rp": "fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319",
                               "sbl": "f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473"},
            "witness_sha256_tier": "MEASURED",
            "witness_sha256_source": "pinned by lane X1 and by BRIEF_X1R; equal to disk at every read (the tool refuses otherwise)",
            "align_sha256": "a5224a2a981988ba38302caa32d5b05f6269c0bb9ae22ad43667668cd5b9a37e"},
    "Rom": {"A": "ROM.csv", "B": "66-Ro-morphgnt.txt",
            "witness_sha256": {"rp": "4013bb8f1b08fe296c60d8d7ef19bc2d7404231bb78e72c505f321dd5f48e203",
                               "sbl": "9c179cfd84670f12f1067da89a22404816e9651997039f9bfa4f34425bc316e6"},
            "witness_sha256_tier": "REPORTED",
            "witness_sha256_source": "the Romans orchestration session's own sha256sum output, relayed in BRIEF_X1R (attempt rev_lexical_revise_x1r_a1); not verified by lane X1R, which never opened SP/Rom; the tool still refuses any witness whose disk digest differs",
            "align_sha256": None},
}
LEX = {
    "AS": "abbott-smith.tei.xml",
    "TBESG": "TBESG - Translators Brief lexicon of Extended Strongs for Greek - STEPBible.org CC BY.txt",
    "TEGMC": "TEGMC - Translators Expansion of Greek Morphhology Codes - STEPBible.org CC BY.txt",
    "LSJ0": "TFLSJ  0-5624 - Translators Formatted full LSJ Bible lexicon - STEPBible.org CC BY.txt",
    "LSJX": "TFLSJ extra - Translators Formatted full LSJ Bible lexicon - STEPBible.org CC BY.txt",
    "BDB": "BrownDriverBriggs.xml",
    "LI": "LexicalIndex.xml",
    "TBESH": "TBESH - Translators Brief lexicon of Extended Strongs for Hebrew - STEPBible.org CC BY.txt",
}
SET_A, SET_B = "A_rp_parsed_nt", "B_sblgnt_morphgnt_nt"
TSV_COLS = ["eStrong", "dStrong", "uStrong", "lemma", "transliteration", "morph", "gloss"]  # tool labels, column 8 = meaning

KEYS = {
    "K_A_STRONG": "set A gives the Strong's number of the RP word (REPORTED); key = 'G' + the number zero-padded to 4 digits",
    "K_A_LEMMA_TBESG": "lemma of an RP word: the TBESG rows whose eStrong equals the word's key all give one headword (first comma-separated form of the lemma column, compared after NFC)",
    "K_A_LEMMA_AS": "lemma of an RP word when K_A_LEMMA_TBESG fails: the Abbott-Smith entries whose n attribute carries the number all give one lemma (the part of n before the first '|', with a trailing '_<digits>' homograph suffix stripped (R1), compared after NFC)",
    "K_B_STRONG_TBESG_FORM": "Strong's number of an SBLGNT word: its MorphGNT lemma equals (after NFC) a comma-separated form of the TBESG lemma column of rows of exactly one eStrong. Tier INFERRED (R4): a join of two REPORTED claims (MorphGNT's lemma, TBESG's form); no staged file states an SBLGNT word's number",
    "K_B_STRONG_AS_LEMMA": "Strong's number of an SBLGNT word when K_B_STRONG_TBESG_FORM fails: its MorphGNT lemma equals (after NFC) the lemma part (trailing '_<digits>' homograph suffix stripped, R1) of numbered Abbott-Smith entries that together carry exactly one number. Tier INFERRED (R4), as K_B_STRONG_TBESG_FORM",
    "K_B_STRONG_RP_TWIN": "Strong's number of an SBLGNT word when neither form key gives a single number (R5, decision D4): the token takes the single REPORTED set A number of its RP twin under W1; if the form keys left candidates, the twin's number must be one of them. Tier INFERRED. A token with no twin, or whose twin's number is not among the candidates, stays UNRESOLVED. No accent-blind key",
    "K_AS_STRONG": "Abbott-Smith entries whose n attribute carries G<number>, a letter suffix allowed and recorded",
    "K_AS_LEMMA_UNNUMBERED": "Abbott-Smith entries carrying no G number whose lemma (trailing '_<digits>' homograph suffix stripped, R1) equals (after NFC) a headword or SBLGNT lemma of the row; used only when K_AS_STRONG finds none",
    "K_TBESG_ESTRONG": "TBESG rows whose eStrong column equals the row key",
    "K_LSJ_ESTRONG": "TFLSJ rows (both files) whose eStrong column equals the row key",
    "K_HEB_STRONG": "a named Hebrew Strong's number H<n>, kept exact with its letter suffix when the source gives one (R12): TBESH rows whose eStrong equals 'H' + n zero-padded to 4 digits + that suffix (a lower-case suffix; an upper-case suffix takes K_HEB_USTRONG_TBESH instead, S1); when the source names only the bare number and TBESH holds only lettered rows for it, all of those rows, with ambiguous_by_letter true; and, for a number with no letter only (S4), LexicalIndex entries whose xref strong attribute equals n (digits only), each followed by its xref bdb id to the BrownDriverBriggs entry with that id. Tier REPORTED: the lexicon names the number. Under a lettered number the LexicalIndex and BDB step is K_HEB_LEXINDEX_DIGITS (INFERRED), not this key",
    "K_HEB_USTRONG_TBESH": "a named Hebrew Strong's number that carries an upper-case letter suffix (S1): every TBESH row whose uStrong cell, with surrounding whitespace removed, equals the named number exactly (case-sensitive, no case folding), in file order, stored under hebrew.entries[<the named number>].tbesh with matched = the named number; each row carries dstrong_id_equals_named (MEASURED: the first whitespace-delimited token of that row's dStrong cell equals the named number). Inputs: the named number (REPORTED, src the entry naming it) and TBESH's uStrong and dStrong columns (REPORTED, src E:TBESH). Tier REPORTED: the publisher's own identifier in its own uStrong column of both files (TBESG names the number in its uStrong column)",
    "K_HEB_LEXINDEX_DIGITS": "the LexicalIndex and BrownDriverBriggs step under a lettered Hebrew number (either case) (S3): LexicalIndex entries whose xref strong attribute, read as a decimal integer, equals the number's digits (the letter is dropped: only an xref strong attribute made of digits alone is joined; one that is not digits alone joins nothing), each followed by its xref bdb id. Inputs: the number (its digits) and LexicalIndex's xref strong, aug and bdb attributes (REPORTED, src E:LexicalIndex). Tier INFERRED: the letter is not matched. Each lexical_index element carries link {tier, key, xref_aug, aug_relation}: xref_aug copies by code the aug attribute of every xref of that entry whose strong attribute equals the digits (null where absent); aug_relation is 'same_letter' when one aug value equals the key's letter exactly (case-sensitive), 'other_letter' when aug values exist and none equals it, 'no_aug' when none is present. Entries are kept, never filtered: no staged file states that LexicalIndex's aug letters and TBESH's letters are one convention. The index_entry and bdb objects keep tier REPORTED for their own bytes and carry this key. Under a number with no letter the link is {tier REPORTED, key K_HEB_STRONG, aug_relation 'key_has_no_letter'}",
    "K_HEB_FORM_TBESH": "a named Hebrew word with no number: it equals (after NFC) a comma-separated form of the TBESH lemma column of rows of exactly one eStrong; that eStrong, letter suffix kept (R12), is then followed as K_HEB_STRONG. Tier INFERRED (R13): a link by equality of forms",
    "K_B_DECODE_README": "set B parse codes decoded from the staged MorphGNT README (R9, decision D2): the part-of-speech code takes the README's label for it; the README lists eight parsing elements in order and parse-code position k is read as the README's k-th element, each character taking the value the README lists for it; '-' means not applicable. Labels and element names are copied from the README by code. Tier REPORTED, src the README (receipt F)",
    "K_B_DECODE_CASE_V_ASSUMED": "the one set B value the README does not list: case 'V', read as 'vocative' by this tool (tier ASSUMED, decision D2), kept apart from the REPORTED elements in the field's assumed_elements with the MEASURED decode of the token's RP twin as corroboration",
    "K_A_DECODE_TEGMC": "set A parse codes decoded by the TEGMC full-code line with exactly that code",
    "K_A_DECODE_TEGMC_SUFFIX": "a set A code absent from TEGMC's full codes, of the form BASE-X: BASE has a TEGMC line, and every TEGMC code with the same first segment ending in -X whose own BASE has a TEGMC line adds the same elements to it (MEASURED over TEGMC); the decode is BASE's elements plus those elements, every word copied from TEGMC. Tier INFERRED (R10): inferred from REPORTED TEGMC lines by a MEASURED regularity; summary null, the base code's own summary kept apart as base_code_summary",
    "K_HEB_FORM_AS_SAME_ROW": "a named Hebrew word with no number (TBESG meaning, or an unnumbered Abbott-Smith element): an Abbott-Smith entry of the same lexeme row names the identical form (after NFC) with exactly one H number (letter suffix kept when that entry gives exactly one, R12); that number is then followed as K_HEB_STRONG. Tried before K_HEB_FORM_TBESH; when both apply and give different numbers the item is UNRESOLVED (keys disagree) and neither is chosen. Tier INFERRED (R13): a link by equality of forms",
}
# R9/D2: the one value the README does not list; tier ASSUMED, label written by the tool (lower case, as the README's own labels).
ASSUMED_B = {"case": {"V": "vocative"}}

def die(msg): raise SystemExit("REFUSED: " + msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def nfc(s): return unicodedata.normalize("NFC", s)

# N1: the declared normalisation (identical to that of the orchestrator's alignment-check script for the book, whose
# pinned result BOOKS names as align_sha256): NFD, drop combining marks, lowercase, final sigma to sigma, keep only
# characters in the Greek blocks (U+0370-U+03FF, U+1F00-U+1FFF). R15: the selftest counts N1 key characters whose
# Unicode category is not a letter and fails above 0.
GREEK = re.compile("[\u0370-\u03ff\u1f00-\u1fff]+")
def norm(w):
    w = unicodedata.normalize("NFD", w)
    w = "".join(c for c in w if not unicodedata.combining(c)).lower().replace("\u03c2", "\u03c3")
    return "".join(GREEK.findall(w))

NORMALISATION = {
    "N1": "token comparison key: NFD; drop every combining mark; lowercase; final sigma to sigma; keep only characters in U+0370-U+03FF and U+1F00-U+1FFF (concatenated). Identical to the normalisation of the orchestrator's alignment-check script for the book, whose pinned result BOOKS names (align_sha256). Used ONLY to align set A/B words with the staged witness tokens and to find W1 twins; never written into a product. The selftest counts N1 key characters whose Unicode category is not a letter (R15).",
    "W1": "twin rule (R2): per verse present in both staged witnesses, difflib.SequenceMatcher(None, rp N1 keys, sbl N1 keys, autojunk=False).get_matching_blocks() over the tokens whose N1 key is not empty, in order; the positions inside a matching block are twins. Each words row carries its twin's id (MEASURED) or null.",
    "G1": "cross-witness guard (R3): where an SBLGNT token's form-key number (K_B_STRONG_TBESG_FORM or K_B_STRONG_AS_LEMMA) differs from the single set A number of its W1 twin, its strongs value is null, tier UNRESOLVED, why 'cross-witness disagreement', with both candidates (tier INFERRED); lexeme_keys is empty and contested_keys holds both numbers.",
    "T1": "a staged witness line is '<ref>\\t<text>'; its tokens are text.split() (Python str.split with no argument: runs of Unicode whitespace). A token's index is its 0-based position in that list. A token whose N1 key is empty is kept as a row and marked unaligned.",
    "V1": "a verse aligns when the N1 keys of its staged tokens (empty keys dropped) equal, in order, the N1 keys of the edition's words for that verse; then the k-th non-empty staged token takes the k-th edition word. A verse that does not align leaves every field of its tokens UNRESOLVED.",
    "NFC": "lemma and form keys are compared after NFC on both sides; the stored strings are the file's own bytes, never the NFC form.",
}

# C1: the one rule set converting markup (STEPBible HTML-like columns, TEI and BDB XML) to plain text: to_plain().
CONVERSION = [
    "R1 CR characters removed; every run of Unicode whitespace (Python's \\s on a str: space, tab, newline, no-break space U+00A0 and every other character Unicode classes as whitespace) becomes one space (source whitespace is layout)",
    "R2 a <sense ... n=\"X\"> start tag becomes a newline followed by X and a space (Abbott-Smith sense numbers live in that attribute)",
    "R3 any other <sense>, <p> or <entry> start tag becomes a newline",
    "R4 <br>, <br/>, <br /> (any case) become a newline",
    "R5 <a ... title=\"T\">X</a> becomes 'X [T]' (TFLSJ citation titles, e.g. author, work and date, live in that attribute)",
    "R6 <foreign ... n=\"N\">X</foreign> becomes 'X [N]' (Abbott-Smith Strong's numbers of cited words live in that attribute)",
    "R7 every remaining tag <...> is removed, its content kept",
    "R8 HTML/XML character references and entities are unescaped (html.unescape)",
    "R9 spaces next to a newline are removed, repeated newlines become one, repeated spaces become one, and the ends are trimmed",
]
def to_plain(s):
    s = s.replace("\r", "")
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r'<sense\b[^>]*?\bn="([^"]*)"[^>]*>', lambda m: "\n" + m.group(1) + " ", s)
    s = re.sub(r"<(?:sense|p|entry)\b[^>]*>", "\n", s)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r'<a\b[^>]*?\btitle="([^"]*)"[^>]*>(.*?)</a>', lambda m: m.group(2) + " [" + m.group(1) + "]", s, flags=re.S)
    s = re.sub(r'<foreign\b[^>]*?\bn="([^"]*)"[^>]*>(.*?)</foreign>', lambda m: m.group(2) + " [" + m.group(1) + "]", s, flags=re.S)
    s = re.sub(r"<[^>]*>", "", s)
    s = html.unescape(s)
    s = re.sub(r"[ \t]*\n[ \t]*", "\n", s)
    s = re.sub(r"\n{2,}", "\n", s)
    s = re.sub(r" {2,}", " ", s)
    return s.strip()

# Set B decode (R9, decision D2): read by code from the staged MorphGNT README (receipt F). Its 'Part of Speech Code'
# section gives each two-character code and its label; its 'Parsing Code' section lists eight elements in order, each
# as 'name (k=v, k=v, ...)'. Position k of a parse code is read as the k-th listed element. Labels are the README's own
# words. The one value the README does not list (case V) is ASSUMED_B, kept apart in the field (assumed_elements).
def readme_b_table(t):
    lines = t.split("\n")
    def section(title):
        i = lines.index(title)
        if not lines[i + 1].startswith("---"): die("README section %r has no underline" % title)
        out = []
        for l in lines[i + 2:]:
            if l.startswith("---"): out.pop(); break  # the previous line was the next heading
            out.append(l)
        return out
    pos = {}
    for l in section("Part of Speech Code"):
        m = re.fullmatch(r"([A-Z][A-Z-]) (\S.*?)\s*", l)
        if m: pos[m.group(1)] = m.group(2)
    slots = []
    for l in section("Parsing Code"):
        m = re.fullmatch(r" \* (\w+) \((.*)\)\s*", l)
        if m: slots.append((m.group(1), {k: v for k, v in (x.split("=", 1) for x in m.group(2).split(", "))}))
    cite = section("How to cite")
    cite = next((l for l in cite if l.strip()), None)
    if len(slots) != 8 or not pos: die("README decode lists not found as expected (%d elements, %d part-of-speech codes)" % (len(slots), len(pos)))
    return {"pos": pos, "slots": slots, "citation_line": cite}

def decode_B(tab, pos, parse):
    """returns (REPORTED elements, ASSUMED elements) or (None, None) when a character is in neither list."""
    if pos not in tab["pos"] or len(parse) != len(tab["slots"]): return None, None
    d, assumed = {"part_of_speech": tab["pos"][pos]}, {}
    for (name, table), ch in zip(tab["slots"], parse):
        if ch == "-": continue
        if ch in table: d[name] = table[ch]
        elif ch in ASSUMED_B.get(name, {}): assumed[name] = ASSUMED_B[name][ch]
        else: return None, None
    return d, assumed

# R8: a set A entry is '<word> <numbers> {code}', optionally followed by further '<numbers> {code}' groups (alternative
# parses, in file order); the first group is primary. ALT_A reads the further groups.
ENTRY_A = re.compile(r"(\S+)\s+((?:\d+\s+)+)\{([^}]+)\}((?:\s+(?:\d+\s+)+\{[^}]+\})*)")
ALT_A = re.compile(r"((?:\d+\s+)+)\{([^}]+)\}")
HEB_CH = "\u0590-\u05ff\ufb1d-\ufb4f"
HEB_NUM = re.compile(r"(?<![A-Za-z0-9])H(\d{4})([A-Za-z]?)(?:\s+([" + HEB_CH + r"]+))?")
HEB_RUN = re.compile("[" + HEB_CH + "]+")
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"

def jline(o):
    s = json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    return s.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029").replace("\x85", "\\u0085")
def gkey(n, suffix=""): return "G%04d%s" % (int(n), suffix)
def key_sort(k):
    m = re.fullmatch(r"G(\d+)(.*)", k)
    return (0, int(m.group(1)), m.group(2)) if m else (1, 0, k)
def ref_sort(r):
    p = r.rsplit(".", 2)
    return (p[0], int(p[1]), int(p[2]))
def F(value, tier, src=None, **kw):
    d = {"value": value, "tier": tier}
    if src: d["src"] = src
    d.update(kw); return d
def U(why, **kw):
    d = {"value": None, "tier": "UNRESOLVED", "why": why}; d.update(kw); return d


class Ctx:
    def __init__(self, book, home=None):
        if book not in BOOKS: die("unknown --book %r; the book table knows %s" % (book, sorted(BOOKS)))
        self.book, self.cfg = book, BOOKS[book]
        self.home = Path(home).resolve() if home else Path(__file__).resolve().parent
        self.sp = self.home.parents[1]
        self.lexsub = self.home.parents[2] / "lexical_substrate"
        self.cand_path = self.home.parent / "owner_inputs" / "lexical_candidates.v1.json"
        self.align_pin = self.sp / book / "lexical_alignment" / ("%s_alignment_check.v1.json" % book.lower())
        rb = (self.lexsub / RECEIPT_NAME).read_bytes()
        if sha(rb) != RECEIPT_SHA256: die("staging receipt sha256 %s differs from the pinned %s" % (sha(rb), RECEIPT_SHA256))
        self.receipt = json.loads(rb.decode("utf-8"))
        # R9: set F's receipt, pinned; its files are checked like every staged file (set name from the receipt's own 'set')
        fb = (self.lexsub / RECEIPT_F_NAME).read_bytes()
        if sha(fb) != RECEIPT_F_SHA256: die("set F staging receipt sha256 %s differs from the pinned %s" % (sha(fb), RECEIPT_F_SHA256))
        self.receipt_F = json.loads(fb.decode("utf-8"))
        files = list(self.receipt["files"]) + [dict(f, set=self.receipt_F["set"], receipt=Path(RECEIPT_F_NAME).name) for f in self.receipt_F["files"]]
        names = [Path(f["stored_as"]).name for f in files]
        if len(set(names)) != len(names): die("staging receipts hold a duplicate file name")
        self.rec = {Path(f["stored_as"]).name: f for f in files}
        self.cache, self.text_cache, self.used = {}, {}, {}

    def staged(self, name):
        if name in self.cache: return self.cache[name]
        f = self.rec.get(name)
        if f is None: die("file %r is not in the staging receipt" % name)
        rel = f["stored_as"]
        if rel.startswith(("/", "\\")) or ".." in Path(rel).parts or ":" in rel: die("unsafe stored_as %r" % rel)
        b = (self.lexsub / rel).read_bytes()
        if len(b) != f["size"] or sha(b) != f["sha256_raw"]:
            die("%s: disk size %d sha256 %s; receipt size %d sha256 %s" % (name, len(b), sha(b), f["size"], f["sha256_raw"]))
        if name.endswith(".xml") and re.search(rb"<!\s*(?:DOCTYPE|ENTITY)", b, re.I): die("%s carries a DOCTYPE or ENTITY declaration" % name)
        if name.endswith(".xml"):  # R15: refuse an .xml that is not UTF-8 (strict decode, and no other declared encoding)
            try: b.decode("utf-8")
            except UnicodeDecodeError: die("%s is not UTF-8" % name)
            enc = re.match(rb"(?:\xef\xbb\xbf)?<\?xml[^>]*?\bencoding\s*=\s*[\"']([^\"']+)[\"']", b)
            if enc and enc.group(1).lower() not in (b"utf-8", b"utf8"): die("%s declares encoding %r, not UTF-8" % (name, enc.group(1).decode("ascii", "replace")))
        self.cache[name] = b; self.used[name] = f
        return b

    def text(self, name):
        if name not in self.text_cache:
            t = self.staged(name).decode("utf-8")
            self.text_cache[name] = t[1:] if t.startswith("\ufeff") else t
        return self.text_cache[name]

    def witness_path(self, wit): return self.sp / self.book / ("%s_%s.txt" % (self.book, wit))

    def witness(self, wit):
        pins = self.cfg["witness_sha256"]
        if not pins: die("no witness digests are pinned for book %s in the BOOKS table" % self.book)
        b = self.witness_path(wit).read_bytes()
        if sha(b) != pins[wit]: die("%s witness sha256 %s differs from the pinned %s" % (wit, sha(b), pins[wit]))
        verses, seen = [], set()
        for ln in b.decode("utf-8").split("\n"):
            if not ln.strip(): continue
            ref, txt = ln.split("\t", 1)
            p = ref.split(".")
            k = (int(p[-2]), int(p[-1]))
            if k in seen: die("duplicate verse %s in %s witness" % (ref, wit))
            seen.add(k); verses.append((ref, k, txt.split()))
        return verses, {"file": self.witness_path(wit).name, "size": len(b), "sha256_raw": sha(b)}

    def candidates(self):
        b = self.cand_path.read_bytes()
        if sha(b) != self.receipt["candidates_sha256"]: die("candidates file sha256 differs from the receipt's candidates_sha256")
        return json.loads(b.decode("utf-8")), sha(b)


def parse_A(ctx, name):
    t = ctx.text(name)
    out, n, unparsed, dups, nalt, resid = {}, 0, 0, 0, 0, 0
    for row in csv.DictReader(io.StringIO(t, newline="")):
        k = (int(row["chapter"]), int(row["verse"]))
        ents = [(w, [int(x) for x in s.split()], c, [([int(x) for x in s2.split()], c2) for s2, c2 in ALT_A.findall(rest)])
                for w, s, c, rest in ENTRY_A.findall(row["text"])]
        left = ENTRY_A.sub(" ", row["text"])
        if GREEK.search(left): unparsed += 1
        resid += len(left.split())  # R8: non-space residue after every entry (alternates included) is read
        nalt += sum(1 for e in ents if e[3])
        if k in out: dups += 1
        out[k] = ents; n += len(ents)
    return out, {"entries": n, "verses_with_unparsed_greek": unparsed, "duplicate_verse_rows": dups,
                 "entries_with_alternative_parse": nalt, "residue_tokens": resid}

def parse_B(ctx, name):
    out, n, bad = {}, 0, 0
    for i, ln in enumerate(ctx.text(name).split("\n")):
        if not ln: continue
        f = ln.split(" ")
        if len(f) != 7: bad += 1; continue
        k = (int(f[0][2:4]), int(f[0][4:6]))
        out.setdefault(k, []).append({"pos": f[1], "parse": f[2], "text": f[3], "word": f[4], "lemma": f[6], "line": i + 1})
        n += 1
    return out, {"rows": n, "malformed_lines": bad}

def parse_tegmc(ctx):
    raw = ctx.staged(LEX["TEGMC"])
    lines = raw.split(b"\n")
    offs, o = [], 0
    for l in lines: offs.append(o); o += len(l) + 1
    dec = [l.decode("utf-8") for l in lines]
    start = next(i for i, l in enumerate(dec) if l.strip().lstrip("\ufeff") == "FULL MORPHOLOGY CODES:")
    codes, dups, i = {}, [], start + 1
    while i < len(dec):
        f = dec[i].split("\t")
        if len(f) >= 2 and f[0].strip() and f[1].startswith("Function="):
            follow, j = [], i + 1
            while j < len(dec) and len(follow) < 3:
                g = dec[j].split("\t")
                if len(g) >= 2 and not g[0].strip(): follow.append(g[1].strip()); j += 1
                else: break
            elems = [tuple(x.strip().split("=", 1)) for x in f[1].split(";") if "=" in x]
            d = {}
            for k, v in elems:
                k = "part_of_speech" if k.lower() == "function" else k.lower()
                d[k] = v.strip() if k not in d else d[k] + "; " + v.strip()
            code = f[0].strip()
            ent = {"decoded": d, "summary": follow[0] if follow else None, "line": i + 1, "byte_offset": offs[i], "byte_length": len(lines[i])}
            if code in codes: dups.append(code)
            else: codes[code] = ent
            i = j
        else: i += 1
    return codes, dups

def tsv_rows(ctx, name, prefix):
    raw = ctx.staged(name)
    rows, o = [], 0
    pat = re.compile(prefix.encode() + rb"\d{4}")
    for l in raw.split(b"\n"):
        if pat.match(l):
            s = l.decode("utf-8")
            rows.append({"offset": o, "length": len(l), "text": s, "cols": s.split("\t")})
        o += len(l) + 1
    return rows

def tsv_entry(srcid, r, key, matched):
    c = r["cols"]
    return {"src": srcid, "tier": "REPORTED", "key": key, "matched": matched, "byte_offset": r["offset"], "byte_length": r["length"],  # R14 tier
            "sha256": sha(r["text"].encode("utf-8")), "text": r["text"],
            "columns": {TSV_COLS[i]: c[i] for i in range(min(7, len(c)))},
            "meaning_plain": to_plain(c[7]) if len(c) > 7 else None}

def xml_entries(ctx, name):
    raw = ctx.staged(name)
    ET.fromstring(raw[3:] if raw.startswith(b"\xef\xbb\xbf") else raw)  # whole-file well-formedness (DOCTYPE/ENTITY refused in ctx.staged); offsets stay on raw bytes, BOM included
    out = []
    for m in re.finditer(rb"<entry[\s>]", raw):
        s = m.start(); e = raw.find(b"</entry>", s)
        if e < 0: die("%s: unclosed entry at byte %d" % (name, s))
        e += len(b"</entry>")
        if re.search(rb"<entry[\s>]", raw[s + 1:e]): die("%s: nested entry at byte %d" % (name, s))
        out.append({"offset": s, "length": e - s, "text": raw[s:e].decode("utf-8")})
    return out

def xml_entry(srcid, r, key, matched):
    e = {"src": srcid, "tier": "REPORTED", "key": key, "matched": matched, "byte_offset": r["offset"], "byte_length": r["length"],  # R14 tier
         "sha256": sha(r["text"].encode("utf-8")), "text": r["text"], "text_plain": to_plain(r["text"])}
    if r.get("lemma_raw") is not None and r["lemma_raw"] != r.get("lemma"): e["n_lemma_part_raw"] = r["lemma_raw"]  # R1: raw n kept
    return e

def first_form(col): return col.split(",")[0].strip()


class Layer:
    """Loads and indexes the staged sources for one book (receipt-checked on first read)."""
    def __init__(self, ctx):
        self.ctx = ctx
        c = ctx
        self.A_name, self.B_name = c.cfg["A"], c.cfg["B"]
        for nm, st in ((self.A_name, SET_A), (self.B_name, SET_B)):
            if nm not in c.rec or c.rec[nm]["set"] != st: die("book table file %s is not a %s file of the receipt" % (nm, st))
        self.src = {"A": "A:" + self.A_name, "B": "B:" + self.B_name, "AS": "C:abbott-smith", "TBESG": "C:TBESG",
                    "TEGMC": "C:TEGMC", "LSJ0": "D:TFLSJ-0-5624", "LSJX": "D:TFLSJ-extra", "BDB": "E:BDB",
                    "LI": "E:LexicalIndex", "TBESH": "E:TBESH", "README_B": "F:morphgnt_sblgnt_README"}
        self.btab = readme_b_table(c.text(README_B))  # R9
        self.tegmc, self.tegmc_dups = parse_tegmc(c)
        self.tbesg = tsv_rows(c, LEX["TBESG"], "G")
        self.lsj = [(self.src["LSJ0"], r) for r in tsv_rows(c, LEX["LSJ0"], "G")] + [(self.src["LSJX"], r) for r in tsv_rows(c, LEX["LSJX"], "G")]
        self.tbesh = tsv_rows(c, LEX["TBESH"], "H")
        self.tbesg_by_e, self.tbesg_form, self.lsj_by_e, self.tbesh_by_e, self.tbesh_form = {}, {}, {}, {}, {}
        for r in self.tbesg:
            e = r["cols"][0].strip(); self.tbesg_by_e.setdefault(e, []).append(r)
            for f in r["cols"][3].split(","):
                if f.strip(): self.tbesg_form.setdefault(nfc(f.strip()), set()).add(e)
        for s, r in self.lsj: self.lsj_by_e.setdefault(r["cols"][0].strip(), []).append((s, r))
        self.tbesh_lettered = {}  # R12: number -> its letter-suffixed eStrong values
        self.tbesh_by_u = {}  # S1: uStrong cell (surrounding whitespace removed, case kept) -> rows in file order
        for r in self.tbesh:
            e = r["cols"][0].strip(); self.tbesh_by_e.setdefault(e, []).append(r)
            if len(r["cols"]) > 2 and r["cols"][2].strip(): self.tbesh_by_u.setdefault(r["cols"][2].strip(), []).append(r)
            m = re.fullmatch(r"H(\d{4})([A-Za-z])", e)
            if m: self.tbesh_lettered.setdefault(int(m.group(1)), set()).add(e)
            for f in r["cols"][3].split(","):
                if f.strip(): self.tbesh_form.setdefault(nfc(f.strip()), set()).add(e)
        # Abbott-Smith
        self.as_entries = xml_entries(c, LEX["AS"])
        self.as_by_num, self.as_lemma_nums, self.as_unnumbered = {}, {}, {}
        self.as_suffixed_raw, self.as_homograph_lemmas = [], set()
        for r in self.as_entries:
            el = ET.fromstring(r["text"])
            n = el.get("n", "")
            parts = n.split("|")
            # R1: a trailing '_<digits>' homograph suffix is stripped before every lemma index; the raw part is kept
            r["lemma_raw"] = parts[0]
            r["lemma"] = re.sub(r"_\d+$", "", parts[0])
            if r["lemma"] != parts[0]: self.as_suffixed_raw.append(parts[0]); self.as_homograph_lemmas.add(nfc(r["lemma"]))
            r["nums"] = [(int(m.group(1)), m.group(2)) for m in (re.fullmatch(r"G(\d+)([a-z]?)", p) for p in parts[1:]) if m]
            r["heb"] = []
            for f in el.iter("foreign"):
                if f.get(XML_LANG) in ("heb", "arc"):
                    r["heb"].append({"n": f.get("n"), "lang": f.get(XML_LANG), "form": "".join(f.itertext()).strip()})
            for num, suf in r["nums"]: self.as_by_num.setdefault(num, []).append((r, suf))
            if r["lemma"]:
                if r["nums"]: self.as_lemma_nums.setdefault(nfc(r["lemma"]), set()).update(gkey(x) for x, _ in r["nums"])
                else: self.as_unnumbered.setdefault(nfc(r["lemma"]), []).append(r)
        # Hebrew: BDB by id; LexicalIndex by strong
        self.bdb_by_id = {}
        for r in xml_entries(c, LEX["BDB"]):
            m = re.match(r'<entry\b[^>]*?\bid="([^"]+)"', r["text"])
            if m: self.bdb_by_id[m.group(1)] = r
        self.li_by_strong = {}
        for r in xml_entries(c, LEX["LI"]):
            r["xrefs"] = [dict(re.findall(r'(\w+)="([^"]*)"', x)) for x in re.findall(r"<xref\b([^>]*)>", r["text"])]
            for x in r["xrefs"]:
                if x.get("strong", "").isdigit(): self.li_by_strong.setdefault(str(int(x["strong"])), []).append(r)
        self._blink = {}

    # ---- keys
    def decode_A(self, code):
        t = self.tegmc.get(code)
        if t: return dict(t, key="K_A_DECODE_TEGMC")
        m = re.fullmatch(r"(.+)-([A-Z0-9]+)", code)
        if not m or m.group(1) not in self.tegmc: return None
        base, suf, fn = m.group(1), m.group(2), code.split("-")[0]
        deltas, sibs = set(), []
        for c, ct in self.tegmc.items():
            cm = re.fullmatch(r"(.+)-([A-Z0-9]+)", c)
            if cm and cm.group(2) == suf and c.split("-")[0] == fn and cm.group(1) in self.tegmc:
                bd = self.tegmc[cm.group(1)]["decoded"]
                deltas.add(tuple(sorted((k, v) for k, v in ct["decoded"].items() if bd.get(k) != v))); sibs.append(c)
        if len(deltas) != 1 or not next(iter(deltas)): return None
        add = dict(next(iter(deltas)))
        bt = self.tegmc[base]
        d = dict(bt["decoded"]); d.update(add)
        return {"decoded": d, "summary": bt["summary"], "line": bt["line"], "key": "K_A_DECODE_TEGMC_SUFFIX",
                "composed": {"base_code": base, "base_line": bt["line"], "suffix": "-" + suf, "added": add,
                             "sibling_codes_agreeing": len(sibs), "sibling_lines": sorted(self.tegmc[c]["line"] for c in sibs)}}

    def lemma_for_strong(self, k):
        rows = self.tbesg_by_e.get(k, [])
        hw = {}
        for r in rows: hw.setdefault(nfc(first_form(r["cols"][3])), first_form(r["cols"][3]))
        if len(hw) == 1: return F(next(iter(hw.values())), "REPORTED", self.src["TBESG"], key="K_A_LEMMA_TBESG")
        m = re.fullmatch(r"G(\d+)", k)
        al = {}
        for r, _ in (self.as_by_num.get(int(m.group(1)), []) if m else []):
            if r["lemma"]: al.setdefault(nfc(r["lemma"]), r["lemma"])
        if len(al) == 1: return F(next(iter(al.values())), "REPORTED", self.src["AS"], key="K_A_LEMMA_AS")
        return U("no unique lemma by K_A_LEMMA_TBESG (%d headwords) or K_A_LEMMA_AS (%d lemmas)" % (len(hw), len(al)),
                 candidates=sorted(set(hw.values()) | set(al.values())))

    def blink(self, lemma):
        n = nfc(lemma)
        if n in self._blink: return self._blink[n]
        c = sorted(self.tbesg_form.get(n, set()), key=key_sort)
        if len(c) == 1: res = (c[0], "K_B_STRONG_TBESG_FORM", None)
        else:
            a = sorted(self.as_lemma_nums.get(n, set()), key=key_sort)
            if len(a) == 1: res = (a[0], "K_B_STRONG_AS_LEMMA", None)
            else: res = (None, None, {"tbesg_candidates": c, "as_candidates": a})
        self._blink[n] = res
        return res

    # ---- words
    def words(self):
        ctx = self.ctx
        A, self.A_stats = parse_A(ctx, self.A_name)
        B, self.B_stats = parse_B(ctx, self.B_name)
        self.wit_meta, rows, self.align, self.parsed_norms = {}, [], {}, {}
        self.codes_seen = {"A": {}, "B": {}}
        self.rp_keys, self.rp_rows = {}, {}  # R2: per verse, (index, N1 key) of rp tokens with a key; rp rows by (verse, index)
        for wit, parsed, getn in (("rp", A, lambda e: norm(e[0])), ("sbl", B, lambda e: norm(e["word"]))):
            verses, meta = ctx.witness(wit)
            self.wit_meta[wit] = meta
            st = {"verses_parsed": len(parsed), "verses_staged": len(verses), "common": 0, "only_parsed": [], "only_staged": [],
                  "tokens_parsed": 0, "tokens_staged": 0, "verses_equal": 0, "verses_differ": 0, "differences": [],
                  "tokens_total": 0, "tokens_aligned": 0, "tokens_without_greek_letter": 0}
            staged_keys = {k for _, k, _ in verses}
            st["only_parsed"] = ["%s.%d.%d" % (ctx.book, c, v) for c, v in sorted(set(parsed) - staged_keys)]
            for ref, k, toks in verses:
                tn = [norm(t) for t in toks]
                idx = [i for i, x in enumerate(tn) if x]
                st["tokens_total"] += len(toks); st["tokens_without_greek_letter"] += len(toks) - len(idx)
                p = parsed.get(k)
                amap = {}
                if p is None: st["only_staged"].append(ref)
                else:
                    st["common"] += 1
                    pn = [getn(e) for e in p]
                    st["tokens_parsed"] += len(pn); st["tokens_staged"] += len(idx)
                    if [tn[i] for i in idx] == pn:
                        st["verses_equal"] += 1; amap = {i: j for j, i in enumerate(idx)}
                    else:
                        st["verses_differ"] += 1; st["differences"].append({"ref": ref, "parsed_n": len(pn), "staged_n": len(idx)})
                self.parsed_norms[(wit, k)] = [tn[i] for i in idx] if amap else None
                tmap = {}  # R2 (W1): sbl token index -> rp twin row
                if wit == "rp": self.rp_keys[k] = [(i, tn[i]) for i in idx]
                else:
                    rk = self.rp_keys.get(k, [])
                    sm = difflib.SequenceMatcher(None, [x for _, x in rk], [tn[i] for i in idx], autojunk=False)
                    for a0, b0, size in sm.get_matching_blocks():
                        for t in range(size): tmap[idx[b0 + t]] = self.rp_rows[(k, rk[a0 + t][0])]
                for i, tok in enumerate(toks):
                    j = amap.get(i)
                    tw = tmap.get(i)
                    row = self.word_row(wit, ref, k, i, tok, None if j is None else p[j], j, bool(tn[i]), tw)
                    row["twin"] = F(tw["id"] if tw else None, "MEASURED", rule="W1")
                    if wit == "rp": self.rp_rows[(k, i)] = row
                    elif tw: tw["twin"] = F(row["id"], "MEASURED", rule="W1")
                    rows.append(row)
                    if j is not None: st["tokens_aligned"] += 1
            self.align[wit] = st
        self.twins = {"tier": "MEASURED", "rule": "W1"}
        for wit in ("rp", "sbl"):
            ws = [r for r in rows if r["witness"] == wit]
            self.twins[wit] = {"tokens": len(ws), "with_twin": sum(r["twin"]["value"] is not None for r in ws),
                               "without_twin": sum(r["twin"]["value"] is None for r in ws)}
        return rows

    def a_decoded(self, code):
        """set A decode field: TEGMC (REPORTED), suffix rule (INFERRED, R10), or undecoded (UNRESOLVED, R11/D1)."""
        s = self.src
        t = self.decode_A(code)
        self.codes_seen["A"][code] = t["key"] if t else False
        if not t: return U("no staged file decodes this code", evidence="UNAVAILABLE")
        if t["key"] == "K_A_DECODE_TEGMC_SUFFIX":
            return F(t["decoded"], "INFERRED", s["TEGMC"], key=t["key"], summary=None,
                     base_code_summary=F(t["summary"], "REPORTED", s["TEGMC"], of_code=t["composed"]["base_code"], line=t["line"]),
                     line=t["line"], composed=t["composed"])
        return F(t["decoded"], "REPORTED", s["TEGMC"], key=t["key"], summary=t["summary"], line=t["line"])

    def word_row(self, wit, ref, k, i, tok, ent, j, has_greek, twin=None):
        s = self.src
        row = {"id": "%s:%s:%d" % (wit, ref, i), "ref": ref, "witness": wit, "index": i, "token": tok}
        if ent is None:
            why = "token has no Greek letter under N1" if not has_greek else "verse does not align under V1"
            row["aligned"] = F(False, "MEASURED", why=why)
            for f in ("edition_word", "strongs", "parse_code", "parse_decoded", "lemma"): row[f] = U(why)
            row["lexeme_keys"] = []
            return row
        row["aligned"] = F(True, "MEASURED", rule="V1", edition_word_index=j)
        if wit == "rp":
            w, nums, code, alts = ent
            keys = [gkey(n) for n in nums]
            row["edition_word"] = F(w, "REPORTED", s["A"], position="chapter %d verse %d word %d" % (k[0], k[1], j))
            row["strongs"] = F(keys, "REPORTED", s["A"], key="K_A_STRONG")
            row["parse_code"] = F(code, "REPORTED", s["A"])
            row["parse_decoded"] = self.a_decoded(code)
            row["lemma"] = self.lemma_for_strong(keys[0]) if len(keys) == 1 else U("entry carries %d Strong's numbers" % len(keys))
            row["lexeme_keys"] = keys
            if alts:  # R8: alternative parses, REPORTED from set A, in file order; the first group above stays primary
                row["alternative_parses"] = F([{"strongs": F([gkey(n) for n in an], "REPORTED", s["A"], key="K_A_STRONG"),
                                                "parse_code": F(ac, "REPORTED", s["A"]), "parse_decoded": self.a_decoded(ac)} for an, ac in alts],
                                              "REPORTED", s["A"], note="set A gives more than one '<numbers> {code}' group for this word; the first is the primary parse above, these are the others in file order; the set A concordance counts the first parse only")
        else:
            row["edition_word"] = F(ent["word"], "REPORTED", s["B"], position="line %d" % ent["line"])
            row["lemma"] = F(ent["lemma"], "REPORTED", s["B"], position="line %d" % ent["line"])
            code = ent["pos"] + " " + ent["parse"]
            row["parse_code"] = F(code, "REPORTED", s["B"])
            d, assumed = decode_B(self.btab, ent["pos"], ent["parse"])  # R9
            self.codes_seen["B"][code] = d is not None
            if d is None: row["parse_decoded"] = U("code not decodable from the staged MorphGNT README's lists (K_B_DECODE_README)")
            else:
                pdx = F(d, "REPORTED", s["README_B"], key="K_B_DECODE_README")
                if assumed:  # D2: case V is not in the README; ASSUMED, kept out of the REPORTED value, with the twin's decode
                    tc = ((twin["parse_decoded"]["value"] or {}) if twin else {})
                    pdx["assumed_elements"] = {nm: {"value": v, "tier": "ASSUMED", "key": "K_B_DECODE_CASE_V_ASSUMED",
                                                    "why": "the staged README's %s list does not include this value" % nm,
                                                    "corroboration": {"tier": "MEASURED", "how": "the same element in the W1 twin's set A decode (TEGMC, REPORTED)",
                                                                      "twin": twin["id"] if twin else None, "twin_value": tc.get(nm)}}
                                               for nm, v in sorted(assumed.items())}
                row["parse_decoded"] = pdx
            g, kk, cand = self.blink(ent["lemma"])
            hom = {"homograph_in_abbott_smith": True} if nfc(ent["lemma"]) in self.as_homograph_lemmas else {}  # R4
            tn = twin["strongs"]["value"] if (twin and twin["strongs"]["tier"] == "REPORTED") else None
            t1 = tn[0] if tn and len(tn) == 1 else None
            if g:
                fsrc = s["TBESG"] if kk == "K_B_STRONG_TBESG_FORM" else s["AS"]
                frm = {"key": kk, "inputs": [
                    {"tier": "REPORTED", "src": s["B"], "what": "MorphGNT lemma of this word", "position": "line %d" % ent["line"]},
                    {"tier": "REPORTED", "src": fsrc, "what": ("a TBESG lemma-column form of eStrong %s" if kk == "K_B_STRONG_TBESG_FORM"
                                                               else "the lemma part of the Abbott-Smith entries whose n attribute carries %s") % g}]}
                if t1 is not None and t1 != g:  # R3: cross-witness guard G1
                    row["strongs"] = U("cross-witness disagreement", candidates=[
                        {"number": g, "key": kk, "tier": "INFERRED", "side": "SBLGNT form key", "from": frm},
                        {"number": t1, "key": "K_A_STRONG", "tier": "INFERRED", "side": "set A number of the W1 twin", "twin": twin["id"], "src": s["A"]}], **hom)
                    row["lexeme_keys"] = []
                    row["contested_keys"] = sorted({g, t1}, key=key_sort)
                else:  # R4: a form key's number is INFERRED
                    row["strongs"] = F([g], "INFERRED", fsrc, key=kk, **{"from": frm}, **hom)
                    row["lexeme_keys"] = [g]
            else:
                pool = set(cand["tbesg_candidates"]) | set(cand["as_candidates"])
                if t1 is not None and (not pool or t1 in pool):  # R5: K_B_STRONG_RP_TWIN (D4)
                    row["strongs"] = F([t1], "INFERRED", s["A"], key="K_B_STRONG_RP_TWIN", **{"from": {"key": "K_B_STRONG_RP_TWIN", "inputs": [
                        {"tier": "MEASURED", "what": "W1 twin", "twin": twin["id"]},
                        {"tier": "REPORTED", "src": s["A"], "what": "the set A Strong's number of the twin"}]}}, form_key_candidates=cand, **hom)
                    row["lexeme_keys"] = [t1]
                else:
                    why2 = ("no W1 twin" if not twin else "the twin has no single REPORTED number" if t1 is None
                            else "the twin's number %s is not among the form keys' candidates" % t1)
                    row["strongs"] = U("no unique Strong's number by K_B_STRONG_TBESG_FORM or K_B_STRONG_AS_LEMMA", **cand, rp_twin_key_not_applied=why2, **hom)
                    row["lexeme_keys"] = ["lemma:" + ent["lemma"]]
        return row

    # ---- lemmas
    def hebrew_named(self, entry_src, entry, named, row_forms=None):
        """named: list of (named_by, strong_digits_or_None, suffix, form_or_None, raw_n).
        row_forms: NFC form -> {H number: set of letter suffixes} that Abbott-Smith entries of the same row attach to that form."""
        out = []
        for named_by, num, suf, form, raw_n in named:
            item = {"named_by": named_by, "in_entry": {"src": entry_src, "byte_offset": entry["offset"]},
                    "named_strong": ("H%s%s" % (num, suf)) if num else None, "named_n_attribute": raw_n, "named_form": form}
            if num:
                item.update(self.heb_resolve(int(num), suf, "K_HEB_STRONG", entry_src))
            elif form:
                rfd = (row_forms or {}).get(nfc(form), {})
                rf = sorted(rfd)
                # R12: the same-row number keeps its letter when the row gives exactly one letter form for it
                rsuf = (next(iter(rfd[rf[0]])) if len(rfd[rf[0]]) == 1 else "") if len(rf) == 1 else ""
                c = sorted(self.tbesh_form.get(nfc(form), set()))
                if len(rf) == 1 and len(c) == 1 and int(c[0][1:5]) != rf[0]:
                    item.update({"status": "UNRESOLVED", "tier": "UNRESOLVED", "why": "keys disagree: K_HEB_FORM_AS_SAME_ROW gives H%04d%s, K_HEB_FORM_TBESH gives %s" % (rf[0], rsuf, c[0]),
                                 "candidates": c, "same_row_candidates": ["H%04d%s" % (rf[0], rsuf)]})
                elif len(rf) == 1: item.update(self.heb_resolve(rf[0], rsuf, "K_HEB_FORM_AS_SAME_ROW", entry_src))
                elif len(c) == 1: item.update(self.heb_resolve(int(c[0][1:5]), c[0][5:], "K_HEB_FORM_TBESH", entry_src, via=c[0]))
                else: item.update({"status": "UNRESOLVED", "tier": "UNRESOLVED",
                                   "why": "named form: %d H numbers from same-row Abbott-Smith, %d TBESH eStrong values" % (len(rf), len(c)),
                                   "candidates": c, "same_row_candidates": ["H%04d%s" % (x, "".join(sorted(rfd[x])) if len(rfd[x]) == 1 else "") for x in rf]})
            else:
                item.update({"status": "UNRESOLVED", "tier": "UNRESOLVED", "why": "nothing named but an empty element"})
            out.append(item)
        return out

    def tbesh_keys(self, num, suf):
        """R12: the TBESH eStrong values stored for H<num><suf>: the exact lettered row when a letter is named or matched;
        the bare row when only the bare number is named and it exists; else every lettered row of the number (ambiguous)."""
        bare = "H%04d" % num
        if suf: return ([bare + suf] if (bare + suf) in self.tbesh_by_e else []), False
        if bare in self.tbesh_by_e: return [bare], False
        let = sorted(self.tbesh_lettered.get(num, ()))
        return let, bool(let)

    def heb_resolve(self, num, suf, key, entry_src, via=None):
        hk = "H%04d%s" % (num, suf or "")
        upper = bool(suf) and suf.isupper()
        if upper:  # S1: an upper-case lettered number takes TBESH's uStrong column, exactly (no case folding)
            tk, amb = ([hk] if hk in self.tbesh_by_u else []), False
            if key == "K_HEB_STRONG": key = "K_HEB_USTRONG_TBESH"
        else: tk, amb = self.tbesh_keys(num, suf)
        has_t = bool(tk)
        has_b = str(num) in self.li_by_strong
        d = {"key": key, "resolved_to": hk if (has_t or has_b) else None}
        if via: d["via_tbesh_estrong"] = via
        if has_t or has_b:
            # R13: K_HEB_STRONG is REPORTED (the lexicon names the number); a form key's link is INFERRED; src = the entry naming it
            # S1: K_HEB_USTRONG_TBESH is REPORTED (the publisher's own identifier in its own uStrong column)
            d.update({"status": "RESOLVED", "tier": "REPORTED" if key in ("K_HEB_STRONG", "K_HEB_USTRONG_TBESH") else "INFERRED", "src": entry_src})
            if amb: d["ambiguous_by_letter"] = True; d["tbesh_estrongs"] = tk
            if not has_t:  # S2: written only when no TBESH row is stored under any declared key
                d["no_tbesh_row"] = True
                if suf and hk not in self.tbesh_by_e and hk not in self.tbesh_by_u: d["letter_in_no_tbesh_estrong_or_ustrong"] = True
        else: d.update({"status": "UNRESOLVED", "tier": "UNRESOLVED", "why": "no TBESH row and no LexicalIndex entry for %s" % hk})
        return d

    def heb_entries(self, hk):
        m = re.fullmatch(r"H(\d+)([A-Za-z]?)", hk)
        num, suf = int(m.group(1)), m.group(2)
        if suf and suf.isupper():  # S1: every TBESH row whose uStrong cell equals the named number, in file order
            tb = []
            for r in self.tbesh_by_u.get(hk, []):
                e = tsv_entry(self.src["TBESH"], r, "K_HEB_USTRONG_TBESH", hk)
                d0 = r["cols"][1].split()
                e["dstrong_id_equals_named"] = {"value": bool(d0) and d0[0] == hk, "tier": "MEASURED",
                                                "how": "the first whitespace-delimited token of this row's dStrong cell equals the named number"}
                tb.append(e)
            out, amb = {"tbesh": tb, "lexical_index": []}, False
        else:
            tk, amb = self.tbesh_keys(num, suf)
            out = {"tbesh": [tsv_entry(self.src["TBESH"], r, "K_HEB_STRONG", e) for e in tk for r in self.tbesh_by_e.get(e, [])], "lexical_index": []}
        if amb: out["ambiguous_by_letter"] = True
        lk = "K_HEB_LEXINDEX_DIGITS" if suf else "K_HEB_STRONG"  # S3: digits-only link under a lettered key
        for li in self.li_by_strong.get(str(num), []):
            xs = [x for x in li["xrefs"] if x.get("strong", "").isdigit() and int(x["strong"]) == num]
            ids = [x["bdb"] for x in xs if x.get("bdb")]
            aug = [x.get("aug") for x in xs]
            if not suf: rel, ltier = "key_has_no_letter", "REPORTED"
            else:
                ltier = "INFERRED"
                vals = [a for a in aug if a is not None]
                rel = "same_letter" if suf in vals else ("other_letter" if vals else "no_aug")
            out["lexical_index"].append({"index_entry": xml_entry(self.src["LI"], li, lk, str(num)),
                                         "bdb": [xml_entry(self.src["BDB"], self.bdb_by_id[b], lk, b) for b in ids if b in self.bdb_by_id],
                                         "bdb_ids_not_found": [b for b in ids if b not in self.bdb_by_id],
                                         "link": {"tier": ltier, "key": lk, "xref_aug": aug, "aug_relation": rel}})
        return out

    def tbesg_named(self, r):
        named = []
        u = r["cols"][2].strip() if len(r["cols"]) > 2 else ""
        m = re.fullmatch(r"H(\d{4})([A-Za-z]?)", u)
        if m: named.append(("tbesg_uStrong", m.group(1), m.group(2), None, u))
        mean = r["cols"][7] if len(r["cols"]) > 7 else ""
        used = []
        for m in HEB_NUM.finditer(mean):
            named.append(("tbesg_meaning", m.group(1), m.group(2), m.group(3), m.group(0))); used.append(m.span())
        for m in HEB_RUN.finditer(mean):
            if not any(a <= m.start() < b for a, b in used): named.append(("tbesg_meaning", None, "", m.group(0), None))
        return named

    def as_named(self, r):
        named = []
        for h in r["heb"]:
            nums = re.findall(r"H(\d+)([A-Za-z]?)", h["n"] or "")
            if nums:
                for num, suf in nums: named.append(("abbott_smith_" + h["lang"], "%04d" % int(num), suf, h["form"] or None, h["n"]))
            else: named.append(("abbott_smith_" + h["lang"], None, "", h["form"] or None, h["n"]))
        return named

    def lemma_rows(self, words):
        s, ctx = self.src, self.ctx
        occ = {}
        sbl_lem = {}
        contested = {}  # R6: key -> refs of contested sbl tokens holding it
        for w in words:
            for k in w["lexeme_keys"]:
                occ.setdefault(k, {"rp": [], "sbl": []})[w["witness"]].append(w["ref"])
                if w["witness"] == "sbl":
                    sbl_lem.setdefault(k, {})[w["lemma"]["value"]] = w["strongs"].get("key")
            for k in w.get("contested_keys", []):
                occ.setdefault(k, {"rp": [], "sbl": []}); contested.setdefault(k, []).append(w["ref"])
        # R6 see_also (MEASURED): W1 twin pairs whose two tokens carry different keys
        byid = {w["id"]: w for w in words}
        see = {}
        for w in words:
            if w["witness"] != "sbl" or not w["twin"]["value"]: continue
            tw = byid[w["twin"]["value"]]
            for rk in tw["lexeme_keys"]:
                for sk in list(w["lexeme_keys"]) + list(w.get("contested_keys", [])):
                    if rk != sk:
                        see.setdefault(rk, {})[sk] = see.get(rk, {}).get(sk, 0) + 1
                        see.setdefault(sk, {})[rk] = see.get(sk, {}).get(rk, 0) + 1
        keys = sorted(occ, key=key_sort)
        kset = set(keys)
        # NT concordance (MEASURED) over every set A and set B file of the receipt
        ntA, ntB = {k: {} for k in keys}, {k: {} for k in keys}
        blemmas_nt = {k: {} for k in keys}
        self.A_alt_nt = {"tier": "MEASURED", "entries_with_alternative_parse": {}, "residue_tokens": {}, "alternates_with_different_number": []}
        for f in sorted((f for f in ctx.receipt["files"] if f["set"] == SET_A), key=lambda f: f["stored_as"]):
            nm = Path(f["stored_as"]).name; lab = Path(nm).stem
            parsed, pst = parse_A(ctx, nm)
            if pst["entries_with_alternative_parse"]: self.A_alt_nt["entries_with_alternative_parse"][nm] = pst["entries_with_alternative_parse"]
            if pst["residue_tokens"]: self.A_alt_nt["residue_tokens"][nm] = pst["residue_tokens"]
            for (c, v) in sorted(parsed):
                for w, nums, code, alts in parsed[(c, v)]:
                    for an, ac in alts:  # R8: listed when an alternate carries a different number
                        if an != nums: self.A_alt_nt["alternates_with_different_number"].append(
                            {"file": nm, "ref": "%s.%d.%d" % (lab, c, v), "primary": [gkey(n) for n in nums] + [code], "alternate": [gkey(n) for n in an] + [ac]})
                    for n in nums:  # first parse only (R8 scope limit)
                        k = gkey(n)
                        if k in kset: ntA[k].setdefault(lab, []).append("%s.%d.%d" % (lab, c, v))
        for f in sorted((f for f in ctx.receipt["files"] if f["set"] == SET_B), key=lambda f: f["stored_as"]):
            nm = Path(f["stored_as"]).name; lab = nm.replace("-morphgnt.txt", "")
            parsed, _ = parse_B(ctx, nm)
            for (c, v) in sorted(parsed):
                for e in parsed[(c, v)]:
                    g, kk, _ = self.blink(e["lemma"])
                    k = g if g else "lemma:" + e["lemma"]
                    if k in kset:
                        ntB[k].setdefault(lab, []).append("%s.%d.%d" % (lab, c, v))
                        blemmas_nt[k][e["lemma"]] = kk
        rows = []
        for k in keys:
            strong = k.startswith("G")
            row = {"key": k, "kind": "strongs" if strong else "sbl_lemma_unlinked"}
            if strong:
                row["headwords"] = F([first_form(r["cols"][3]) for r in self.tbesg_by_e.get(k, [])], "REPORTED", s["TBESG"], key="K_TBESG_ESTRONG")
            else:
                row["headwords"] = U("no Strong's number links this SBLGNT lemma (K_B_STRONG_TBESG_FORM, K_B_STRONG_AS_LEMMA)")
            sl = sbl_lem.get(k, {})
            row["sbl_lemmas"] = F(sorted(sl), "REPORTED", s["B"], link_keys={x: sl[x] for x in sorted(sl)})
            # R6: the sbl side links by INFERRED keys for a Strong's row; an unlinked-lemma row is keyed by MorphGNT's own lemma (REPORTED)
            ltier = "INFERRED" if strong else "REPORTED"
            row["book_occurrences"] = {"tier": "MEASURED", "how": "words rows of this book whose lexeme_keys hold the key",
                                       "rp": {"count": len(occ[k]["rp"]), "refs": occ[k]["rp"]},
                                       "sbl": {"count": len(occ[k]["sbl"]), "refs": occ[k]["sbl"], "link_tier": ltier,
                                               "contested": {"count": len(contested.get(k, [])), "refs": contested.get(k, []),
                                                             "how": "SBLGNT tokens held out of the count by the cross-witness guard G1 (R3) whose contested_keys hold this key"}}}
            bl = blemmas_nt[k]
            row["nt_occurrences"] = {"tier": "MEASURED",
                "A": {"how": "set A entries carrying this Strong's number, every file of set A" if strong else "not applicable: the key is no Strong's number",
                      "total": sum(len(v) for v in ntA[k].values()),
                      "by_book": {b: {"count": len(v), "refs": v} for b, v in sorted(ntA[k].items())}},
                "B": {"how": ("set B words whose lemma links to this key by K_B_STRONG_TBESG_FORM or K_B_STRONG_AS_LEMMA, every file of set B" if strong
                              else "set B words whose lemma is exactly this unlinked lemma, every file of set B"),
                      "link_tier": ltier,
                      "lemmas": {x: bl[x] for x in sorted(bl)},
                      "total": sum(len(v) for v in ntB[k].values()),
                      "by_book": {b: {"count": len(v), "refs": v} for b, v in sorted(ntB[k].items())}}}
            lex = {"abbott_smith": [], "tbesg": [], "lsj": []}
            named, heb_keys = [], set()
            m = re.fullmatch(r"G(\d+)", k)
            as_hits = [(r, suf, "K_AS_STRONG", "G%d%s" % (int(m.group(1)), suf)) for r, suf in self.as_by_num.get(int(m.group(1)), [])] if m else []
            if not as_hits:
                forms = set(nfc(x) for x in (row["headwords"]["value"] or [])) | set(nfc(x) for x in sl)
                for f in sorted(forms):
                    for r in self.as_unnumbered.get(f, []): as_hits.append((r, "", "K_AS_LEMMA_UNNUMBERED", r["lemma"]))
            seen, as_rs = set(), []
            for r, suf, kk, matched in sorted(as_hits, key=lambda x: x[0]["offset"]):
                if r["offset"] in seen: continue
                seen.add(r["offset"]); as_rs.append(r)
                e = xml_entry(s["AS"], r, kk, matched)
                if suf: e["strong_suffix"] = suf
                lex["abbott_smith"].append(e)
            row_forms = {}
            for r in as_rs:
                for nb, num, suf, form, raw_n in self.as_named(r):
                    if num and form: row_forms.setdefault(nfc(form), {}).setdefault(int(num), set()).add(suf)  # R12: letter kept
            for r in as_rs: named += self.hebrew_named(s["AS"], r, self.as_named(r), row_forms)
            for r in (self.tbesg_by_e.get(k, []) if strong else []):
                lex["tbesg"].append(tsv_entry(s["TBESG"], r, "K_TBESG_ESTRONG", k))
                named += self.hebrew_named(s["TBESG"], r, self.tbesg_named(r), row_forms)
            for sid, r in (self.lsj_by_e.get(k, []) if strong else []):
                lex["lsj"].append(tsv_entry(sid, r, "K_LSJ_ESTRONG", k))
            row["lexicon"] = lex
            if not lex["abbott_smith"]: row["lexicon_unresolved_abbott_smith"] = U("no Abbott-Smith entry by K_AS_STRONG or K_AS_LEMMA_UNNUMBERED")
            if not lex["tbesg"]: row["lexicon_unresolved_tbesg"] = U("no TBESG row by K_TBESG_ESTRONG" if strong else "no Strong's key")
            if not lex["lsj"]: row["lexicon_unresolved_lsj"] = U("no TFLSJ row by K_LSJ_ESTRONG" if strong else "no Strong's key")
            for it in named:
                if it.get("resolved_to"): heb_keys.add(it["resolved_to"])
            row["hebrew"] = {"named": named, "entries": {hk: self.heb_entries(hk) for hk in sorted(heb_keys)}}
            row["see_also"] = {"tier": "MEASURED", "how": "W1 twin pairs of this book in which one token carries this key and its twin a different key (an SBLGNT token's keys are its lexeme_keys and contested_keys); pairs = number of such twin pairs",
                               "keys": [{"key": x, "pairs": see[k][x]} for x in sorted(see.get(k, {}), key=key_sort)]}
            rows.append(row)
        return rows

    def corroborate_b(self, words):
        """MEASURED: compare the set B decode (README, REPORTED; case V ASSUMED) with set A's TEGMC decode where RP and SBLGNT verse keys are identical."""
        by = {}
        for w in words: by.setdefault((w["witness"], w["ref"]), []).append(w)
        els = ["part_of_speech", "person", "tense", "voice", "mood", "case", "number", "gender", "degree"]
        res = {e: {"compared": 0, "equal": 0, "one_side_absent": 0, "both_present_unequal": 0, "pairs": {}} for e in els}
        vc = tc = 0
        for (wit, ref), ws in by.items():
            if wit != "rp": continue
            sb = by.get(("sbl", ref))
            if not sb: continue
            a = [w for w in ws if w["aligned"]["value"]]; b = [w for w in sb if w["aligned"]["value"]]
            if len(a) != len(ws) or len(b) != len(sb) or [norm(w["token"]) for w in a] != [norm(w["token"]) for w in b]: continue
            vc += 1
            for x, y in zip(a, b):
                da, db = x["parse_decoded"]["value"] or {}, dict(y["parse_decoded"]["value"] or {})
                db.update({nm: el["value"] for nm, el in y["parse_decoded"].get("assumed_elements", {}).items()})
                tc += 1
                for e in els:
                    va = da.get(e) if e != "mood" else (da.get("mood") or da.get("form"))
                    if e == "degree": va = da.get("extra") if da.get("extra") in ("Comparative", "Superlative") else None
                    vb = db.get(e)
                    if va is None and vb is None: continue
                    res[e]["compared"] += 1
                    ca = (va or "").replace("2nd ", "").split(" ")[0] if e in ("tense", "voice") else va
                    if ca is not None and vb is not None and ca.casefold() == vb.casefold(): res[e]["equal"] += 1
                    else:
                        res[e]["one_side_absent" if (va is None or vb is None) else "both_present_unequal"] += 1
                        p = "%s | %s" % (va, vb); res[e]["pairs"][p] = res[e]["pairs"].get(p, 0) + 1
        for e in els:
            res[e]["top_disagreements"] = [[p, n] for p, n in sorted(res[e]["pairs"].items(), key=lambda x: (-x[1], x[0]))[:8]]
            del res[e]["pairs"]
        return {"tier": "MEASURED", "verses_compared": vc, "tokens_compared": tc,
                "rule": "verses whose RP and SBLGNT staged tokens are all aligned and have identical N1 keys in order; token k of RP (set A, TEGMC decode) against token k of SBLGNT (set B, README decode K_B_DECODE_README plus the ASSUMED case V). For comparison only: tense drops '2nd ' and voice keeps its first word on the set A side; set A mood is TEGMC Mood or else Form; set A degree is TEGMC Extra when Comparative or Superlative; the two values are compared after casefold (the README's labels are lower case, TEGMC's capitalised). Pair strings are 'set A value | set B value', as written.",
                "per_element": res}


def write_lines(path, rows):
    data = ("".join(jline(r) + "\n" for r in rows)).encode("utf-8")
    path.write_bytes(data)
    return sha(data), len(rows)

def build(ctx, outdir):
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    L = Layer(ctx)
    words = L.words()
    lemmas = L.lemma_rows(words)
    corro = L.corroborate_b(words)
    cand, cand_sha = ctx.candidates()
    b = ctx.book.lower()
    wname, lname = "%s_words.v1.jsonl" % b, "%s_lemmas.v1.jsonl" % b
    wsha, wn = write_lines(outdir / wname, words)
    lsha, ln = write_lines(outdir / lname, lemmas)
    cov = coverage(words, lemmas)
    tool_bytes = Path(__file__).read_bytes()
    lic = []
    for setname, sd in sorted(cand["sets"].items()):
        att = sorted({"%s at commit %s" % (f["repo"], f["commit"]) for f in sd["files"]})
        lic.append({"set": setname, "license_as_recorded": sd["license"], "what_as_recorded": sd["what"],
                    "attribution_constructed": "Data from " + "; ".join(att) + " (" + sd["license"] + ")"})
        if any(Path(f.get("stored_as", f.get("path", ""))).name == L.B_name or f.get("repo") == ctx.rec[L.B_name]["repo"] for f in sd["files"]):
            # R9: the README's own citation line, copied by code, joins set B's attribution
            lic[-1]["attribution_citation_from_readme"] = {"value": L.btab["citation_line"], "tier": "REPORTED", "src": L.src["README_B"]}
    own = {}
    for k in ("TBESG", "TEGMC", "LSJ0", "LSJX", "TBESH"):
        line = next((l.strip().strip("\t").strip() for l in ctx.text(LEX[k]).split("\n") if "Data created by" in l), None)
        own[LEX[k]] = line
    sources = []
    for nm in sorted(ctx.used):
        f = ctx.used[nm]
        sources.append({"file": nm, "set": f["set"], "repo": f["repo"], "commit": f["commit"], "path": f["path"],
                        "stored_as": f["stored_as"], "size": f["size"], "sha256_raw_receipt": f["sha256_raw"],
                        "verified": "size and raw sha256 equal the receipt (MEASURED at read)", **({"receipt": f["receipt"]} if f.get("receipt") else {})})
    unused = sorted(set(ctx.rec) - set(ctx.used))
    a_codes = sorted(L.codes_seen["A"]); b_codes = sorted(L.codes_seen["B"])
    sbl = [w for w in words if w["witness"] == "sbl" and w["aligned"]["value"]]
    # R3: contested pairs (MEASURED)
    cp = {}
    for w in sbl:
        if w.get("contested_keys"):
            a, b = [x for x in w["strongs"]["candidates"] if x["side"].startswith("set A")][0], [x for x in w["strongs"]["candidates"] if x["side"].startswith("SBLGNT")][0]
            cp.setdefault((a["number"], b["number"], b["key"]), []).append(w["id"])
    contested = {"tier": "MEASURED", "rule": "G1 (see normalisation)", "tokens": sum(len(v) for v in cp.values()), "pairs_distinct": len(cp),
                 "pairs": [{"rp_twin_number": a, "sbl_form_key_number": b, "sbl_form_key": kk, "count": len(v), "tokens": v}
                           for (a, b, kk), v in sorted(cp.items(), key=lambda x: (-len(x[1]), x[0]))]}
    hom = [w for w in sbl if w["strongs"].get("homograph_in_abbott_smith")]
    # R9: characters of the book's set B codes outside the README's lists (MEASURED), and the case V corroboration
    outside, pos_out = {}, {}
    for w in sbl:
        pz, pa = w["parse_code"]["value"].split(" ")
        if pz not in L.btab["pos"]: pos_out[pz] = pos_out.get(pz, 0) + 1
        for (nm, tb), ch in zip(L.btab["slots"], pa):
            if ch != "-" and ch not in tb: outside.setdefault(nm, {})[ch] = outside.get(nm, {}).get(ch, 0) + 1
    av = {}
    for w in sbl:
        for nm, el in w["parse_decoded"].get("assumed_elements", {}).items():
            av.setdefault(nm, {"tokens": [], "twin_values": {}})
            av[nm]["tokens"].append(w["id"]); tv = el["corroboration"]["twin_value"]
            av[nm]["twin_values"][str(tv)] = av[nm]["twin_values"].get(str(tv), 0) + 1
    # R11/D1: the undecoded set A codes, their tokens, and TEGMC lines related to them (not a decode)
    tl = ctx.text(LEX["TEGMC"]).split("\n")
    und = {}
    for c in a_codes:
        if L.codes_seen["A"][c]: continue
        rel = [{"line": i + 1, "first_field": l.split("\t")[0].strip()} for i, l in enumerate(tl)
               if l.split("\t")[0].strip() == c or l.split("\t")[0].strip().endswith("-" + c)]
        und[c] = {"tokens": [w["id"] for w in words if w["witness"] == "rp" and (w["parse_code"]["value"] == c or
                             any(ap["parse_code"]["value"] == c for ap in (w.get("alternative_parses") or {}).get("value", [])))],
                  "parse_decoded": "value null, tier UNRESOLVED, why 'no staged file decodes this code', evidence UNAVAILABLE",
                  "related_lines_not_a_decode": rel}
    rp_alt = [w["id"] for w in words if w["witness"] == "rp" and w.get("alternative_parses")]
    book_table ={b: {"witness_sha256": BOOKS[b]["witness_sha256"], "tier": BOOKS[b].get("witness_sha256_tier"),
                      "source": BOOKS[b].get("witness_sha256_source"), "align_sha256": BOOKS[b].get("align_sha256")} for b in sorted(BOOKS)}
    manifest = {
        "schema": "m8_lexical_layer_manifest.v1", "book": ctx.book, "built_by": {"tool": "lexical_layer.py", "tool_sha256": sha(tool_bytes), "attempt": ATTEMPT,
                                                                                 "revises": PARENT, "revision_ruling": RULING, "revision_ruling_round_2": RULING_2},
        "deterministic": "no clock, no randomness; rows sorted; JSON with ensure_ascii false and compact separators; U+2028, U+2029 and U+0085 escaped; LF only; UTF-8",
        "products": [
            {"file": wname, "sha256": wsha, "rows": wn, "how": "one row per whitespace token (T1) of each staged witness of the book, RP then SBLGNT, in file order; fields carry value, tier, src and key"},
            {"file": lname, "sha256": lsha, "rows": ln, "how": "one row per lexeme key met in the words rows (G-number, or lemma:<form> for an SBLGNT lemma no key links); occurrences MEASURED; lexicon entries whole with byte offset, length and sha256 of the stored text"}],
        "sha256_basis": "sha256 of the product file's bytes, which are LF-only (no CR byte is ever written)",
        "receipt": {"file": RECEIPT_NAME, "sha256": RECEIPT_SHA256}, "receipt_F": {"file": RECEIPT_F_NAME, "sha256": RECEIPT_F_SHA256},
        "candidates": {"file": ctx.cand_path.name, "sha256": cand_sha},
        "book_table": {"tier": "as stated per book", "books": book_table,
                       "note": "witness digests by which the tool fails closed; a REPORTED pin was not measured by this tool's author, and the tool still compares it with disk at every read"},
        "witnesses": L.wit_meta, "sources_used": sources,
        "sources_not_used": [{"file": n, "set": ctx.rec[n]["set"], "why": ("no tagged Hebrew text is staged, so Hebrew morphology codes are never met" if "TEHMC" in n
                                                                            else "not needed by this book's products")} for n in unused],
        "source_ids": L.src, "keys": KEYS, "normalisation": NORMALISATION, "conversion_rules": CONVERSION,
        "tiers": {"MEASURED": "computed by this tool over the pinned files", "REPORTED": "copied from the named file (a lexicon entry, parsing code, lemma, gloss, a Strong's number that set A or a lexicon itself states)",
                  "INFERRED": "a link made by a declared deterministic key from claims of the named tier, with the key and its inputs named (R4, R10, R13): every Strong's number on an SBLGNT word, the set A suffix-rule decode, Hebrew links by a form key; an INFERRED link may point a reader to an entry, it carries no meaning claim alone",
                  "UNRESOLVED": "no deterministic key links the two sources, or two keys disagree (contested); nothing is guessed",
                  "ASSUMED": "used once: the set B case value V, which the staged README's case list does not include (see b_decode.assumed)"},
        "b_decode": {"tier": "REPORTED", "src": L.src["README_B"], "key": "K_B_DECODE_README",
                     "table": {"pos": L.btab["pos"], "slots": [[n, t] for n, t in L.btab["slots"]]},
                     "basis": "copied by code from the staged MorphGNT README (receipt F): its part-of-speech list, and its eight parsing elements listed in order; the tool reads parse-code position k as the README's k-th element",
                     "characters_outside_lists": {"tier": "MEASURED", "how": "this book's set B parse codes: characters other than '-' that the README's list for their position does not hold", "by_element": outside, "part_of_speech_codes": pos_out},
                     "assumed": {"tier": "ASSUMED", "key": "K_B_DECODE_CASE_V_ASSUMED", "values": ASSUMED_B,
                                 "tokens": {nm: v["tokens"] for nm, v in sorted(av.items())},
                                 "corroboration": {"tier": "MEASURED", "how": "the same element in each token's W1 twin's set A decode (TEGMC); counts by value", "by_element": {nm: v["twin_values"] for nm, v in sorted(av.items())}}},
                     "corroboration": corro},
        "alignment": {"tier": "MEASURED", "rule": "V1 under N1 and T1", "A": L.A_stats, "B": L.B_stats, "rp": L.align["rp"], "sbl": L.align["sbl"]},
        "twins": L.twins,
        "cross_witness_contested": contested,
        "homograph_in_abbott_smith": {"tier": "MEASURED", "how": "SBLGNT tokens whose MorphGNT lemma (NFC) equals an Abbott-Smith lemma part that carries a '_<digits>' homograph suffix (R1, R4)",
                                      "abbott_smith_lemma_parts_with_suffix": len(L.as_suffixed_raw), "tokens": len(hom),
                                      "lemmas": sorted({w["lemma"]["value"] for w in hom})},
        "set_A_alternates": {"tier": "MEASURED", "rule": "R8: further '<numbers> {code}' groups after a set A entry are alternative parses (REPORTED, src set A); the first group stays primary",
                             "book_entries_with_alternative_parse": L.A_stats["entries_with_alternative_parse"], "book_rows": rp_alt,
                             "nt": L.A_alt_nt},
        "parse_codes": {"A_distinct": len(a_codes), "A_undecoded": [c for c in a_codes if not L.codes_seen["A"][c]],
                        "A_decoded_by_suffix_rule": [c for c in a_codes if L.codes_seen["A"][c] == "K_A_DECODE_TEGMC_SUFFIX"],
                        "A_undecoded_tokens": sum(1 for w in words if w["witness"] == "rp" and w["parse_code"]["tier"] == "REPORTED" and w["parse_decoded"]["tier"] == "UNRESOLVED"),
                        "A_undecoded_detail": und,
                        "A_undecoded_declaration": {"selftest_flags": " ".join("--accept-undecoded %s" % c for c in sorted(und) if c in D1_ACCEPTED),
                                                    "codes_accepted_by_D1": list(D1_ACCEPTED), "undecoded_codes_not_covered_by_D1": [c for c in sorted(und) if c not in D1_ACCEPTED],
                                                    "by": "decision D1 of %s (%s): the gap is accepted for install by declaration; the strict selftest keeps failing without it" % (RULING["file"], RULING["execution_id"])},
                        "B_distinct": len(b_codes), "B_not_decodable": [c for c in b_codes if not L.codes_seen["B"][c]],
                        "TEGMC_duplicate_codes": L.tegmc_dups},
        "coverage": cov,
        "hebrew_bridge": hebrew_bridge(lemmas),  # S4 (and S2's case lists)
        "licences": lic, "source_own_attribution_lines": own,
        "licence_notes": ["Set B's morphology and lemmatisation are recorded as CC BY-SA 3.0: the words rows of the SBLGNT witness, the sbl_lemmas fields and the set B concordance carry set B data, so their share-alike terms travel with them (INFERRED from the recorded licence; a licence question for the owner, not a legal opinion).",
                          "STEPBible files are recorded as CC BY 4.0: attribution to STEPBible.org (Tyndale House Cambridge, per each file's own line copied above) travels with every TBESG, TEGMC, TFLSJ and TBESH text."],
        "scope_limits": [
            "No tagged Hebrew Old Testament text and no Septuagint text were downloaded: Old Testament usage reaches this layer only through the lexicons' own references (Abbott-Smith's LXX notes, TBESG's 'in LXX for' notes, LSJ and BDB citations), REPORTED, never measured.",
            "Moulton-Milligan (papyri) was UNAVAILABLE (no open structured copy); period usage rests on LSJ (set D) alone.",
            "Set B's parse codes are decoded from the staged MorphGNT README (REPORTED, receipt F, labels copied by code); the README's case list has no V, so case V alone is decoded by a declared ASSUMED rule, kept apart in each such field with its RP twin's decode (see b_decode.assumed).",
            "The New Testament concordance counts set A words by Strong's number and set B words by lemma linked by a declared key; set B words whose lemma no key links are counted only under their own unlinked lemma.",
            "The set A concordance counts the first parse of each entry only; alternative parses are recorded on the words rows (alternative_parses) and counted in set_A_alternates (R8).",
            "Every Strong's number on an SBLGNT word is INFERRED (a join of REPORTED claims by a declared key), never REPORTED; where it differs from its W1 twin's set A number it is UNRESOLVED (contested) with both candidates, and no single gloss is shown (R3, R4).",
            "The two concordance sides number words differently: set A by the number set A gives, set B by the form keys only (INFERRED links). The cross-witness guard and K_B_STRONG_RP_TWIN need an RP twin, which exists only for this book's staged witnesses, so the set B New Testament counts are neither guarded nor twin-linked. Neither total is 'the word's New Testament count'; each row's see_also names the other side's key for the same tokens (R6).",
            "Book labels in the concordance are each set's own file-name labels (set A file stem; set B file name without '-morphgnt.txt'); the tool pairs no set A book with a set B book.",
            "A lemma or Strong's number is filled only by the declared keys; where none applies the field is UNRESOLVED with the candidates the keys met.",
            "Hebrew links follow only numbers and forms named by Abbott-Smith (foreign elements in Hebrew or Aramaic) and by TBESG (uStrong column, H-numbers and Hebrew-script words in the meaning column); TFLSJ is not searched for Hebrew.",
            "Glosses and definitions are the lexicons' words (REPORTED); the layer writes no gloss of its own. A gloss reached through an INFERRED link (any SBLGNT word's number) is the lexicon's word for that number, shown with the link's tier, never as the word's REPORTED meaning.",
            "LexicalIndex is linked by digits only (only an xref strong attribute made of digits alone is joined; one that is not digits alone joins nothing). Under a lettered Hebrew key (either case) the LexicalIndex and BDB link is INFERRED (K_HEB_LEXINDEX_DIGITS): each element's link copies the xref aug values and states their relation to the key's letter, and entries of another aug letter are kept and marked (aug_relation 'other_letter'), never dropped; no letter convention between LexicalIndex and TBESH is assumed. Upper-case lettered numbers take the TBESH rows of the uStrong column (K_HEB_USTRONG_TBESH), every such row kept in file order, the row whose dStrong identifier equals the number marked (S1, S3, S4).",
        ],
    }
    mb = (json.dumps(manifest, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    (outdir / "MANIFEST.v1.json").write_bytes(mb)
    print(json.dumps({"book": ctx.book, "words": [wname, wn, wsha], "lemmas": [lname, ln, lsha], "manifest_sha256": sha(mb),
                      "alignment": {w: {x: L.align[w][x] for x in ("verses_equal", "verses_differ", "tokens_aligned", "tokens_total")} for w in ("rp", "sbl")}}, ensure_ascii=False))
    return manifest

def coverage(words, lemmas):
    c = {"tier": "MEASURED"}
    for wit in ("rp", "sbl"):
        ws = [w for w in words if w["witness"] == wit]
        d = {"tokens": len(ws), "aligned": sum(w["aligned"]["value"] for w in ws)}
        for f in ("lemma", "strongs", "parse_decoded"):
            t = {}
            for w in ws:
                k = "%s%s" % (w[f]["tier"], (" " + w[f]["key"]) if w[f].get("key") else "")
                t[k] = t.get(k, 0) + 1
            d[f] = dict(sorted(t.items()))
        c[wit] = d
    hn, ht = {}, {}
    for r in lemmas:
        for it in r["hebrew"]["named"]:
            k = "%s %s" % (it["status"], it.get("key") or "-")
            hn[k] = hn.get(k, 0) + 1
            t = "%s %s" % (it["tier"], it.get("key") or "-")
            ht[t] = ht.get(t, 0) + 1
    c["lemmas"] = {"rows": len(lemmas), "strongs_rows": sum(r["kind"] == "strongs" for r in lemmas),
                   "unlinked_sbl_lemma_rows": sum(r["kind"] != "strongs" for r in lemmas),
                   "with_abbott_smith": sum(bool(r["lexicon"]["abbott_smith"]) for r in lemmas),
                   "with_tbesg": sum(bool(r["lexicon"]["tbesg"]) for r in lemmas),
                   "with_lsj": sum(bool(r["lexicon"]["lsj"]) for r in lemmas),
                   "hebrew_named_items": dict(sorted(hn.items())), "hebrew_named_by_tier": dict(sorted(ht.items())),
                   "hebrew_named_resolved": sum(v for k, v in hn.items() if k.startswith("RESOLVED")),
                   "hebrew_named_unresolved": sum(v for k, v in hn.items() if k.startswith("UNRESOLVED")),
                   "hebrew_entries_distinct_keys": len({hk for r in lemmas for hk in r["hebrew"]["entries"]})}
    return c

def hebrew_bridge(lemmas):
    """S4: counts (MEASURED) of named Hebrew items by key and of lexical_index links by tier, key and aug_relation;
    S2: every item that stores no TBESH row is listed."""
    by_key, per_el, pairs, ust, no_row, no_cell, without = {}, {}, {}, {}, [], [], 0
    for r in lemmas:
        for it in r["hebrew"]["named"]:
            k = "%s %s %s" % (it["status"], it["tier"], it.get("key") or "-")
            by_key[k] = by_key.get(k, 0) + 1
            if it.get("no_tbesh_row"): no_row.append({"row": r["key"], "named_strong": it["named_strong"], "resolved_to": it.get("resolved_to")})
            if it.get("letter_in_no_tbesh_estrong_or_ustrong"): no_cell.append({"row": r["key"], "named_strong": it["named_strong"]})
        for hk, ent in r["hebrew"]["entries"].items():
            if re.fullmatch(r"H\d+[A-Z]", hk):
                ust[hk] = {"rows": len(ent["tbesh"]), "dstrong_id_equals_named": sum(bool(e["dstrong_id_equals_named"]["value"]) for e in ent["tbesh"])}
            for li in ent["lexical_index"]:
                if "link" not in li: without += 1; continue
                lk = li["link"]
                t = "%s %s %s" % (lk["tier"], lk["key"], lk["aug_relation"])
                per_el[t] = per_el.get(t, 0) + 1
                pairs.setdefault(t, set()).add((hk, li["index_entry"]["byte_offset"]))
    return {"tier": "MEASURED",
            "named_items_by_status_tier_key": dict(sorted(by_key.items())),
            "lexical_index_links": {"how": "per lemma row element, and distinct (hebrew key, LexicalIndex entry) pairs, by link tier, key and aug_relation",
                                    "per_lemma_row_element": dict(sorted(per_el.items())),
                                    "distinct_key_entry_pairs": {t: len(v) for t, v in sorted(pairs.items())},
                                    "elements_without_link": without},
            "ustrong_keys": {"how": "upper-case lettered keys: TBESH rows stored by K_HEB_USTRONG_TBESH, and how many have dstrong_id_equals_named true",
                             "keys": len(ust), "rows": sum(v["rows"] for v in ust.values()), "by_key": dict(sorted(ust.items()))},
            "no_tbesh_row_items": no_row, "letter_in_no_tbesh_estrong_or_ustrong_items": no_cell}


# ---- reading products (verse, lemma)
def load_products(ctx, pdir):
    pdir = Path(pdir) if pdir else ctx.home
    man = json.loads((pdir / "MANIFEST.v1.json").read_bytes().decode("utf-8"))
    if man.get("book") != ctx.book: die("products in %s are for book %r, not %r" % (pdir, man.get("book"), ctx.book))
    out = {}
    for p in man["products"]:
        b = (pdir / p["file"]).read_bytes()
        if sha(b) != p["sha256"]: die("product %s sha256 differs from its MANIFEST entry" % p["file"])
        out[p["file"]] = b
    return man, out

def parse_ref(ref, book):
    m = re.fullmatch(r"(?:%s\.)?(\d+)[.:](\d+)" % re.escape(book), ref.strip())
    if not m: die("REF must look like %s.13.1, 13.1 or 13:1" % book)
    return int(m.group(1)), int(m.group(2))

def short(s, n=160):
    s = s or ""
    return s if len(s) <= n else s[:n] + " ... [shortened for display; the full text is in the product]"

def cmd_verse(ctx, ref, pdir):
    man, prods = load_products(ctx, pdir)
    c, v = parse_ref(ref, ctx.book)
    b = ctx.book.lower()
    ws = [json.loads(l) for l in prods["%s_words.v1.jsonl" % b].decode("utf-8").split("\n") if l and ('"ref":"%s.%d.%d"' % (ctx.book, c, v)) in l]
    ws = [w for w in ws if ref_sort(w["ref"])[1:] == (c, v)]
    keys = {k for w in ws for k in list(w["lexeme_keys"]) + list(w.get("contested_keys", []))}
    gl = {}
    for l in prods["%s_lemmas.v1.jsonl" % b].decode("utf-8").split("\n"):
        if not l: continue
        k = json.loads(l[:l.index(',"kind"')] + "}")["key"]
        if k in keys:
            r = json.loads(l)
            gl[k] = [(e["columns"].get("gloss"), e["columns"].get("dStrong")) for e in r["lexicon"]["tbesg"]]
    if not ws: print("no words rows for %s.%d.%d in either witness" % (ctx.book, c, v)); return
    print("%s.%d.%d  (tiers: MEASURED computed here; REPORTED copied from the named source; INFERRED joined by the named declared key; ASSUMED the set B case value V only; UNRESOLVED no key, or contested)" % (ctx.book, c, v))
    def glosses(k): return " / ".join("%s (%s)" % (gloss, d.strip() if d else k) for gloss, d in gl.get(k, [])) or "-"
    for wit in ("rp", "sbl"):
        sub = [w for w in ws if w["witness"] == wit]
        print("== %s: %d tokens" % (wit, len(sub)))
        for w in sub:
            lm, pd, st = w["lemma"], w["parse_decoded"], w["strongs"]
            dec = ", ".join("%s=%s" % kv for kv in (pd["value"] or {}).items()) if pd["value"] else "-"
            asm = "".join(" + %s=%s [%s %s]" % (nm, el["value"], el["tier"], el["key"]) for nm, el in pd.get("assumed_elements", {}).items())
            # R7: tier and key beside every number and gloss; a contested token shows both candidates and never one gloss alone
            print("[%d] %s | lemma %s [%s %s%s] | strongs %s [%s %s] | %s [%s%s%s]%s" % (
                w["index"], w["token"], lm["value"], lm["tier"], lm.get("src", ""), (" " + lm["key"]) if lm.get("key") else "",
                ",".join(st["value"] or []) or "-", st["tier"], st.get("key") or st.get("why", ""),
                (w["parse_code"]["value"] or "-") + " = " + dec, pd["tier"], (" " + pd["src"]) if pd.get("src") else "", (" " + pd["key"]) if pd.get("key") else "", asm))
            if w.get("contested_keys"):
                print("     gloss: CONTESTED, no single gloss; candidates: " + " | ".join(
                    "%s %s [candidate %s by %s%s; gloss text from the C:TBESG gloss column of %s]" % (
                        cd["number"], glosses(cd["number"]), cd["tier"], cd["key"], (" via W1 twin " + cd["twin"]) if cd.get("twin") else "", cd["number"])
                    for cd in st["candidates"]))
            elif w["lexeme_keys"] and gl.get(w["lexeme_keys"][0]):
                print("     gloss: %s [link %s by %s; gloss text %s C:TBESG gloss column]" % (
                    " / ".join(glosses(k) for k in w["lexeme_keys"]), st["tier"], st.get("key", ""), "REPORTED"))
            else:
                print("     gloss: - [UNRESOLVED: no lemma row with a TBESG gloss for %s]" % (",".join(w["lexeme_keys"]) or "this token"))

def cmd_lemma(ctx, key, pdir):
    man, prods = load_products(ctx, pdir)
    b = ctx.book.lower()
    q = key.strip()
    m = re.fullmatch(r"[Gg]?(\d+)", q)
    want = gkey(m.group(1)) if m else q
    hit = None
    for l in prods["%s_lemmas.v1.jsonl" % b].decode("utf-8").split("\n"):
        if not l: continue
        r = json.loads(l)
        forms = {nfc(x) for x in (r["headwords"]["value"] or [])} | {nfc(x) for x in r["sbl_lemmas"]["value"]}
        if r["key"] == want or ("lemma:" + q) == r["key"] or (not m and nfc(q) in forms): hit = r; break
    if not hit: print("no lemma row for %r" % key); return
    r = hit
    print("KEY %s (%s)  headwords %s [%s]  SBLGNT lemmas %s [REPORTED %s]" % (r["key"], r["kind"], r["headwords"]["value"], r["headwords"]["tier"], r["sbl_lemmas"]["value"], r["sbl_lemmas"]["src"]))
    bo = r["book_occurrences"]
    # R7: tier and key beside every number
    print("rp occurrences in %s [MEASURED count; numbers REPORTED by set A, K_A_STRONG]: %d  %s" % (ctx.book, bo["rp"]["count"], " ".join(bo["rp"]["refs"])))
    print("sbl occurrences in %s [MEASURED count over %s links]: %d  %s" % (ctx.book, bo["sbl"].get("link_tier", "?"), bo["sbl"]["count"], " ".join(bo["sbl"]["refs"])))
    ct = bo["sbl"].get("contested", {"count": 0, "refs": []})
    print("sbl contested in %s [MEASURED; held out of the count, UNRESOLVED]: %d  %s" % (ctx.book, ct["count"], " ".join(ct["refs"])))
    sa = r.get("see_also", {}).get("keys", [])
    print("see also [MEASURED from W1 twin pairs]: %s" % (", ".join("%s (%d pairs)" % (x["key"], x["pairs"]) for x in sa) or "-"))
    for side in ("A", "B"):
        nt = r["nt_occurrences"][side]
        print("NT set %s [MEASURED count%s] total %d (%s): %s" % (side, (" over %s links" % nt["link_tier"]) if nt.get("link_tier") else "", nt["total"], nt["how"], ", ".join("%s %d" % (k, v["count"]) for k, v in nt["by_book"].items())))
        refs = [x for v in nt["by_book"].values() for x in v["refs"]]
        print("  refs: %s%s" % (" ".join(refs[:40]), (" ... [%d more; shortened for display, full list in the product row]" % (len(refs) - 40)) if len(refs) > 40 else ""))
    for lx in ("abbott_smith", "tbesg", "lsj"):
        for e in r["lexicon"][lx]:
            print("---- %s [REPORTED %s, key %s, matched %s, bytes %d+%d, sha256 %s]" % (lx, e["src"], e["key"], e["matched"], e["byte_offset"], e["byte_length"], e["sha256"]))
            print(e.get("text_plain") if "text_plain" in e else ("%s\n%s" % (" | ".join("%s=%s" % kv for kv in e["columns"].items()), e["meaning_plain"])))
    hn = r["hebrew"]["named"]
    print("---- Hebrew named: %d (resolved %d, unresolved %d)" % (len(hn), sum(i["status"] == "RESOLVED" for i in hn), sum(i["status"] != "RESOLVED" for i in hn)))
    for it in hn:
        print("  %s: strong %s form %s -> %s %s [%s %s %s]%s" % (it["named_by"], it["named_strong"], it["named_form"], it["status"], it.get("resolved_to") or "",
              it["tier"], it.get("key") or it.get("why", ""), it.get("src", ""), " ambiguous_by_letter" if it.get("ambiguous_by_letter") else ""))
    for hk, ent in r["hebrew"]["entries"].items():
        for e in ent["tbesh"]:
            # S5: a row stored by K_HEB_USTRONG_TBESH shows its key and dstrong_id_equals_named
            xk = (" key %s, dstrong_id_equals_named %s [MEASURED]," % (e["key"], e["dstrong_id_equals_named"]["value"])) if e["key"] == "K_HEB_USTRONG_TBESH" else ""
            print("  [%s TBESH REPORTED%s bytes %d+%d] %s | %s" % (hk, xk, e["byte_offset"], e["byte_length"], e["columns"].get("gloss"), e["meaning_plain"]))
        for li in ent["lexical_index"]:
            # S5: link tier, key and aug_relation on the header line of every LexicalIndex and BDB entry
            lk = li["link"]
            ln = "link %s by %s, aug_relation %s" % (lk["tier"], lk["key"], lk["aug_relation"])
            ie = li["index_entry"]
            print("  [%s LexicalIndex: %s; entry bytes %d+%d REPORTED %s; xref_aug %s]" % (hk, ln, ie["byte_offset"], ie["byte_length"], ie["src"], lk["xref_aug"]))
            for e in li["bdb"]: print("  [%s BDB id %s: %s; entry bytes %d+%d REPORTED %s] %s" % (hk, e["matched"], ln, e["byte_offset"], e["byte_length"], e["src"], e["text_plain"]))


# ---- selftest
def selftest(ctx, workdir, accept_undecoded=None):
    wd = Path(workdir); wd.mkdir(parents=True, exist_ok=True)
    checks, findings = [], []
    def check(name, ok, detail=None):
        checks.append({"check": name, "result": "PASS" if ok else "FAIL", "detail": detail})
    # 1 digests
    bad = []
    for nm in sorted(ctx.rec):
        try: ctx.staged(nm)
        except SystemExit as e: bad.append(str(e))
    check("receipt self-digest and every staged file's size and raw sha256 equal the receipt", not bad, {"files": len(ctx.rec), "bad": bad})
    _, cs = ctx.candidates(); check("candidates file sha256 equals the receipt's candidates_sha256", True, cs)
    for w in ("rp", "sbl"):
        _, meta = ctx.witness(w); check("%s witness sha256 equals the pinned value" % w, True, meta)
    src = Path(__file__).read_text(encoding="utf-8")
    typed = [hex(ord(ch)) for ch in src if "\u0370" <= ch <= "\u03ff" or "\u1f00" <= ch <= "\u1fff" or "\u0590" <= ch <= "\u05ff" or "\ufb1d" <= ch <= "\ufb4f"]
    check("this tool's source holds no Greek or Hebrew code point", not typed, len(typed))
    # 2 two builds
    m1 = build(Ctx(ctx.book, ctx.home), wd / "build1"); m2 = build(Ctx(ctx.book, ctx.home), wd / "build2")  # fresh contexts: a manifest lists only what its own build read
    names = [p["file"] for p in m1["products"]] + ["MANIFEST.v1.json"]
    same = {n: (wd / "build1" / n).read_bytes() == (wd / "build2" / n).read_bytes() for n in names}
    check("two builds give identical bytes", all(same.values()), same)
    # 3 LF / UTF-8
    lf = {}
    for n in names:
        b = (wd / "build1" / n).read_bytes()
        ok = b"\r" not in b and b.endswith(b"\n")
        try: t = b.decode("utf-8")
        except UnicodeDecodeError: ok = False; t = ""
        if n.endswith(".jsonl"): ok = ok and all(json.loads(l) is not None for l in t.split("\n")[:-1]) and len(t.splitlines()) == len(t.split("\n")) - 1
        lf[n] = ok
    check("every product line is LF, UTF-8, and each jsonl line is one JSON value (splitlines agrees)", all(lf.values()), lf)
    man, prods = load_products(ctx, wd / "build1")
    check("products match their MANIFEST sha256", True, {p["file"]: p["sha256"] for p in man["products"]})
    b = ctx.book.lower()
    words = [json.loads(l) for l in prods["%s_words.v1.jsonl" % b].decode("utf-8").split("\n") if l]
    # 4 tokens
    for w in ("rp", "sbl"):
        verses, _ = ctx.witness(w)
        want = {(ref, i): t for ref, _, toks in verses for i, t in enumerate(toks)}
        got, dup, wrong = {}, 0, 0
        for r in words:
            if r["witness"] != w: continue
            k = (r["ref"], r["index"])
            if k in got: dup += 1
            got[k] = r["token"]
            if want.get(k) != r["token"]: wrong += 1
        check("%s: every staged token has exactly one row and each row's token equals the staged token at its index" % w,
              set(got) == set(want) and dup == 0 and wrong == 0, {"staged_tokens": len(want), "rows": len(got), "duplicates": dup, "token_mismatch": wrong})
    # 5 alignment (re-measured) vs the orchestrator's pinned measurement
    al = man["alignment"]
    for w in ("rp", "sbl"):
        st = al[w]
        check("%s: every token with a Greek letter aligned (V1 under N1)" % w, st["tokens_aligned"] == st["tokens_total"] - st["tokens_without_greek_letter"] and st["verses_differ"] == 0,
              {x: st[x] for x in ("verses_equal", "verses_differ", "tokens_aligned", "tokens_total", "tokens_without_greek_letter")})
    apin = ctx.cfg.get("align_sha256")  # R15: the alignment file is read only under its pinned sha256
    if not apin:
        findings.append({"finding": "no alignment-file digest is pinned for this book in BOOKS; the orchestrator's alignment is not compared", "path": str(ctx.align_pin)})
    else:
      ab = ctx.align_pin.read_bytes()
      check("the orchestrator's alignment file sha256 equals its BOOKS pin (align_sha256)", sha(ab) == apin, {"disk": sha(ab), "pinned": apin})
      try:
        if sha(ab) != apin: raise ValueError("alignment file digest differs from its pin; not compared")
        pin = json.loads(ab.decode("utf-8"))
        cmp = {}
        for w, pk, sk in (("rp", "A_vs_%s_rp" % ctx.book, "A"), ("sbl", "B_vs_%s_sbl" % ctx.book, "B")):
            for x in ("verses_parsed", "verses_staged", "common", "tokens_parsed", "tokens_staged", "verses_equal", "verses_differ"):
                cmp["%s.%s" % (w, x)] = [pin[pk][x], al[w][x]]
            for x in ("only_parsed", "only_staged"): cmp["%s.%s" % (w, x)] = [len(pin[pk][x]), len(al[w][x])]
        cmp["A_entries"] = [pin["A_entries"], al["A"]["entries"]]
        cmp["A_verses_with_unparsed_greek"] = [pin["A_verses_with_unparsed_greek"], al["A"]["verses_with_unparsed_greek"]]
        cmp["B_rows"] = [pin["B_rows"], al["B"]["rows"]]
        diff = {k: v for k, v in cmp.items() if v[0] != v[1]}
        if diff: findings.append({"finding": "re-measured alignment differs from the orchestrator's pinned measurement", "differences": diff})
        check("re-measured alignment compared with the orchestrator's pinned measurement (difference = finding)", True,
              {"pinned_file_sha256": sha(ab), "fields_compared": len(cmp), "differences": diff})
      except ValueError as e:
        findings.append({"finding": str(e), "path": str(ctx.align_pin)})
    # R15: N1 keys hold letters only (B-16): count N1 key characters whose Unicode category is not a letter
    nonl = {}
    for w in ("rp", "sbl"):
        verses, _ = ctx.witness(w)
        nonl[w] = sum(1 for _, _, toks in verses for t in toks for ch in norm(t) if not unicodedata.category(ch).startswith("L"))
    check("N1 keys of every staged token hold only letters (Unicode category L*); fails above 0", sum(nonl.values()) == 0, nonl)
    # 6 parse codes
    pc = man["parse_codes"]
    acc = sorted(set(accept_undecoded or []))
    unacc = [c for c in pc["A_undecoded"] if c not in acc]
    if pc["A_undecoded"]:
        findings.append({"finding": "set A parse codes that no staged file decodes (TEGMC has no line for them and the suffix rule does not apply)",
                         "codes": pc["A_undecoded"], "tokens": pc["A_undecoded_tokens"], "declared_by_caller_with_--accept-undecoded": [c for c in pc["A_undecoded"] if c in acc]})
    check("every set A parse code that occurs is decoded (TEGMC, or the declared suffix rule); a code is excused only when the caller names it with --accept-undecoded, and the verdict lists it",
          not unacc, {"distinct": pc["A_distinct"], "by_suffix_rule": pc["A_decoded_by_suffix_rule"], "undecoded": pc["A_undecoded"],
                      "accepted_by_declaration": [c for c in pc["A_undecoded"] if c in acc], "unaccepted": unacc})
    check("every set B parse code that occurs is decoded from the staged README's lists (K_B_DECODE_README; case V by the declared ASSUMED rule)", not pc["B_not_decodable"], {"distinct": pc["B_distinct"], "missing": pc["B_not_decodable"]})
    Lx = Layer(Ctx(ctx.book, ctx.home))
    # R1: no indexed Abbott-Smith lemma ends in '_<digits>'
    idx_bad = [k for k in list(Lx.as_lemma_nums) + list(Lx.as_unnumbered) if re.search(r"_\d+$", k)] + [r["lemma"] for r in Lx.as_entries if re.search(r"_\d+$", r["lemma"])]
    check("no indexed Abbott-Smith lemma ends in '_<digits>' (R1); the raw lemma parts that carry one are counted", not idx_bad,
          {"indexed_with_suffix": len(idx_bad), "raw_lemma_parts_with_suffix": len(Lx.as_suffixed_raw)})
    # R4: no SBLGNT Strong's number is REPORTED
    sbl_rep = sum(1 for r in words if r["witness"] == "sbl" and r["strongs"]["tier"] == "REPORTED")
    check("no SBLGNT strongs field carries tier REPORTED (R4); homograph-flagged tokens are counted in the manifest", sbl_rep == 0,
          {"sbl_strongs_REPORTED": sbl_rep, "homograph_flagged_tokens": man["homograph_in_abbott_smith"]["tokens"]})
    # R8: no non-space residue in any set A file once entries and their alternative parses are read
    alt = man["set_A_alternates"]
    check("no set A file leaves a non-space residue after its entries and alternative parses are read (R8)", not alt["nt"]["residue_tokens"],
          {"residue_tokens_by_file": alt["nt"]["residue_tokens"], "entries_with_alternative_parse_nt": sum(alt["nt"]["entries_with_alternative_parse"].values()),
           "files": len(alt["nt"]["entries_with_alternative_parse"]), "book_entries_with_alternative_parse": alt["book_entries_with_alternative_parse"]})
    # R9: ASSUMED only where the README lists no value; every REPORTED decode label is the README's own words
    readme = ctx.text(README_B)
    asm_bad, asm_n, lab_bad = 0, 0, set()
    for r in words:
        if r["witness"] != "sbl" or not r["parse_decoded"]["value"]: continue
        for nm, el in r["parse_decoded"].get("assumed_elements", {}).items():
            asm_n += 1
            if nm not in ASSUMED_B or el["tier"] != "ASSUMED": asm_bad += 1
        for nm, lab in r["parse_decoded"]["value"].items():
            if lab not in readme: lab_bad.add(lab)
    check("set B: ASSUMED decode elements occur only for values the README does not list (case V), and every REPORTED decode label occurs in the README (R9)",
          asm_bad == 0 and not lab_bad, {"assumed_elements": asm_n, "assumed_outside_declared": asm_bad, "labels_not_in_readme": len(lab_bad),
                                         "characters_outside_lists": man["b_decode"]["characters_outside_lists"]["by_element"]})
    # R14: walk both products; a value-bearing object (one with 'value', 'text' or 'resolved_to') must carry a tier, and a REPORTED one a src
    walk = {"objects": 0, "without_tier": 0, "reported_without_src": 0, "inferred_without_src": 0, "entry_objects": 0, "entry_objects_with_tier": 0}
    def wk(o):
        if isinstance(o, dict):
            if "value" in o or "text" in o or "resolved_to" in o:
                walk["objects"] += 1
                if "tier" not in o: walk["without_tier"] += 1
                elif o["tier"] == "REPORTED" and not o.get("src"): walk["reported_without_src"] += 1
                elif o["tier"] == "INFERRED" and not o.get("src"): walk["inferred_without_src"] += 1
                if "text" in o and "byte_offset" in o:
                    walk["entry_objects"] += 1; walk["entry_objects_with_tier"] += "tier" in o
            for x in o.values(): wk(x)
        elif isinstance(o, list):
            for x in o: wk(x)
    for r in words: wk(r)
    for l in prods["%s_lemmas.v1.jsonl" % b].decode("utf-8").split("\n"):
        if l: wk(json.loads(l))
    check("every value-bearing object in both products carries a tier, and every REPORTED one a src (R14)",
          walk["without_tier"] == 0 and walk["reported_without_src"] == 0, walk)
    # S6: (a) no field letter_not_in_tbesh; (b) every lexical_index element has link, INFERRED under a lettered key;
    #     (c) every upper-case lettered named item stores a TBESH row or carries the S2 flag; (d) is the R14 walk above
    lrows = [json.loads(l) for l in prods["%s_lemmas.v1.jsonl" % b].decode("utf-8").split("\n") if l]
    old = {"n": 0}
    def wf(o):
        if isinstance(o, dict):
            old["n"] += "letter_not_in_tbesh" in o
            for x in o.values(): wf(x)
        elif isinstance(o, list):
            for x in o: wf(x)
    for o in words + lrows + [man]: wf(o)
    check("no object field named letter_not_in_tbesh in either product or the manifest (S6a, S2)", old["n"] == 0, {"fields": old["n"]})
    li_n = li_nolink = li_bad = 0
    for r in lrows:
        for hk, he in r["hebrew"]["entries"].items():
            want = ("INFERRED", "K_HEB_LEXINDEX_DIGITS") if re.fullmatch(r"H\d+[A-Za-z]", hk) else ("REPORTED", "K_HEB_STRONG")
            for li in he["lexical_index"]:
                li_n += 1
                if "link" not in li: li_nolink += 1; continue
                if (li["link"]["tier"], li["link"]["key"]) != want or any(e["key"] != want[1] for e in [li["index_entry"]] + li["bdb"]): li_bad += 1
    check("every lexical_index element has link; under a lettered key its tier is INFERRED by K_HEB_LEXINDEX_DIGITS (index_entry and bdb keyed so), under a key with no letter REPORTED by K_HEB_STRONG (S6b, S3)",
          li_nolink == 0 and li_bad == 0, {"elements": li_n, "without_link": li_nolink, "tier_or_key_wrong": li_bad})
    up_n, up_bad = 0, []
    for r in lrows:
        for it in r["hebrew"]["named"]:
            if not re.fullmatch(r"H\d+[A-Z]", it.get("named_strong") or ""): continue
            up_n += 1
            rows = r["hebrew"]["entries"].get(it.get("resolved_to") or "", {}).get("tbesh", [])
            if not rows and not it.get("letter_in_no_tbesh_estrong_or_ustrong"): up_bad.append({"row": r["key"], "named_strong": it["named_strong"], "status": it["status"]})
    check("every upper-case lettered named item stores at least one TBESH row or carries letter_in_no_tbesh_estrong_or_ustrong (S6c, S1, S2)",
          not up_bad, {"items": up_n, "bad": up_bad})
    # 7 copies are copies
    texts = {}
    def stext(sid):
        fn = {"A:" + ctx.cfg["A"]: ctx.cfg["A"], "B:" + ctx.cfg["B"]: ctx.cfg["B"], "C:TBESG": LEX["TBESG"], "C:abbott-smith": LEX["AS"]}[sid]
        if fn not in texts: texts[fn] = ctx.text(fn)
        return texts[fn]
    miss = 0; n = 0
    for r in words:
        for f in ("edition_word", "lemma"):
            v = r[f]
            if v["tier"] == "REPORTED":
                n += 1
                if v["value"] not in stext(v["src"]): miss += 1
    check("every REPORTED word form and lemma in the words rows occurs in its named source", miss == 0, {"checked": n, "missing": miss})
    fmap = {"C:abbott-smith": LEX["AS"], "C:TBESG": LEX["TBESG"], "D:TFLSJ-0-5624": LEX["LSJ0"], "D:TFLSJ-extra": LEX["LSJX"],
            "E:BDB": LEX["BDB"], "E:LexicalIndex": LEX["LI"], "E:TBESH": LEX["TBESH"]}
    ent_n = ent_bad = heb_form_bad = heb_n = 0
    for l in prods["%s_lemmas.v1.jsonl" % b].decode("utf-8").split("\n"):
        if not l: continue
        r = json.loads(l)
        ents = [e for lx in r["lexicon"].values() for e in lx]
        for hk, he in r["hebrew"]["entries"].items():
            ents += he["tbesh"]
            for li in he["lexical_index"]: ents += [li["index_entry"]] + li["bdb"]
        for e in ents:
            ent_n += 1
            raw = ctx.staged(fmap[e["src"]])[e["byte_offset"]:e["byte_offset"] + e["byte_length"]]
            if raw != e["text"].encode("utf-8") or sha(raw) != e["sha256"]: ent_bad += 1
        stored = {}
        for e in r["lexicon"]["abbott_smith"] + r["lexicon"]["tbesg"]: stored[(e["src"], e["byte_offset"])] = e["text"]
        for it in r["hebrew"]["named"]:
            if it["named_form"]:
                heb_n += 1
                t = stored.get((it["in_entry"]["src"], it["in_entry"]["byte_offset"]), "")
                if it["named_form"] not in t and it["named_form"] not in to_plain(t) and it["named_form"] not in "".join(ET.fromstring(t).itertext() if t.startswith("<") else t): heb_form_bad += 1
    check("every stored lexicon entry equals the source bytes at its offset and length, and its sha256 (no silent cut)", ent_bad == 0, {"entries": ent_n, "bad": ent_bad})
    check("every named Hebrew form is copied from the entry that names it", heb_form_bad == 0, {"forms": heb_n, "bad": heb_form_bad})
    res = {"schema": "m8_lexical_layer_selftest.v1", "book": ctx.book, "tool_sha256": sha(Path(__file__).read_bytes()),
           "result": "PASS" if all(c["result"] == "PASS" for c in checks) else "FAIL", "checks": checks, "findings": findings}
    (wd / "selftest_result.json").write_bytes((json.dumps(res, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(json.dumps({"result": res["result"], "checks": [[c["check"][:90], c["result"]] for c in checks], "findings": findings}, ensure_ascii=False, indent=1))
    return res["result"] == "PASS"


def main(argv):
    try: sys.stdout.reconfigure(encoding="utf-8")
    except Exception: pass
    ap = argparse.ArgumentParser(description="original-language layer for one book")
    ap.add_argument("command", nargs="?", choices=["build", "verse", "lemma"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--book", required=True)
    ap.add_argument("--home"); ap.add_argument("--products"); ap.add_argument("--workdir")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--accept-undecoded", action="append", default=[], help="selftest only: excuse one named undecodable set A code; listed in the verdict")
    a = ap.parse_args(argv)
    ctx = Ctx(a.book, a.home)
    if a.selftest:
        if not a.workdir: die("--selftest needs --workdir DIR (it writes two builds and its result only there)")
        return 0 if selftest(ctx, a.workdir, a.accept_undecoded) else 1
    if not a.command or not a.arg: die("usage: build --book B OUTDIR | verse --book B REF | lemma --book B KEY | --selftest --book B --workdir DIR")
    if a.command == "build": build(ctx, a.arg)
    elif a.command == "verse": cmd_verse(ctx, a.arg, a.products)
    else: cmd_lemma(ctx, a.arg, a.products)
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
