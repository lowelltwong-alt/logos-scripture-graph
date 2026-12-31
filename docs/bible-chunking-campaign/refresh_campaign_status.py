#!/usr/bin/env python3
"""Refresh the generated status block in docs/bible-chunking-campaign/README.md.

Run from anywhere:  python -B docs/bible-chunking-campaign/refresh_campaign_status.py

Reads (read-only):
  .ai/scratch/multi_model_bible_chunking/M8_fable/marathon_progress.yaml
  .ai/scratch/multi_model_bible_chunking/M8_fable/book_chunks/<Book>/chunks.jsonl
  .ai/scratch/multi_model_bible_chunking/M8_fable/whole_bible_chunk_map.jsonl
  .ai/scratch/multi_model_bible_chunking/M8_fable/receipts/<Book>_completion.json (full process)
  .ai/scratch/multi_model_bible_chunking/M8_fable/receipts/<Book>_lean_close.json (lean process)
  .ai/scratch/multi_model_bible_chunking/M8_fable/receipts/ repair and approved-change records
  .ai/scratch/multi_model_bible_chunking/M8_fable/low_confidence_register.jsonl
  .ai/scratch/multi_model_bible_chunking/M8_fable/ERROR_PATTERN_LEDGER.v1.md

Writes ONLY the region between the BOOK_STATUS_START / BOOK_STATUS_END markers in
README.md. Refuses (exit 2) if either marker is missing or out of order.
Standard library only. Nothing here is a review verdict; it only reports counts
that the campaign's own state files already record.
"""
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
M8 = os.path.join(REPO, ".ai", "scratch", "multi_model_bible_chunking", "M8_fable")
README = os.path.join(HERE, "README.md")
START = "<!-- BOOK_STATUS_START -->"
END = "<!-- BOOK_STATUS_END -->"

# Canonical 66-book order and IDs, as used by the repo's own scripts
# (for example scripts/add_b01_challenge_appeal_ledgers.py: BOOKS).
BOOKS = [
    "Gen", "Exod", "Lev", "Num", "Deut", "Josh", "Judg", "Ruth", "1Sam", "2Sam",
    "1Kgs", "2Kgs", "1Chr", "2Chr", "Ezra", "Neh", "Esth", "Job", "Ps", "Prov",
    "Eccl", "Song", "Isa", "Jer", "Lam", "Ezek", "Dan", "Hos", "Joel", "Amos",
    "Obad", "Jonah", "Mic", "Nah", "Hab", "Zeph", "Hag", "Zech", "Mal", "Matt",
    "Mark", "Luke", "John", "Acts", "Rom", "1Cor", "2Cor", "Gal", "Eph", "Phil",
    "Col", "1Thess", "2Thess", "1Tim", "2Tim", "Titus", "Phlm", "Heb", "Jas",
    "1Pet", "2Pet", "1John", "2John", "3John", "Jude", "Rev",
]
NT_START = BOOKS.index("Matt")


def read_text(path):
    with open(path, "r", encoding="utf-8", newline="") as fh:
        return fh.read()


def parse_progress(path):
    """Minimal reader for marathon_progress.yaml (flat keys + book_completion map)."""
    out = {"complete": {}, "scalars": {}}
    in_bc = False
    current = None
    for raw in read_text(path).splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        line = raw.strip()
        if indent == 0:
            in_bc = line == "book_completion:"
            current = None
            if not in_bc and ":" in line:
                key, _, val = line.partition(":")
                out["scalars"][key.strip()] = val.strip()
        elif in_bc and indent == 2 and line.endswith(":"):
            current = line[:-1]
        elif in_bc and indent >= 4 and current and line.startswith("status:"):
            out["complete"][current] = line.split(":", 1)[1].strip()
    return out


def count_jsonl(path):
    n = 0
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                n += 1
    return n


