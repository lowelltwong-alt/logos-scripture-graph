#!/usr/bin/env python3
"""T1320 anchor-and-verify pilot: shared loaders (read-only, deterministic).

Loads, from governed in-repo copies only:
  - WEB USFM (data/raw/bible/eng-web/usfm/eng-web_usfm.zip): verse inventory, text presence,
    superscription (\\d) presence, Strong's-tag presence. Text is used only to test presence.
  - OSHB/WLC 4.20 (canonical source view XML): one token per <w> outside <note>; ketiv words are
    tokens and carry their qere as an alternate reading; language from the morph prefix (H/A).
  - Robinson-Pierpont 2018 (M8 greek_substrate CSV): whitespace tokens.
  - SBLGNT 1.2 (canonical source view XML): one token per <w>.

Token address: "<edition>:<Book>.<ch>.<v>!<nn>", nn = 1-based position in the verse, two digits,
in the edition's own versification. Addresses never carry text; records store a sha256 of the NFC
surface form so a reader can check them against the pinned edition without the repo holding text.
"""
from __future__ import annotations

import csv
import hashlib
import io
import re
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
WEB_ZIP = ROOT / "data/raw/bible/eng-web/usfm/eng-web_usfm.zip"
WEB_SHA256 = "a745365f53ab9557"  # short prefix, as in RAW_SOURCE_INVENTORY.md
VIEWS = ROOT / "data/candidate/original_language_evidence/canonical_source_views"
RP_DIR = ROOT / ".ai/scratch/multi_model_bible_chunking/M8_fable/greek_substrate/byzantine_rp_PRIMARY"
M8_CHUNKS = ROOT / ".ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks"
OSIS_NS = "{http://www.bibletechnologies.net/2003/OSIS/namespace}"

WEB_FILE = {"Gen": "02-GENeng-web.usfm", "Ps": "20-PSAeng-web.usfm", "Dan": "28-DANeng-web.usfm",
            "Joel": "30-JOLeng-web.usfm", "Rom": "75-ROMeng-web.usfm", "Phlm": "87-PHMeng-web.usfm"}
RP_FILE = {"Rom": "ROM.csv", "Phlm": "PHM.csv"}
SBL_NAME = {"Rom": "Romans", "Phlm": "Philemon"}
HEBREW_BOOKS = {"Gen", "Ps", "Dan", "Joel"}
GREEK_BOOKS = {"Rom", "Phlm"}


def sha(text: str) -> str:
    return hashlib.sha256(unicodedata.normalize("NFC", text).encode("utf-8")).hexdigest()


def file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def addr(edition: str, book: str, ch: int, v: int, n: int) -> str:
    return f"{edition}:{book}.{ch}.{v}!{n:02d}"


ADDR_RE = re.compile(r"^(oshb|rp|sbl):([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)!(\d{2,3})$")


def parse_addr(a: str):
    m = ADDR_RE.match(a)
    if not m:
        raise ValueError(f"bad token address: {a}")
    return m.group(1), m.group(2), int(m.group(3)), int(m.group(4)), int(m.group(5))


