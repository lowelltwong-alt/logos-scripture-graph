#!/usr/bin/env python3
"""lexical_layer.py - the original-language layer (parsing, lemmas, NT concordance, lexicon entries, Hebrew bridge)
for one book of the Greek New Testament (M8 campaign, OW-36 queue).

Built by attempt rev_lexical_build_x1_a1#e1 (lane X1, claude-opus-5-5, bounded build work, checked by Fable under OW-42).
Standard library only. Every staged file is untrusted data: each is checked against the staging receipt (size and raw
sha256) before it is read, every XML file is refused if it carries a DOCTYPE or ENTITY declaration, and nothing read
is executed. No Greek or Hebrew is typed in this file: every such string in the products is copied by code from a
staged file (the selftest asserts this file holds no Greek or Hebrew code point).

Layout, relative to HOME (this file's folder; the install folder is SP/Rev/lexical):
  HOME/../../../lexical_substrate/                      staged sets A-E and STAGING_RECEIPT.v1.json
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
import argparse, csv, hashlib, html, io, json, re, sys, unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

ATTEMPT = "rev_lexical_build_x1_a1#e1"
RECEIPT_NAME = "STAGING_RECEIPT.v1.json"
RECEIPT_SHA256 = "4f7d3f8508dfdf40c482d98846605fac93f8efb9dc82dfcb11b36f4b55b4630c"

# The one table that names a book: its set A file and set B file (looked up in the receipt by file name) and the
# pinned raw sha256 of its two staged witnesses. A book whose witness digests are None is refused until pinned here.
BOOKS = {
    "Rev": {"A": "REV.csv", "B": "87-Re-morphgnt.txt",
            "witness_sha256": {"rp": "fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319",
                               "sbl": "f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473"}},
    "Rom": {"A": "ROM.csv", "B": "66-Ro-morphgnt.txt", "witness_sha256": None},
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
    "K_A_LEMMA_AS": "lemma of an RP word when K_A_LEMMA_TBESG fails: the Abbott-Smith entries whose n attribute carries the number all give one lemma (the part of n before the first '|', compared after NFC)",
    "K_B_STRONG_TBESG_FORM": "Strong's number of an SBLGNT word: its MorphGNT lemma equals (after NFC) a comma-separated form of the TBESG lemma column of rows of exactly one eStrong",
    "K_B_STRONG_AS_LEMMA": "Strong's number of an SBLGNT word when K_B_STRONG_TBESG_FORM fails: its MorphGNT lemma equals (after NFC) the lemma part of numbered Abbott-Smith entries that together carry exactly one number",
    "K_AS_STRONG": "Abbott-Smith entries whose n attribute carries G<number>, a letter suffix allowed and recorded",
    "K_AS_LEMMA_UNNUMBERED": "Abbott-Smith entries carrying no G number whose lemma equals (after NFC) a headword or SBLGNT lemma of the row; used only when K_AS_STRONG finds none",
    "K_TBESG_ESTRONG": "TBESG rows whose eStrong column equals the row key",
    "K_LSJ_ESTRONG": "TFLSJ rows (both files) whose eStrong column equals the row key",
    "K_HEB_STRONG": "a named Hebrew Strong's number H<n>: TBESH rows whose eStrong equals 'H' + n zero-padded to 4 digits, and LexicalIndex entries whose xref strong attribute equals n (digits only), each followed by its xref bdb id to the BrownDriverBriggs entry with that id",
    "K_HEB_FORM_TBESH": "a named Hebrew word with no number: it equals (after NFC) a comma-separated form of the TBESH lemma column of rows of exactly one eStrong; that number is then followed as K_HEB_STRONG",
    "K_B_DECODE_TABLE": "set B parse codes decoded by MORPHGNT_DECODE in this file (see manifest b_decode)",
    "K_A_DECODE_TEGMC": "set A parse codes decoded by the TEGMC full-code line with exactly that code",
    "K_A_DECODE_TEGMC_SUFFIX": "a set A code absent from TEGMC's full codes, of the form BASE-X: BASE has a TEGMC line, and every TEGMC code with the same first segment ending in -X whose own BASE has a TEGMC line adds the same elements to it (MEASURED over TEGMC); the decode is BASE's elements plus those elements, every word copied from TEGMC",
    "K_HEB_FORM_AS_SAME_ROW": "a named Hebrew word with no number (TBESG meaning, or an unnumbered Abbott-Smith element): an Abbott-Smith entry of the same lexeme row names the identical form (after NFC) with exactly one H number; that number is then followed as K_HEB_STRONG. Tried before K_HEB_FORM_TBESH; when both apply and give different numbers the item is UNRESOLVED (keys disagree) and neither is chosen",
}

def die(msg): raise SystemExit("REFUSED: " + msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def nfc(s): return unicodedata.normalize("NFC", s)

# N1: the declared normalisation (identical to the orchestrator's compare_rev_words.py): NFD, drop combining marks,
# lowercase, final sigma to sigma, keep only Greek-block letters (U+0370-U+03FF, U+1F00-U+1FFF).
GREEK = re.compile("[\u0370-\u03ff\u1f00-\u1fff]+")
def norm(w):
    w = unicodedata.normalize("NFD", w)
    w = "".join(c for c in w if not unicodedata.combining(c)).lower().replace("\u03c2", "\u03c3")
    return "".join(GREEK.findall(w))

NORMALISATION = {
    "N1": "token comparison key: NFD; drop every combining mark; lowercase; final sigma to sigma; keep only characters in U+0370-U+03FF and U+1F00-U+1FFF (concatenated). Identical to the orchestrator's compare_rev_words.py. Used ONLY to align set A/B words with the staged witness tokens; never written into a product.",
    "T1": "a staged witness line is '<ref>\\t<text>'; its tokens are text.split() (Python str.split with no argument: runs of Unicode whitespace). A token's index is its 0-based position in that list. A token whose N1 key is empty is kept as a row and marked unaligned.",
    "V1": "a verse aligns when the N1 keys of its staged tokens (empty keys dropped) equal, in order, the N1 keys of the edition's words for that verse; then the k-th non-empty staged token takes the k-th edition word. A verse that does not align leaves every field of its tokens UNRESOLVED.",
    "NFC": "lemma and form keys are compared after NFC on both sides; the stored strings are the file's own bytes, never the NFC form.",
}

# C1: the one rule set converting markup (STEPBible HTML-like columns, TEI and BDB XML) to plain text: to_plain().
CONVERSION = [
    "R1 CR characters removed; every run of whitespace (space, tab, newline) becomes one space (source whitespace is layout)",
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

# Set B decode table (MorphGNT columns: part of speech; then 8 positions: person, tense, voice, mood, case, number,
# gender, degree; '-' = not applicable). The column scheme is the MorphGNT project's own documentation, which is NOT
# among the staged files: this table is the tool author's transcription, tier ASSUMED, corroborated (MEASURED) against
# set A's TEGMC decodes where the two witnesses' tokens are identical. Value words follow TEGMC's wording.
MG_POS = {"A-": "Adjective", "C-": "Conjunction", "D-": "Adverb", "I-": "Interjection", "N-": "Noun", "P-": "Preposition",
          "RA": "Definite article", "RD": "Demonstrative pronoun", "RI": "Interrogative or indefinite pronoun",
          "RP": "Personal pronoun", "RR": "Relative pronoun", "V-": "Verb", "X-": "Particle"}
MG_SLOTS = [("person", {"1": "1st", "2": "2nd", "3": "3rd"}),
            ("tense", {"P": "Present", "I": "Imperfect", "F": "Future", "A": "Aorist", "X": "Perfect", "Y": "Pluperfect"}),
            ("voice", {"A": "Active", "M": "Middle", "P": "Passive"}),
            ("mood", {"I": "Indicative", "D": "Imperative", "S": "Subjunctive", "O": "Optative", "N": "Infinitive", "P": "Participle"}),
            ("case", {"N": "Nominative", "G": "Genitive", "D": "Dative", "A": "Accusative", "V": "Vocative"}),
            ("number", {"S": "Singular", "P": "Plural"}),
            ("gender", {"M": "Masculine", "F": "Feminine", "N": "Neuter"}),
            ("degree", {"C": "Comparative", "S": "Superlative"})]
def decode_B(pos, parse):
    if pos not in MG_POS or len(parse) != 8: return None
    d = {"part_of_speech": MG_POS[pos]}
    for (name, table), ch in zip(MG_SLOTS, parse):
        if ch == "-": continue
        if ch not in table: return None
        d[name] = table[ch]
    return d

ENTRY_A = re.compile(r"(\S+)\s+((?:\d+\s+)+)\{([^}]+)\}")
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
        names = [Path(f["stored_as"]).name for f in self.receipt["files"]]
        if len(set(names)) != len(names): die("staging receipt holds a duplicate file name")
        self.rec = {Path(f["stored_as"]).name: f for f in self.receipt["files"]}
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
    out, n, unparsed, dups = {}, 0, 0, 0
    for row in csv.DictReader(io.StringIO(t, newline="")):
        k = (int(row["chapter"]), int(row["verse"]))
        ents = [(w, [int(x) for x in s.split()], c) for w, s, c in ENTRY_A.findall(row["text"])]
        if GREEK.search(ENTRY_A.sub(" ", row["text"])): unparsed += 1
        if k in out: dups += 1
        out[k] = ents; n += len(ents)
    return out, {"entries": n, "verses_with_unparsed_greek": unparsed, "duplicate_verse_rows": dups}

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
    return {"src": srcid, "key": key, "matched": matched, "byte_offset": r["offset"], "byte_length": r["length"],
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
    return {"src": srcid, "key": key, "matched": matched, "byte_offset": r["offset"], "byte_length": r["length"],
            "sha256": sha(r["text"].encode("utf-8")), "text": r["text"], "text_plain": to_plain(r["text"])}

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
                    "LI": "E:LexicalIndex", "TBESH": "E:TBESH"}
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
        for r in self.tbesh:
            e = r["cols"][0].strip(); self.tbesh_by_e.setdefault(e, []).append(r)
            for f in r["cols"][3].split(","):
                if f.strip(): self.tbesh_form.setdefault(nfc(f.strip()), set()).add(e)
        # Abbott-Smith
        self.as_entries = xml_entries(c, LEX["AS"])
        self.as_by_num, self.as_lemma_nums, self.as_unnumbered = {}, {}, {}
        for r in self.as_entries:
            el = ET.fromstring(r["text"])
            n = el.get("n", "")
            parts = n.split("|")
            r["lemma"] = parts[0]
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
                for i, tok in enumerate(toks):
                    j = amap.get(i)
                    rows.append(self.word_row(wit, ref, k, i, tok, None if j is None else p[j], j, bool(tn[i])))
                    if j is not None: st["tokens_aligned"] += 1
            self.align[wit] = st
        return rows

    def word_row(self, wit, ref, k, i, tok, ent, j, has_greek):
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
            w, nums, code = ent
            keys = [gkey(n) for n in nums]
            row["edition_word"] = F(w, "REPORTED", s["A"], position="chapter %d verse %d word %d" % (k[0], k[1], j))
            row["strongs"] = F(keys, "REPORTED", s["A"], key="K_A_STRONG")
            row["parse_code"] = F(code, "REPORTED", s["A"])
            t = self.decode_A(code)
            self.codes_seen["A"][code] = t["key"] if t else False
            row["parse_decoded"] = (F(t["decoded"], "REPORTED", s["TEGMC"], key=t["key"], summary=t["summary"], line=t["line"], **({"composed": t["composed"]} if "composed" in t else {}))
                                    if t else U("code not in TEGMC full codes and not decodable by K_A_DECODE_TEGMC_SUFFIX: no staged file decodes it"))
            row["lemma"] = self.lemma_for_strong(keys[0]) if len(keys) == 1 else U("entry carries %d Strong's numbers" % len(keys))
            row["lexeme_keys"] = keys
        else:
            row["edition_word"] = F(ent["word"], "REPORTED", s["B"], position="line %d" % ent["line"])
            row["lemma"] = F(ent["lemma"], "REPORTED", s["B"], position="line %d" % ent["line"])
            code = ent["pos"] + " " + ent["parse"]
            row["parse_code"] = F(code, "REPORTED", s["B"])
            d = decode_B(ent["pos"], ent["parse"])
            self.codes_seen["B"][code] = bool(d)
            row["parse_decoded"] = (F(d, "ASSUMED", "tool:MORPHGNT_DECODE", key="K_B_DECODE_TABLE",
                                      note="decode table transcribed by the tool author; MorphGNT's code key is not staged; corroboration in MANIFEST b_decode")
                                    if d else U("code not decodable by MORPHGNT_DECODE"))
            g, kk, cand = self.blink(ent["lemma"])
            if g:
                row["strongs"] = F([g], "REPORTED", s["TBESG"] if kk == "K_B_STRONG_TBESG_FORM" else s["AS"], key=kk)
                row["lexeme_keys"] = [g]
            else:
                row["strongs"] = U("no unique Strong's number by K_B_STRONG_TBESG_FORM or K_B_STRONG_AS_LEMMA", **cand)
                row["lexeme_keys"] = ["lemma:" + ent["lemma"]]
        return row

    # ---- lemmas
    def hebrew_named(self, entry_src, entry, named, row_forms=None):
        """named: list of (named_by, strong_digits_or_None, suffix, form_or_None, raw_n).
        row_forms: NFC form -> set of H numbers that Abbott-Smith entries of the same row attach to that form."""
        out = []
        for named_by, num, suf, form, raw_n in named:
            item = {"named_by": named_by, "in_entry": {"src": entry_src, "byte_offset": entry["offset"]},
                    "named_strong": ("H%s%s" % (num, suf)) if num else None, "named_n_attribute": raw_n, "named_form": form}
            if num:
                item.update(self.heb_resolve(int(num), "K_HEB_STRONG"))
            elif form:
                rf = sorted((row_forms or {}).get(nfc(form), set()))
                c = sorted(self.tbesh_form.get(nfc(form), set()))
                if len(rf) == 1 and len(c) == 1 and int(c[0][1:5]) != rf[0]:
                    item.update({"status": "UNRESOLVED", "tier": "UNRESOLVED", "why": "keys disagree: K_HEB_FORM_AS_SAME_ROW gives H%04d, K_HEB_FORM_TBESH gives %s" % (rf[0], c[0]),
                                 "candidates": c, "same_row_candidates": ["H%04d" % rf[0]]})
                elif len(rf) == 1: item.update(self.heb_resolve(rf[0], "K_HEB_FORM_AS_SAME_ROW"))
                elif len(c) == 1: item.update(self.heb_resolve(int(c[0][1:5]), "K_HEB_FORM_TBESH", via=c[0]))
                else: item.update({"status": "UNRESOLVED", "tier": "UNRESOLVED",
                                   "why": "named form: %d H numbers from same-row Abbott-Smith, %d TBESH eStrong values" % (len(rf), len(c)),
                                   "candidates": c, "same_row_candidates": ["H%04d" % x for x in rf]})
            else:
                item.update({"status": "UNRESOLVED", "tier": "UNRESOLVED", "why": "nothing named but an empty element"})
            out.append(item)
        return out

    def heb_resolve(self, num, key, via=None):
        hk = "H%04d" % num
        has_t = hk in self.tbesh_by_e
        has_b = str(num) in self.li_by_strong
        d = {"key": key, "resolved_to": hk if (has_t or has_b) else None}
        if via: d["via_tbesh_estrong"] = via
        if has_t or has_b: d.update({"status": "RESOLVED", "tier": "REPORTED"})
        else: d.update({"status": "UNRESOLVED", "tier": "UNRESOLVED", "why": "no TBESH row and no LexicalIndex entry for %s" % hk})
        return d

    def heb_entries(self, hk):
        num = int(hk[1:])
        out = {"tbesh": [tsv_entry(self.src["TBESH"], r, "K_HEB_STRONG", hk) for r in self.tbesh_by_e.get(hk, [])], "lexical_index": []}
        for li in self.li_by_strong.get(str(num), []):
            ids = [x["bdb"] for x in li["xrefs"] if x.get("strong", "").isdigit() and int(x["strong"]) == num and x.get("bdb")]
            out["lexical_index"].append({"index_entry": xml_entry(self.src["LI"], li, "K_HEB_STRONG", str(num)),
                                         "bdb": [xml_entry(self.src["BDB"], self.bdb_by_id[b], "K_HEB_STRONG", b) for b in ids if b in self.bdb_by_id],
                                         "bdb_ids_not_found": [b for b in ids if b not in self.bdb_by_id]})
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
        for w in words:
            for k in w["lexeme_keys"]:
                occ.setdefault(k, {"rp": [], "sbl": []})[w["witness"]].append(w["ref"])
                if w["witness"] == "sbl":
                    sbl_lem.setdefault(k, {})[w["lemma"]["value"]] = w["strongs"].get("key")
        keys = sorted(occ, key=key_sort)
        kset = set(keys)
        # NT concordance (MEASURED) over every set A and set B file of the receipt
        ntA, ntB = {k: {} for k in keys}, {k: {} for k in keys}
        blemmas_nt = {k: {} for k in keys}
        for f in sorted((f for f in ctx.receipt["files"] if f["set"] == SET_A), key=lambda f: f["stored_as"]):
            nm = Path(f["stored_as"]).name; lab = Path(nm).stem
            parsed, _ = parse_A(ctx, nm)
            for (c, v) in sorted(parsed):
                for w, nums, code in parsed[(c, v)]:
                    for n in nums:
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
            row["book_occurrences"] = {"tier": "MEASURED", "how": "words rows of this book whose lexeme_keys hold the key",
                                       "rp": {"count": len(occ[k]["rp"]), "refs": occ[k]["rp"]},
                                       "sbl": {"count": len(occ[k]["sbl"]), "refs": occ[k]["sbl"]}}
            bl = blemmas_nt[k]
            row["nt_occurrences"] = {"tier": "MEASURED",
                "A": {"how": "set A entries carrying this Strong's number, every file of set A" if strong else "not applicable: the key is no Strong's number",
                      "total": sum(len(v) for v in ntA[k].values()),
                      "by_book": {b: {"count": len(v), "refs": v} for b, v in sorted(ntA[k].items())}},
                "B": {"how": ("set B words whose lemma links to this key by K_B_STRONG_TBESG_FORM or K_B_STRONG_AS_LEMMA, every file of set B" if strong
                              else "set B words whose lemma is exactly this unlinked lemma, every file of set B"),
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
                    if num and form: row_forms.setdefault(nfc(form), set()).add(int(num))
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
            rows.append(row)
        return rows

    def corroborate_b(self, words):
        """MEASURED: compare the ASSUMED set B decode with set A's TEGMC decode where RP and SBLGNT verse keys are identical."""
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
                da, db = x["parse_decoded"]["value"] or {}, y["parse_decoded"]["value"] or {}
                tc += 1
                for e in els:
                    va = da.get(e) if e != "mood" else (da.get("mood") or da.get("form"))
                    if e == "degree": va = da.get("extra") if da.get("extra") in ("Comparative", "Superlative") else None
                    vb = db.get(e)
                    if va is None and vb is None: continue
                    res[e]["compared"] += 1
                    ca = (va or "").replace("2nd ", "").split(" ")[0] if e in ("tense", "voice") else va
                    if ca == vb: res[e]["equal"] += 1
                    else:
                        res[e]["one_side_absent" if (va is None or vb is None) else "both_present_unequal"] += 1
                        p = "%s | %s" % (va, vb); res[e]["pairs"][p] = res[e]["pairs"].get(p, 0) + 1
        for e in els:
            res[e]["top_disagreements"] = [[p, n] for p, n in sorted(res[e]["pairs"].items(), key=lambda x: (-x[1], x[0]))[:8]]
            del res[e]["pairs"]
        return {"tier": "MEASURED", "verses_compared": vc, "tokens_compared": tc,
                "rule": "verses whose RP and SBLGNT staged tokens are all aligned and have identical N1 keys in order; token k of RP (set A, TEGMC decode) against token k of SBLGNT (set B, MORPHGNT_DECODE). For comparison only: tense drops '2nd ' and voice keeps its first word on the set A side; set A mood is TEGMC Mood or else Form; set A degree is TEGMC Extra when Comparative or Superlative. Pair strings are 'set A value | set B value'.",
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
    own = {}
    for k in ("TBESG", "TEGMC", "LSJ0", "LSJX", "TBESH"):
        line = next((l.strip().strip("\t").strip() for l in ctx.text(LEX[k]).split("\n") if "Data created by" in l), None)
        own[LEX[k]] = line
    sources = []
    for nm in sorted(ctx.used):
        f = ctx.used[nm]
        sources.append({"file": nm, "set": f["set"], "repo": f["repo"], "commit": f["commit"], "path": f["path"],
                        "stored_as": f["stored_as"], "size": f["size"], "sha256_raw_receipt": f["sha256_raw"],
                        "verified": "size and raw sha256 equal the receipt (MEASURED at read)"})
    unused = sorted(set(ctx.rec) - set(ctx.used))
    a_codes = sorted(L.codes_seen["A"]); b_codes = sorted(L.codes_seen["B"])
    manifest = {
        "schema": "m8_lexical_layer_manifest.v1", "book": ctx.book, "built_by": {"tool": "lexical_layer.py", "tool_sha256": sha(tool_bytes), "attempt": ATTEMPT},
        "deterministic": "no clock, no randomness; rows sorted; JSON with ensure_ascii false and compact separators; U+2028, U+2029 and U+0085 escaped; LF only; UTF-8",
        "products": [
            {"file": wname, "sha256": wsha, "rows": wn, "how": "one row per whitespace token (T1) of each staged witness of the book, RP then SBLGNT, in file order; fields carry value, tier, src and key"},
            {"file": lname, "sha256": lsha, "rows": ln, "how": "one row per lexeme key met in the words rows (G-number, or lemma:<form> for an SBLGNT lemma no key links); occurrences MEASURED; lexicon entries whole with byte offset, length and sha256 of the stored text"}],
        "sha256_basis": "sha256 of the product file's bytes, which are LF-only (no CR byte is ever written)",
        "receipt": {"file": RECEIPT_NAME, "sha256": RECEIPT_SHA256}, "candidates": {"file": ctx.cand_path.name, "sha256": cand_sha},
        "witnesses": L.wit_meta, "sources_used": sources,
        "sources_not_used": [{"file": n, "set": ctx.rec[n]["set"], "why": ("no tagged Hebrew text is staged, so Hebrew morphology codes are never met" if "TEHMC" in n
                                                                            else "not needed by this book's products")} for n in unused],
        "source_ids": L.src, "keys": KEYS, "normalisation": NORMALISATION, "conversion_rules": CONVERSION,
        "tiers": {"MEASURED": "computed by this tool over the pinned files", "REPORTED": "copied from the named file (a lexicon entry, parsing code, lemma, gloss, Strong's number)",
                  "UNRESOLVED": "no deterministic key links the two sources; nothing is guessed", "ASSUMED": "used once: the set B decode table (see b_decode), whose code key is not staged"},
        "b_decode": {"tier": "ASSUMED", "table": {"pos": MG_POS, "slots": [[n, t] for n, t in MG_SLOTS]},
                     "basis": "the MorphGNT column scheme (part of speech, then person, tense, voice, mood, case, number, gender, degree) transcribed by the tool author; MorphGNT's own key is not among the staged files",
                     "corroboration": corro},
        "alignment": {"tier": "MEASURED", "rule": "V1 under N1 and T1", "A": L.A_stats, "B": L.B_stats, "rp": L.align["rp"], "sbl": L.align["sbl"]},
        "parse_codes": {"A_distinct": len(a_codes), "A_undecoded": [c for c in a_codes if not L.codes_seen["A"][c]],
                        "A_decoded_by_suffix_rule": [c for c in a_codes if L.codes_seen["A"][c] == "K_A_DECODE_TEGMC_SUFFIX"],
                        "A_undecoded_tokens": sum(1 for w in words if w["witness"] == "rp" and w["parse_code"]["tier"] == "REPORTED" and w["parse_decoded"]["tier"] == "UNRESOLVED"),
                        "B_distinct": len(b_codes), "B_not_decodable": [c for c in b_codes if not L.codes_seen["B"][c]],
                        "TEGMC_duplicate_codes": L.tegmc_dups},
        "coverage": cov,
        "licences": lic, "source_own_attribution_lines": own,
        "licence_notes": ["Set B's morphology and lemmatisation are recorded as CC BY-SA 3.0: the words rows of the SBLGNT witness, the sbl_lemmas fields and the set B concordance carry set B data, so their share-alike terms travel with them (INFERRED from the recorded licence; a licence question for the owner, not a legal opinion).",
                          "STEPBible files are recorded as CC BY 4.0: attribution to STEPBible.org (Tyndale House Cambridge, per each file's own line copied above) travels with every TBESG, TEGMC, TFLSJ and TBESH text."],
        "scope_limits": [
            "No tagged Hebrew Old Testament text and no Septuagint text were downloaded: Old Testament usage reaches this layer only through the lexicons' own references (Abbott-Smith's LXX notes, TBESG's 'in LXX for' notes, LSJ and BDB citations), REPORTED, never measured.",
            "Moulton-Milligan (papyri) was UNAVAILABLE (no open structured copy); period usage rests on LSJ (set D) alone.",
            "Set B's parse codes are decoded by a table transcribed by the tool author (ASSUMED), not by a staged key; see b_decode.corroboration.",
            "The New Testament concordance counts set A words by Strong's number and set B words by lemma linked by a declared key; set B words whose lemma no key links are counted only under their own unlinked lemma.",
            "Book labels in the concordance are each set's own file-name labels (set A file stem; set B file name without '-morphgnt.txt'); the tool pairs no set A book with a set B book.",
            "A lemma or Strong's number is filled only by the declared keys; where none applies the field is UNRESOLVED with the candidates the keys met.",
            "Hebrew links follow only numbers and forms named by Abbott-Smith (foreign elements in Hebrew or Aramaic) and by TBESG (uStrong column, H-numbers and Hebrew-script words in the meaning column); TFLSJ is not searched for Hebrew.",
            "Glosses and definitions are the lexicons' words (REPORTED); the layer writes no gloss of its own.",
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
    hn = {}
    for r in lemmas:
        for it in r["hebrew"]["named"]:
            k = "%s %s" % (it["status"], it.get("key") or "-")
            hn[k] = hn.get(k, 0) + 1
    c["lemmas"] = {"rows": len(lemmas), "strongs_rows": sum(r["kind"] == "strongs" for r in lemmas),
                   "unlinked_sbl_lemma_rows": sum(r["kind"] != "strongs" for r in lemmas),
                   "with_abbott_smith": sum(bool(r["lexicon"]["abbott_smith"]) for r in lemmas),
                   "with_tbesg": sum(bool(r["lexicon"]["tbesg"]) for r in lemmas),
                   "with_lsj": sum(bool(r["lexicon"]["lsj"]) for r in lemmas),
                   "hebrew_named_items": dict(sorted(hn.items())),
                   "hebrew_named_resolved": sum(v for k, v in hn.items() if k.startswith("RESOLVED")),
                   "hebrew_named_unresolved": sum(v for k, v in hn.items() if k.startswith("UNRESOLVED")),
                   "hebrew_entries_distinct_keys": len({hk for r in lemmas for hk in r["hebrew"]["entries"]})}
    return c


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
    keys = {k for w in ws for k in w["lexeme_keys"]}
    gl = {}
    for l in prods["%s_lemmas.v1.jsonl" % b].decode("utf-8").split("\n"):
        if not l: continue
        k = json.loads(l[:l.index(',"kind"')] + "}")["key"]
        if k in keys:
            r = json.loads(l)
            gl[k] = [(e["columns"].get("gloss"), e["columns"].get("dStrong")) for e in r["lexicon"]["tbesg"]]
    if not ws: print("no words rows for %s.%d.%d in either witness" % (ctx.book, c, v)); return
    print("%s.%d.%d  (tiers: MEASURED computed here; REPORTED copied from the named source; ASSUMED the set B decode table; UNRESOLVED no key)" % (ctx.book, c, v))
    for wit in ("rp", "sbl"):
        sub = [w for w in ws if w["witness"] == wit]
        print("== %s: %d tokens" % (wit, len(sub)))
        for w in sub:
            lm, pd, st = w["lemma"], w["parse_decoded"], w["strongs"]
            dec = ", ".join("%s=%s" % kv for kv in (pd["value"] or {}).items()) if pd["value"] else "-"
            g = []
            for k in w["lexeme_keys"]:
                for gloss, d in gl.get(k, []): g.append("%s (%s)" % (gloss, d.strip() if d else k))
            print("[%d] %s | lemma %s [%s %s%s] | %s [%s %s] | %s [%s] | %s [%s %s]" % (
                w["index"], w["token"], lm["value"], lm["tier"], lm.get("src", ""), (" " + lm["key"]) if lm.get("key") else "",
                ",".join(st["value"] or []) or "-", st["tier"], st.get("key") or st.get("src", ""),
                (w["parse_code"]["value"] or "-") + " = " + dec, pd["tier"] + (" " + pd.get("src", "") if pd.get("src") else ""),
                "gloss: " + (" / ".join(g) if g else "-"), "REPORTED" if g else "UNRESOLVED", "C:TBESG gloss column" if g else ""))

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
    for wit in ("rp", "sbl"): print("%s occurrences in %s [MEASURED]: %d  %s" % (wit, ctx.book, bo[wit]["count"], " ".join(bo[wit]["refs"])))
    for side in ("A", "B"):
        nt = r["nt_occurrences"][side]
        print("NT set %s [MEASURED] total %d (%s): %s" % (side, nt["total"], nt["how"], ", ".join("%s %d" % (k, v["count"]) for k, v in nt["by_book"].items())))
        refs = [x for v in nt["by_book"].values() for x in v["refs"]]
        print("  refs: %s%s" % (" ".join(refs[:40]), (" ... [%d more; shortened for display, full list in the product row]" % (len(refs) - 40)) if len(refs) > 40 else ""))
    for lx in ("abbott_smith", "tbesg", "lsj"):
        for e in r["lexicon"][lx]:
            print("---- %s [REPORTED %s, key %s, matched %s, bytes %d+%d, sha256 %s]" % (lx, e["src"], e["key"], e["matched"], e["byte_offset"], e["byte_length"], e["sha256"]))
            print(e.get("text_plain") if "text_plain" in e else ("%s\n%s" % (" | ".join("%s=%s" % kv for kv in e["columns"].items()), e["meaning_plain"])))
    hn = r["hebrew"]["named"]
    print("---- Hebrew named: %d (resolved %d, unresolved %d)" % (len(hn), sum(i["status"] == "RESOLVED" for i in hn), sum(i["status"] != "RESOLVED" for i in hn)))
    for it in hn:
        print("  %s: strong %s form %s -> %s %s %s" % (it["named_by"], it["named_strong"], it["named_form"], it["status"], it.get("resolved_to") or "", it.get("key") or it.get("why", "")))
    for hk, ent in r["hebrew"]["entries"].items():
        for e in ent["tbesh"]: print("  [%s TBESH REPORTED bytes %d+%d] %s | %s" % (hk, e["byte_offset"], e["byte_length"], e["columns"].get("gloss"), e["meaning_plain"]))
        for li in ent["lexical_index"]:
            for e in li["bdb"]: print("  [%s BDB REPORTED id %s bytes %d+%d] %s" % (hk, e["matched"], e["byte_offset"], e["byte_length"], e["text_plain"]))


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
    try:
        pin = json.loads(ctx.align_pin.read_bytes().decode("utf-8"))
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
              {"pinned_file_sha256": sha(ctx.align_pin.read_bytes()), "fields_compared": len(cmp), "differences": diff})
    except FileNotFoundError:
        findings.append({"finding": "no pinned orchestrator alignment file for this book", "path": str(ctx.align_pin)})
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
    check("every set B parse code that occurs is decoded (MORPHGNT_DECODE)", not pc["B_not_decodable"], {"distinct": pc["B_distinct"], "missing": pc["B_not_decodable"]})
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