def chunk_map_counts(path):
    counts = {}
    with open(path, "r", encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            book = json.loads(line).get("book")
            counts[book] = counts.get(book, 0) + 1
    return counts


def latest_ledger_entry(path):
    last = None
    for line in read_text(path).splitlines():
        if line.startswith("## E-"):
            token = line[3:].split()[0]
            if token[2:].isdigit():
                last = token
    return last


def book_file(book):
    """(row count, sha256, confidence counts) of the book's current rows file."""
    path = os.path.join(M8, "book_chunks", book, "chunks.jsonl")
    if not os.path.isfile(path):
        return None, None, {}
    with open(path, "rb") as fh:
        raw = fh.read()
    conf = {}
    rows = [json.loads(line) for line in raw.decode("utf-8").split("\n") if line.strip()]
    for row in rows:
        key = str(row.get("confidence"))
        conf[key] = conf.get(key, 0) + 1
    return len(rows), hashlib.sha256(raw).hexdigest(), conf


def recorded_changes():
    """Row counts that later repair or approved-change records give for a book."""
    rdir = os.path.join(M8, "receipts")
    out = {}
    for name in sorted(os.listdir(rdir)):
        if not (name.startswith("language_review_repair_") or "_approved_changes_" in name):
            continue
        rec = json.loads(read_text(os.path.join(rdir, name)))
        for item in rec.get("books") or []:
            out.setdefault(item["book"], set()).add(item["after"]["count"])
        if "_approved_changes_" in name:
            out.setdefault(rec["book"], set()).add(None)
    return out


def post_repair_rows(book):
    """Row count recorded by a post-close repair receipt, if it pins the current corpus.

    Returns ``shipped_corpus.rows_post`` from ``receipts/OW2_repairs_<Book>.v1.json``
    only when its ``post_sha256`` matches the bytes of ``book_chunks/<Book>/chunks.jsonl``
    on disk; otherwise ``None`` (the historical completion receipt then governs).
    """
    rpath = os.path.join(M8, "receipts", "OW2_repairs_%s.v1.json" % book)
    cpath = os.path.join(M8, "book_chunks", book, "chunks.jsonl")
    if not (os.path.isfile(rpath) and os.path.isfile(cpath)):
        return None
    shipped = json.loads(read_text(rpath)).get("shipped_corpus") or {}
    with open(cpath, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    if shipped.get("post_sha256") != digest:
        return None
    rows = shipped.get("rows_post")
    return int(rows) if rows is not None else None


def build_block():
    prog = parse_progress(os.path.join(M8, "marathon_progress.yaml"))
    cmap = chunk_map_counts(os.path.join(M8, "whole_bible_chunk_map.jsonl"))
    changes = recorded_changes()
    sc = prog["scalars"]
    total = int(sc["books_total"])
    declared = int(sc["books_completed"])
    current = sc.get("current_book", "")
    closed = [b for b in BOOKS if prog["complete"].get(b) == "complete"]
    warns = []
    if len(BOOKS) != total:
        warns.append("book list length %d != books_total %d" % (len(BOOKS), total))
    if len(closed) != declared:
        warns.append("books_completed %d != complete entries %d" % (declared, len(closed)))
    lcr = count_jsonl(os.path.join(M8, "low_confidence_register.jsonl"))
    ledger_last = latest_ledger_entry(os.path.join(M8, "ERROR_PATTERN_LEDGER.v1.md"))

    table = []
    conf = {}
    total_rows = 0
    books_with_rows = 0
    kinds = {"full": 0, "lean": 0}
    changed = []
    map_differs = []
    for i, b in enumerate(BOOKS, 1):
        part = "OT" if i - 1 < NT_START else "NT"
        full_path = os.path.join(M8, "receipts", "%s_completion.json" % b)
        lean_path = os.path.join(M8, "receipts", "%s_lean_close.json" % b)
        kind = "full" if os.path.isfile(full_path) else ("lean" if os.path.isfile(lean_path) else None)
        if b in closed:
            status = "closed"
        elif b == current:
            status = "in progress"
        else:
            status = "not started"
        n, digest, book_conf = book_file(b)
        cell = "-" if n is None else str(n)
        if n is not None:
            total_rows += n
            books_with_rows += 1
            for key, value in book_conf.items():
                conf[key] = conf.get(key, 0) + value
        if b in cmap and cmap[b] != n:
            map_differs.append("%s (map %d, book file %s)" % (b, cmap[b], cell))
        if b in closed:
            if kind is None or n is None:
                warns.append("%s closed without %s" % (b, "receipt file" if kind is None else "rows file"))
            else:
                kinds[kind] += 1
                rec = json.loads(read_text(full_path if kind == "full" else lean_path))
                if kind == "full":
                    at_close = rec.get("chunks")
                    at_close = None if at_close is None else int(at_close)
                    if at_close is not None and at_close != n:
                        cell = "%d (%d at close)" % (n, at_close)
                        changed.append(b)
                        if n not in changes.get(b, ()) and None not in changes.get(b, ()) \
                                and post_repair_rows(b) != n:
                            warns.append("%s row count differs from its receipt with no repair record" % b)
                    elif b in changes:
                        cell = "%d (changed after close)" % n
                        changed.append(b)
                elif rec.get("chunks_sha256") != digest:
                    cell = "%d (changed after close)" % n
                    changed.append(b)
        receipt = kind or "-"
        table.append("| %d | %s | %s | %s | %s | %s |" % (i, b, part, status, cell, receipt))

    lines = []
    lines.append("_Generated by `refresh_campaign_status.py`; do not edit by hand._")
    lines.append("")
    lines.append("- **Books closed:** %d of %d (%d by the full process, %d by the lean process)"
                 % (len(closed), total, kinds["full"], kinds["lean"]))
    lines.append("- **Campaign status field in `marathon_progress.yaml`:** `%s`" % sc.get("marathon_status", "unknown"))
    if current and current not in closed:
        lines.append("- **Book in progress:** `%s` (not closed)" % current)
    lines.append("- **Candidate chunks now in the per-book files:** %d rows across %d books" % (total_rows, books_with_rows))
    lines.append("- **Confidence recorded on those rows:** %s" % ", ".join(
        "%s %d" % (k, conf[k]) for k in sorted(conf, key=lambda k: (
            ["high", "medium", "medium_low", "low"].index(k) if k in ("high", "medium", "medium_low", "low") else 9, k))))
    lines.append("- **Rows in the combined map** (`whole_bible_chunk_map.jsonl`): %d, covering %d books only. "
                 "Use `book_chunks/<Book>/chunks.jsonl` for the whole Bible." % (sum(cmap.values()), len(cmap)))
    if map_differs:
        lines.append("- **Where the combined map and the book file differ:** %s" % "; ".join(map_differs))
    lines.append("- **Books with a change found after close:** %d" % len(changed))
    lines.append("- **Low-confidence register rows:** %d" % lcr)
    lines.append("- **Latest entry in the published error-pattern ledger:** %s" % ledger_last)
    lines.append("- Sources: `marathon_progress.yaml`, `book_chunks/`, `receipts/`, `whole_bible_chunk_map.jsonl`, "
                 "`low_confidence_register.jsonl`, and `ERROR_PATTERN_LEDGER.v1.md` "
                 "(all under `.ai/scratch/multi_model_bible_chunking/M8_fable/`).")
    if warns:
        lines.append("- **Consistency warnings:** " + "; ".join(warns))
    lines.append("")
    lines.append("| # | Book | Part | Status | Candidate chunks | Close receipt |")
    lines.append("|---|------|------|--------|------------------|---------------|")
    lines.extend(table)
    summary = "refresh_campaign_status: %d/%d books closed, %d rows in %d book files, %d low-confidence rows, ledger %s, %d warnings" % (
        len(closed), total, total_rows, books_with_rows, lcr, ledger_last, len(warns))
    return "\n".join(lines), summary


def main():
    text = read_text(README)
    s = text.find(START)
    e = text.find(END)
    if s < 0 or e < 0 or e < s:
        print("REFUSED: README.md must contain %s then %s" % (START, END))
        return 2
    block, summary = build_block()
    new_text = text[: s + len(START)] + "\n" + block + "\n" + text[e:]
    if new_text != text:
        with open(README, "w", encoding="utf-8", newline="") as fh:
            fh.write(new_text)
    print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