# ---------------------------------------------------------------- WEB
@lru_cache(maxsize=None)
def web_book(book: str) -> dict:
    """Return {"verses": [(ch, v)], "has_text": {(ch,v): bool}, "strongs": {(ch,v): int},
    "superscription": {ch: True}} for one WEB book."""
    with zipfile.ZipFile(WEB_ZIP) as z:
        s = z.read(WEB_FILE[book]).decode("utf-8")
    verses, has_text, strongs, sup = [], {}, {}, {}
    ch, cur, buf = 0, None, []
    strong_sets = {}

    def flush():
        if cur is None:
            return
        raw = " ".join(buf)
        strongs[cur] = raw.count('strong="')
        strong_sets[cur] = frozenset(int(x) for x in re.findall(r'strong="[HG]0*(\d+)', raw))
        t = re.sub(r"\\f .*?\\f\*", " ", raw)
        t = re.sub(r"\\x .*?\\x\*", " ", t)
        t = re.sub(r"\|[^\\]*?\\w\*", "", t)
        t = re.sub(r"\\[a-z0-9]+\*?", " ", t)
        has_text[cur] = bool(re.search(r"\w", t))

    for line in s.splitlines():
        m = re.match(r"\\c (\d+)", line)
        if m:
            flush(); cur, buf = None, []
            ch = int(m.group(1))
            continue
        if line.startswith("\\d "):
            sup[ch] = True
        for part in re.split(r"(\\v \d+ )", line):
            mv = re.match(r"\\v (\d+) ", part)
            if mv:
                flush()
                cur, buf = (ch, int(mv.group(1))), []
                verses.append(cur)
            elif cur is not None and not line.startswith(("\\d ", "\\s", "\\ms", "\\c ")):
                buf.append(part)
    flush()
    return {"verses": verses, "has_text": has_text, "strongs": strongs, "strong_sets": strong_sets,
            "superscription": sup}


# ---------------------------------------------------------------- library translations
# Owner-approved translations stored under data/raw/library (T960; RV1909 by T1320 owner yes).
LIBRARY = {
    "bsb": {"zip": ROOT / "data/raw/library/eng-bsb/raw/engbsb_usfm.zip", "lang": "eng",
            "files": {"Phlm": "87-PHMengbsb.usfm"}},
    "rv1909": {"zip": ROOT / "data/raw/library/spa-rv1909/raw/spaRV1909_usfm.zip", "lang": "spa",
               "files": {"Phlm": "87-PHMspaRV1909.usfm"}},
}


def usfm_plain(raw: str) -> str:
    t = re.sub(r"\\f .*?\\f\*", " ", raw, flags=re.S)
    t = re.sub(r"\\x .*?\\x\*", " ", t, flags=re.S)
    t = re.sub(r"\\\+?w ([^|\\]*)\|[^\\]*?\\\+?w\*", r"\1", t)
    t = re.sub(r"\\\+?[a-z0-9]+\*?", " ", t)
    return " ".join(t.split())


@lru_cache(maxsize=None)
def library_book(translation: str, book: str) -> dict:
    """Verse inventory of a stored library translation: {"verses": [(ch, v)], "text": {(ch,v): plain},
    "sha": {(ch,v): sha256}}. Headings (\\s, \\r, \\ms) and footnotes are not verse text."""
    spec = LIBRARY[translation]
    with zipfile.ZipFile(spec["zip"]) as z:
        s = z.read(spec["files"][book]).decode("utf-8-sig")
    verses, buf, ch, cur = [], {}, 0, None
    for line in s.splitlines():
        m = re.match(r"\\c (\d+)", line)
        if m:
            ch, cur = int(m.group(1)), None
            continue
        if re.match(r"\\(id|h|toc\d|mt\d?|s\d?|r|ms\d?|d)\b", line):
            continue
        for part in re.split(r"(\\v \d+\s)", line):
            mv = re.match(r"\\v (\d+)\s", part)
            if mv:
                cur = (ch, int(mv.group(1)))
                verses.append(cur)
                buf[cur] = []
            elif cur is not None:
                buf[cur].append(part)
    text = {k: usfm_plain(" ".join(v)) for k, v in buf.items()}
    return {"verses": verses, "text": text, "sha": {k: sha(v) for k, v in text.items()},
            "file": str(spec["zip"].relative_to(ROOT)) + "!" + spec["files"][book],
            "file_sha256": file_sha(spec["zip"]), "lang": spec["lang"]}


