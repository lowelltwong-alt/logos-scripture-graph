#!/usr/bin/env python3
"""7-gram cross-row template scanner (Greek-quotation-aware), Luke.

Tokenizes the authored prose of every row (lowercased alpha tokens), after
removing Greek runs and curly-quoted WEB quotations (quoting the source is
legitimate; templated AUTHORIAL prose is not). Any 7-gram shared by >= GATE
rows fails the gate. 7-grams that occur verbatim in the WEB book text are also
excluded (quoting the source loosely is not templating). The rule is book-neutral:
the exclusion text is the current book's own WEB text. Its lineage is the Jer run,
whose refrains repeat heavily (the stretched-out-hand refrain, the speech
frames, the hoy series openings).

REV-ROUND (attempt revround_tools_ps_r1): CITATION APPARATUS is stripped
before gram extraction — web:/rp:/sbl: refs, bare Luke.C.V tokens and "MT c:v" /
"WEB c:v" qualifiers tokenize into "web ps oshb ps …" chains that are mandated
by the dual-cite rule and carry zero lexical content. Un-stripped, consecutive
dual-cite chains produced the only gate-crossing grams over rows_v1
("web ps oshb ps web ps oshb" x10 rows) — a tool-scope artifact, not writer
templating (CYCLE_STATE ngram7 RED DISPOSITION).

Dan amendment (controlling ruling S1-07, 2026-09-29) - a NARROWING of this HARD member, stated in words: before
tokenizing, each whole-identifier occurrence of an exact underscore-bearing device-class key of
luke_device_inventory.json (every key of "formulae" that contains "_", plus the top-level keys
year_word_but_not_a_dateline, calendar_dates_not_datelines, month_or_day_word_not_a_date,
month_or_day_substring_artifacts) is removed, matched case-sensitively with (?<![A-Za-z0-9_]) and (?![A-Za-z0-9_])
boundaries, and replaced by a SEGMENT BREAK so that no 7-gram bridges a removed key. The key set is read from the
inventory at run time. A generic snake_case strip is rejected (it could hide author-coined identifiers used as
templating). Without this, the key month_or_day_word_not_a_date tokenized as the prose gram "month or day word not a
date" in 10 rows.
The predecessor's port (2026-10-15): its device inventory carried none of those four top-level keys, so
TOP_LEVEL_KEYS is empty and only the formulae keys are stripped; a key listed there and missing from the
inventory still makes the member ERROR. The John port kept it empty, ASSUMED (not measured) to fit John's
inventory, and the Romans port kept it empty, UNMEASURED. Luke port (T2): kept empty, UNMEASURED:
luke_device_inventory.json is being written by another lane; this port was run only against a synthetic inventory
carrying Romans' key set.
1Cor amendment TF-2 (controlling ruling S1-08, cor_controlling_rulings_r1_a1#e1, 2026-10-20) - a NARROWING of this
HARD member, stated in words: each exact, case-sensitive occurrence of either literal licence string that
book_strategy_1Cor.md section 8 rule 14 mandates verbatim on every Greek-bearing row (LICENCE_STRINGS below) is also
replaced by a SEGMENT BREAK, exactly as a device key is, so no 7-gram touches or bridges it. What is no longer caught:
a 7-gram that includes any token of one of those two literal strings (on the pinned 70-row draft, 662 of 13601 grams,
0 gained, the offending set unchanged). What is still caught: every 7-gram of authored words on either side of the
break, any templated phrase of 7 or more tokens that does not contain a literal string, and any salted or variant
form of the strings (a comma for the parentheses, a changed word), which is not matched and counts as prose.
Fixtures F1..F4 (1Cor/review/tool_fixes/fixtures_tf2.py) gate this.
Rom V1 (2026-12-09, attempt rom_review_tooling_v1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)), under the class
boss TB's class A ruling (claude-fable-5-2; Rom/review/landed/ruling_TB_BOOK.json, class A, validator_change (3)) - a
NARROWING of this HARD member, stated in words: the two exact attribution lines of the book's device inventory (Luke: luke_device_inventory.json)
(attribution.greek and attribution.english, read at run time and never typed) are masked before grams are built, each
exact, case-sensitive occurrence replaced by a SEGMENT BREAK exactly as a device key is. They are tried first, so the
whole Greek line is masked rather than only its two TF-2 licence substrings. Kind 1 of the questions file (grams of the
licence line) is then not counted. What is no longer caught: a 7-gram that includes any token of either exact line.
What is still caught: every gram of authored words on either side of the break, and any salted or shortened form of a
line (the writer template's short line, a changed word), which is not matched and counts as prose. A missing or empty
line in the inventory makes the member stop (fail closed). The other classes (C1, S6, T, R, N) do not touch ngram7. Luke adopted V1 unchanged in code on 2026-12-09, on the M8 parent's clearance (REPORTED); Luke's inventory carries both attribution keys.
Tag values (2026-12-14, the coordinating session's ruling for the five lean books) - a NARROWING of this HARD
member, stated in words: in the field strong_or_hebrew_tags_used, a list item that is wholly one Strong's number (a full
match of G or H and 1 to 5 digits) is replaced by a SEGMENT BREAK, so it makes no token and the text on either side of it
never joins. WHY: the tokenizer drops digits, so a list of seven different numbers read as "g g g g g g g" and the list as
repeated wording in about half the rows of the book where this was found. That is a prose rule applied to a structured field (E-43), a false
alarm and not a relaxed check. What is no longer caught: nothing that an author worded. What is still caught: any other
item in that field, such as a sentence, "G3551 law" or a lower-case "g3551", and a number anywhere else in the row. Gated
by _test_ngram7_tags_luke.py.
Usage: ngram7.py rows.jsonl [--gate 10] [more files: rows are pooled]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from luke_lib import GREEK_RUN, load_verse_maps, norm_english


def _mask_greek(m):
    """1Cor logic change (T2): a Greek run is masked as the predecessor's Hebrew run was. greek_lib's GREEK_RUN also
    matches a lone U+2019 apostrophe, so a match holding no Greek letter is left as it stands (English apostrophes
    survive for the arms that read them)."""
    return " " if re.search("[Ͱ-Ͽἀ-῿]", m.group(0)) else m.group(0)

GATE = 10
# citation apparatus: witness-prefixed refs, bare Luke.C.V tokens, MT/WEB
# qualifiers. Stripped BEFORE tokenization (rev-round item 5).
REF_TOKENS = re.compile(
    r"\b(?:web|rp|sbl):\s*Luke\.\d+\.\d+(?:\s*[-–]\s*(?:(?:web|rp|sbl):)?(?:Luke\.)?\d+(?:\.\d+)?)?"
    r"|\bPs\.\d+\.\d+(?:\s*[-–]\s*(?:Luke\.)?\d+(?:\.\d+)?)?"
    r"|\b(?:MT|WEB)\s+\d+[:.]\d+(?:\s*[-–]\s*(?:\d+[:.])?\d+)?"
    r"|\b(?:web|rp|sbl):", re.I)

INVENTORY = Path(__file__).resolve().parent.parent / "luke_device_inventory.json"
TOP_LEVEL_KEYS = ()  # Luke: empty as in the predecessor ports; UNMEASURED against Luke's inventory, not yet written (see the docstring)
TAG_FIELD, TAG, TAG_BREAK = "strong_or_hebrew_tags_used", re.compile(r"[GH][0-9]{1,5}"), "\x1e"   # tag values (from Mark's copy, 2026-12-14)
LICENCE_STRINGS = ("Robinson-Pierpont Byzantine Textform (Unlicense)", "SBLGNT (CC BY 4.0)")  # TF-2: rule 14, exact


def attribution_lines(inv):
    """Rom V1 (TB class A, validator_change (3)): the inventory's exact attribution lines, Greek first."""
    attr = inv.get("attribution") or {}
    lines = [attr.get("greek"), attr.get("english")]
    if not all(isinstance(s, str) and s.strip() for s in lines):
        raise SystemExit(f"ngram7: attribution.greek or attribution.english missing from {INVENTORY.name}")
    return sorted(set(lines), key=lambda s: (-len(s), s))


