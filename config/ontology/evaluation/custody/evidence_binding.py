"""Bind a checked quotation to the exact bytes of a held copy (T990, codex fix W1).

Contract (shared by the builder, the validator and the tests):

  checked_quotes: list of {evidence, member, locator, quote, quote_sha256[, markup]}
    evidence      node id of a held-copy evidence node (also in the edge's evidence_ref)
    member        path of the file inside the archive (zip or tar), or the file's own name for a plain file
    locator       where in the member (book, chapter, verse, page)
    quote         the text as stored
    quote_sha256  sha256 hex of normalize(quote)
    markup        optional, one of MARKUP_STRIPPERS; the named stripping rule applied to the member text
                  AND to nothing else. Absent means no stripping: the quote must occur in the member as it is.

normalize(s) = NFC, every whitespace run collapsed to one space, stripped.

Nothing here writes. Archives are opened read-only and only below the repository's data/raw.
"""
from __future__ import annotations

import hashlib
import io
import os
import re
import tarfile
import unicodedata
import zipfile
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
RAW_PREFIX = "data/raw/"
CHECKED_QUOTE_KEYS = {"evidence", "member", "locator", "quote", "quote_sha256", "markup"}
CHECKED_QUOTE_REQUIRED = {"evidence", "member", "locator", "quote", "quote_sha256"}
_WS = re.compile(r"\s+")


def normalize(s: str) -> str:
    """NFC, collapse every whitespace run to one space, strip."""
    return _WS.sub(" ", unicodedata.normalize("NFC", s)).strip()


def quote_digest(quote: str) -> str:
    return hashlib.sha256(normalize(quote).encode("utf-8")).hexdigest()


# ---- named markup strippers (a rule is applied only when an entry names it)
_USFM_NOTE = re.compile(r"\\(f|fe|x)\b.*?\\\1\*", re.S)
_USFM_WORD_ATTR = re.compile(r"\|[^\\]*?(?=\\[a-z0-9]+\*)")
_USFM_CHAPTER_VERSE = re.compile(r"\\(c|v|p|q\d?|m|b|s\d?|r|d|id|h|toc\d|mt\d?)\b[^\n\\]*")
_USFM_TAG = re.compile(r"\\\+?[a-z0-9]+\*?")
_XML_TAG = re.compile(r"<[^>]+>")


def strip_usfm_markup(text: str) -> str:
    """Remove USFM footnotes and cross references, word attributes and every remaining marker, keeping the running text.
    Verse numbers are removed with their marker. Applied identically at build and at test."""
    text = _USFM_NOTE.sub("", text)
    text = re.sub(r"\\v\s+\d+[a-z]?(-\d+)?\s*", " ", text)
    text = re.sub(r"\\c\s+\d+", " ", text)
    text = _USFM_WORD_ATTR.sub("", text)
    text = _USFM_TAG.sub("", text)
    return text


def strip_xml_markup(text: str) -> str:
    """Remove XML or HTML tags, keeping the character data. Applied identically at build and at test."""
    return _XML_TAG.sub(" ", text)


MARKUP_STRIPPERS = {"usfm": strip_usfm_markup, "xml": strip_xml_markup}


# ---- reading a held copy, read only
def _under_raw(path: str) -> bool:
    p = path.replace("\\", "/")
    return p.startswith(RAW_PREFIX) and ".." not in p.split("/") and not p.startswith("/")


def _member_ok(member: str) -> bool:
    m = member.replace("\\", "/")
    return bool(m) and not m.startswith("/") and ".." not in m.split("/")


@lru_cache(maxsize=256)
def _read_member(repo: str, archive_path: str, member: str):
    """Text of one member of the held copy, or None when the archive or member is not there."""
    if not _under_raw(archive_path) or not _member_ok(member):
        return None
    full = os.path.join(repo, archive_path)
    if not os.path.isfile(full):
        return None
    raw = None
    if zipfile.is_zipfile(full):
        with zipfile.ZipFile(full) as z:
            if member in z.namelist():
                raw = z.read(member)
    elif tarfile.is_tarfile(full):
        with tarfile.open(full) as t:
            try:
                f = t.extractfile(member)
            except KeyError:
                f = None
            if f is not None:
                raw = f.read()
    else:
        if member in (os.path.basename(full), ""):
            with open(full, "rb") as fh:
                raw = fh.read()
    if raw is None:
        return None
    return raw.decode("utf-8-sig", errors="replace")


def member_text(provenance_record: dict, member: str, repo: str | None = None, markup: str | None = None):
    """Normalized text of a member, with the named markup rule applied when given. None when unreadable or markup unknown."""
    ap = (provenance_record or {}).get("archive_path")
    if not isinstance(ap, str):
        return None
    text = _read_member(repo or REPO, ap, member)
    if text is None:
        return None
    if markup is not None:
        fn = MARKUP_STRIPPERS.get(markup)
        if fn is None:
            return None
        text = fn(text)
    return normalize(text)


def verify_quote(provenance_record: dict, member: str, quote: str, repo: str | None = None, markup: str | None = None) -> bool:
    """True when normalize(quote) occurs in normalize(member text) of the held copy the provenance record names.
    markup, when given, must name a stripper in MARKUP_STRIPPERS; it is never applied silently."""
    if not isinstance(quote, str) or not normalize(quote):
        return False
    text = member_text(provenance_record, member, repo, markup)
    return text is not None and normalize(quote) in text


def check_entry_shape(entry) -> list:
    """Shape problems of one checked_quotes entry (empty list when well formed)."""
    if not isinstance(entry, dict):
        return ["not an object"]
    out = []
    extra = set(entry) - CHECKED_QUOTE_KEYS
    if extra:
        out.append(f"unknown keys {sorted(extra)}")
    for k in sorted(CHECKED_QUOTE_REQUIRED):
        if not isinstance(entry.get(k), str) or not entry.get(k):
            out.append(f"{k} missing or not a non-empty string")
    if "markup" in entry and entry["markup"] not in MARKUP_STRIPPERS:
        out.append(f"markup {entry['markup']!r} is not a named stripping rule {sorted(MARKUP_STRIPPERS)}")
    if isinstance(entry.get("quote"), str) and isinstance(entry.get("quote_sha256"), str) and entry["quote_sha256"] != quote_digest(entry["quote"]):
        out.append("quote_sha256 does not match normalize(quote)")
    return out