# ---------------------------------------------------------------- OSHB
@lru_cache(maxsize=None)
def oshb_book(book: str) -> dict:
    """{(ch, v): [token dict]} in MT versification."""
    path = VIEWS / "openscriptures_oshb/files" / f"{book}.xml"
    root = ET.parse(path).getroot()
    out = {}
    for verse in root.iter(f"{OSIS_NS}verse"):
        _, ch, v = verse.get("osisID").split(".")
        toks = []
        children = list(verse)
        pending_kjv = None
        for i, el in enumerate(children):
            if el.tag == f"{OSIS_NS}note" and (el.text or "").startswith("KJV:"):
                pending_kjv = el.text[4:].strip()
                continue
            if el.tag != f"{OSIS_NS}w":
                continue
            text = "".join(el.itertext()).replace("/", "")
            morph = el.get("morph", "")
            nums = re.findall(r"(\d+)", el.get("lemma", ""))
            tok = {"n": len(toks) + 1, "sha": sha(text), "oshb_id": el.get("id"),
                   "lemma_nums": tuple(int(x) for x in nums),
                   "lang": {"H": "hbo", "A": "arc"}.get(morph[:1], "unknown"),
                   "has_morph": bool(morph), "ketiv": el.get("type") == "x-ketiv"}
            if pending_kjv:
                tok["kjv_note"] = pending_kjv
                pending_kjv = None
            if tok["ketiv"] and i + 1 < len(children) and children[i + 1].tag == f"{OSIS_NS}note":
                q = children[i + 1].find(f"{OSIS_NS}rdg/{OSIS_NS}w")
                if q is not None:
                    tok["qere_sha"] = sha("".join(q.itertext()).replace("/", ""))
                    tok["qere_oshb_id"] = q.get("id")
            toks.append(tok)
        out[(int(ch), int(v))] = toks
    return {"verses": out, "file": str(path.relative_to(ROOT)), "file_sha256": file_sha(path)}


# ---------------------------------------------------------------- Greek
GREEK_PUNCT = re.compile(r"[\s,.;·:!?\u0387\u037e\u2019\u2018'\"()\[\]⸀⸁⸂⸃⸄⸅¶—–]+")


def greek_norm(w: str) -> str:
    d = unicodedata.normalize("NFD", w.lower())
    d = "".join(c for c in d if unicodedata.category(c) != "Mn")
    return d.replace("ς", "σ")


@lru_cache(maxsize=None)
def rp_book(book: str) -> dict:
    path = RP_DIR / RP_FILE[book]
    out = {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            words = [w for w in GREEK_PUNCT.split(row["text"]) if w]
            out[(int(row["chapter"]), int(row["verse"]))] = [
                {"n": i + 1, "sha": sha(w), "norm": greek_norm(w), "has_morph": False}
                for i, w in enumerate(words)]
    return {"verses": out, "file": str(path.relative_to(ROOT)), "file_sha256": file_sha(path)}


@lru_cache(maxsize=None)
def sbl_book(book: str) -> dict:
    path = VIEWS / "sblgnt/files" / f"{book}.xml"
    root = ET.parse(path).getroot()
    out, cur = {}, None
    for el in root.iter():
        if el.tag == "verse-number":
            _, cv = el.get("id").rsplit(" ", 1)
            c, v = cv.split(":")
            cur = (int(c), int(v))
            out[cur] = []
        elif el.tag == "w" and cur is not None:
            w = (el.text or "").strip()
            out[cur].append({"n": len(out[cur]) + 1, "sha": sha(w), "norm": greek_norm(w), "has_morph": False})
    return {"verses": out, "file": str(path.relative_to(ROOT)), "file_sha256": file_sha(path)}


def edition_book(edition: str, book: str) -> dict:
    return {"oshb": oshb_book, "rp": rp_book, "sbl": sbl_book}[edition](book)


# ---------------------------------------------------------------- M8 chunks
def m8_chunks(book: str) -> list[dict]:
    import json
    f = M8_CHUNKS / book / "chunks.jsonl"
    return [json.loads(line) for line in f.read_text(encoding="utf-8").splitlines() if line.strip()]


SPAN_RE = re.compile(r"^([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)-([1-3]?[A-Za-z]+)\.(\d+)\.(\d+)$")


def parse_span(span: str):
    m = SPAN_RE.match(span)
    if not m:
        raise ValueError(f"bad span {span}")
    return m.group(1), (int(m.group(2)), int(m.group(3))), (int(m.group(5)), int(m.group(6)))