def device_key_pattern():
    """S1-07: the exact device-class keys (read at run time), longest first, whole-identifier boundaries.
    Rom V1: the inventory's two exact attribution lines are tried first and break segments too."""
    inv = json.loads(INVENTORY.read_text(encoding="utf-8"))
    keys = [k for k in inv["formulae"] if "_" in k]
    for k in TOP_LEVEL_KEYS:
        if k not in inv:
            raise SystemExit(f"ngram7: device key {k} missing from {INVENTORY.name}")
        keys.append(k)
    keys = sorted(set(keys), key=lambda k: (-len(k), k))
    pat = re.compile("|".join(re.escape(s) for s in attribution_lines(inv)) + "|"   # Rom V1: the exact lines first
                     + r"(?:(?<![A-Za-z0-9_])(?:" + "|".join(re.escape(k) for k in keys) + r")(?![A-Za-z0-9_]))|"
                     + "|".join(re.escape(s) for s in LICENCE_STRINGS))   # TF-2: the licence strings break segments too
    return pat, len(keys)


def rows_from(p: Path):
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix == ".jsonl":
        return [json.loads(l) for l in text.splitlines() if l.strip()]
    data = json.loads(text)
    if isinstance(data, dict):
        return data.get("decisions", [v for v in data.values() if isinstance(v, dict)])
    return data


def prose(row, break_tags=True) -> str:
    parts = []

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                # excluded: refs/ids/spans PLUS machine-added provenance keys
                # (writer_*/attempt/routing tokenize into shared frames — the
                # Neh lesson-d class; Tier-0 correction logged 2026-08-10,
                # Jer v0 run: 43-row false RED from combine-added provenance)
                # patch prov_tools_p2 (2026-08-18, corpus-run finding, same
                # class as p1): unit_type + parent_collection are mandated
                # structural enums/range-strings, not authored prose — their
                # fixed values ("single_proverb", "C2 Luke.1.1-...") tokenize
                # into shared frames across hundreds of rows. confidence is a
                # 1-token enum, excluded for the same reason.
                # patch eccl_tools_p4 (2026-08-19, rows_v1 rev-round finding,
                # same class as p2): wj_or_red_letter_considered carries the
                # MANDATED fixed 6-token sentence ("not applicable in the OT
                # substrate") on every row — it concatenates into the next
                # string field and crossed the gate once phase-1 repairs made
                # 12 rows' following-field openings uniform. review_status is
                # a mandated 1-token enum, excluded on the same ground. Fixed
                # mandated field VALUES are not authored prose.
                # patch isa_tools_i4 (2026-08-26, combined-corpus run, same
                # class as p2/p4): book + model_id carry the MANDATED fixed
                # values "Jer" / "M8_fable" on every row (the Jer run; Luke rows carry "Luke" and are excluded the same way) — they chained into
                # the next field's common opener ("jer m fable this unit
                # opens at", 19 rows) at 225-row scale. Fixed mandated field
                # VALUES are not authored prose.
                if k not in ("boundary_evidence_refs", "span", "decision_id",
                             "chunk_id", "writer_part", "writer_decision_id",
                             "writer_attempt_id", "attempt_id", "routing_used",
                             "unit_type", "parent_collection", "confidence",
                             "wj_or_red_letter_considered", "review_status",
                             "book", "model_id"):
                    if break_tags and o is row and k == TAG_FIELD and isinstance(v, list):
                        for x in v:   # tag values (from Mark's copy, 2026-12-14): a bare Strong's number is an identifier; anything else is prose
                            parts.append(TAG_BREAK) if isinstance(x, str) and TAG.fullmatch(x) else walk(x)
                        continue
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
        elif isinstance(o, str):
            parts.append(o)
    walk(row)
    return " ".join(parts)


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    gate = GATE
    if "--gate" in sys.argv:
        gate = int(sys.argv[sys.argv.index("--gate") + 1])
        args = [a for a in args if a != str(gate)]
    full_ids = "--full-ids" in sys.argv   # 2026-09-06 opt-in: list EVERY row id per offending gram (CWO-1 order building)
    web, _ = load_verse_maps()
    webtext = norm_english(" ".join(d["text"] for d in web.values())).lower()
    web_tokens = re.findall(r"[a-z]+", webtext)
    web_7grams = {" ".join(web_tokens[i:i + 7]) for i in range(len(web_tokens) - 6)}

    keys_re, n_keys = device_key_pattern()
    no_strip = "--no-key-strip" in sys.argv   # regression/equality fixture only; the gate always strips
    grams: dict[str, set[str]] = {}
    n = 0
    for f in args:
        for row in rows_from(Path(f)):
            if not isinstance(row, dict):
                continue
            rid = row.get("decision_id") or f"{Path(f).name}#{n}"
            n += 1
            s = prose(row, break_tags=not no_strip)
            segments = [s] if no_strip else [p for q in keys_re.split(s) for p in q.split(TAG_BREAK)]   # S1-07: a removed key is a segment break; so is a bare tag value
            for seg in segments:
                seg = GREEK_RUN.sub(_mask_greek, seg)
                seg = re.sub(r"“[^”]*”", " ", seg)
                seg = REF_TOKENS.sub(" ", seg)          # rev-round: citation apparatus
                toks = re.findall(r"[a-z]+", norm_english(seg).lower())
                for i in range(len(toks) - 6):
                    g = " ".join(toks[i:i + 7])
                    if g in web_7grams:
                        continue
                    grams.setdefault(g, set()).add(rid)
    offenders = sorted(((g, sorted(ids)) for g, ids in grams.items() if len(ids) >= gate),
                       key=lambda x: -len(x[1]))
    worst = sorted(((len(ids), g) for g, ids in grams.items()), reverse=True)[:5]
    if "--dump-grams" in sys.argv:   # fixture support: every gram with its row set
        print(json.dumps({g: sorted(ids) for g, ids in grams.items()}, ensure_ascii=False))
        return 0
    print(json.dumps({"rows": n, "gate": gate, "device_keys_stripped": 0 if no_strip else n_keys,
                      "offending_7grams": [{"gram": g, "rows": len(ids), "row_ids": (ids if full_ids else ids[:15])}
                                           for g, ids in offenders],
                      "worst_reuse": [{"rows": c, "gram": g} for c, g in worst],
                      "status": "GREEN" if not offenders else "RED"},
                     ensure_ascii=False, indent=1))
    return 1 if offenders else 0


if __name__ == "__main__":
    raise SystemExit(main())
