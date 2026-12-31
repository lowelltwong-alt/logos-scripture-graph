#!/usr/bin/env python3
"""Pre-launch LAUNCH-MESSAGE check (ledger E-62, 2026-09-23): a subagent is launched only with a message that carries,
itself, every piece the campaign's controls require. The brief carrying them is not enough.

WHY. Ledger OW-11-h (2026-09-11) made the owner's exception travel in every LAUNCH message, after an author lane that
followed its own global policy read the registry's Fable-5-only rule, saw no exception, and stopped. E-13 made the
research-context preamble a launch-message item; E-19 made the no-check line and the exact-path law launch-message
items. All of these were held in the orchestrator's working notes, and no tool enforced them. An audit of the
orchestrating session's own launches (2026-09-23) found 42 of 207 carrying none of the exact strings, inline or in a
message file, from 2026-09-16 on. This tool is the enforcement: write the launch message to a file, run this check,
launch only on MATCH, and pass the file's exact text as the prompt.

A MATCH requires all of the following:
  - every COMMON string below, verbatim, and every string of the AUTHORITY that covers --book;
  - one line 'BRIEF: <absolute path> sha256 <64 hex>' whose file exists at that digest;
  - that brief passing _brief_pin_check.py with MATCH (amended 2026-09-23, ledger E-62 sibling audit): the v10 delta
    lanes launched on a brief whose 4-column pin table the pin check could not read (NO_TABLE, exit 2). The pin check
    failed closed and was then not obeyed, so NO_TABLE and DRIFT are gaps here;
  - --book inside an owner's grant, and that grant not expired. Each grant names its books, its own required strings
    and the receipt whose existence ends it:
      OW-11 ("Yes: Ezekiel, then Daniel"): Ezek and Dan; expires at receipts/Dan_completion.json (Daniel's close).
      OW-36 ("Your six-book queue (Recommended)", amended 2026-10-14 additively): 1Cor, John, Rom, Rev, Heb, Matt,
        each expiring at its OWN receipts/<Book>_completion.json, with an NT research preamble (the Hebrew Bible
        preamble is false for these books).
      OW-48 ("Yes: Acts, Mark and Luke (Recommended)", 2026-12-09): Acts, Mark, Luke, each expiring at its OWN
        receipts/<Book>_completion.json, with the same NT research preamble and the exact three-name list.
        Hebrews and Matthew stay under OW-36.
    A book outside every grant is refused until the owner grants a new one and this table is amended under a ledger
    entry.
  Every expiry receipt is read under M8 (the parent of SP), where _close_book.py writes receipts/<Book>_completion.json.
    WHY (2026-12-09, Acts session, MEASURED): this check read them under SP (sp_durable/receipts/), a folder that does
    not exist, so no grant ever expired: Dan, 1Cor and John messages still MATCHed after their closes.
  - THE LANE'S MODEL (2026-12-14, ledger OW-49; fault found by the Fable review). The OW-48 paragraph said "Every role
    runs on claude-opus-5-5", which is false for OW-49's two blind readers, one Fable and one Sonnet. A message now
    carries one lane sentence, 'This lane (role: R) runs on M ...', built by lane_sentence(), and:
      * the sentence is exactly what lane_sentence() builds from the ledger for that book, role and model, and no other
        model id stands in the message;
      * the lane's model is known: the pinned brief holds one line 'LANE-MODEL: <model id>', or --lane-model gives it;
      * the model the message states is the lane's model.
    A message in the older wording ("Every role runs on M", "this lane runs on M") keeps its old verdict while neither
    the brief nor the command line names a lane model; once one does, the stated model must equal it.
    NOT SEEN HERE: the model the launch call itself is given. The caller passes --lane-model with that value, and the
    launch receipt records it.
Exit 0 on MATCH; 1 on any gap; 2 on a usage error. Read-only.

A builder takes an OW-48 authority paragraph from authority_paragraph(book, role=..., model=...), never composing it
(OW-43 a and c). It reads each entry's line range from the ledger itself and refuses while the entry is absent, so no
message can be built before its grant is recorded. Role and model are required: a call without them is refused. A book
of OW-49 whose grant is OW-36 (Hebrews, Matthew) takes only lane_sentence() and puts it in its own paragraph.

Usage: _launch_message_check.py --book Dan --message <file> [--lane-model claude-fable-5-2]
       _launch_message_check.py --selftest"""
import argparse
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

SP = Path(__file__).resolve().parent.parent
COMMON = [
    ("ledger path to verify", "M8_fable\\ERROR_PATTERN_LEDGER.v1.md"),
    ("no-mutation statement", "never runs git, never writes a receipt and never touches the registry"),
    ("E-19 affirmative no-check line", "Never run any existence check, listing, glob or recursive search"),
    ("E-19 exact-path law", "State in your final message that you ran no listing and no glob"),
]
OW11 = [
    ("E-13 research-context preamble",
     "RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Hebrew Bible"),
    ("OW-11 owner's answer on authority", "Yes: Ezekiel, then Daniel"),
    ("OW-11 owner's answer on recording", "M8 log only"),
    ("OW-11 authorization_ref", "lowell_chat_2026-09-10_m8_opus_orchestration_ezek_dan"),
]
OW36 = [
    ("E-13 research-context preamble (NT)",
     "RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament"),
    ("OW-36 authority heading", "AUTHORITY (OW-36"),
    ("OW-36 owner's answer", "Your six-book queue (Recommended)"),
    ("OW-36 authorization_ref", "lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue"),
    # Owner answer (b), 2026-12-09 (ledger OW-43, E-93): the exact six-name list. WHY: a port's book-name swap rewrote
    # the list in Revelation's message to "1 Corinthians, Rom, Revelation, Revelation, ..."; every string above still
    # matched, and only the Revelation prelaunch gate caught it. A damaged authority line must not MATCH.
    ("OW-36 six-book list, verbatim", "1 Corinthians, John, Romans, Revelation, Hebrews and Matthew"),
]
# OW-48 (2026-12-09): the owner's words in the Revelation session, "lets launch 5 more books to chunk in paralell jsu
# tlaunch them in parale chats", and his answer in the Acts session confirming the three books outside OW-36.
OW48 = [
    ("E-13 research-context preamble (NT)",
     "RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament"),
    ("OW-48 authority heading", "AUTHORITY (OW-48"),
    ("OW-48 owner's answer", "Yes: Acts, Mark and Luke (Recommended)"),
    ("OW-48 authorization_ref", "lowell_chat_2026-12-09_m8_opus_orchestration_acts_mark_luke"),
    ("OW-48 three-book list, verbatim", "for three more books: Acts, Mark and Luke."),
]
OW48_WORDS = "lets launch 5 more books to chunk in paralell jsu tlaunch them in parale chats"
OW48_PARAGRAPH = (
    "AUTHORITY (OW-48; it travels in this message, per OW-11-h). The owner authorized this Opus orchestration and its "
    "subagents for three more books: Acts, Mark and Luke. The owner's words, verbatim: \"" + OW48_WORDS + "\". The "
    "owner's answer confirming the three books, verbatim: \"Yes: Acts, Mark and Luke (Recommended)\". authorization_ref: "
    "lowell_chat_2026-12-09_m8_opus_orchestration_acts_mark_luke. You may verify this in the ledger {ledger} (OW-48, "
    "lines {lines}; read that range only). {lane} "
    "Within that grant this subagent writes only in its own OUT directory. It never runs git, never writes a receipt "
    "and never touches the registry.")
# OW-49 (2026-12-14): for these five books two blind full-read readers, one Fable and one Sonnet; Fable also rules in the
# confirm pass where the two readers disagree on a boundary. Opus writes, fixes and builds. Opus is never a reader.
OW49_BOOKS = {"Heb", "Matt", "Acts", "Mark", "Luke"}
OPUS, FABLE, SONNET = "claude-opus-5-5", "claude-fable-5-2", "claude-sonnet-5-5"
ROLE_MODELS = {"phase0": {OPUS}, "writer": {OPUS}, "fix": {OPUS}, "confirm": {OPUS, FABLE}, "reader": {FABLE, SONNET}}
LANE_OPUS = "This lane (role: {role}) runs on {model}, as a recorded grader_fallback (OW-25)."
LANE_OW49 = (
    "This lane (role: {role}) runs on {model} under OW-49 (the same ledger, lines {lines}; read that range only), which "
    "gives Hebrews, Matthew, Acts, Mark and Luke two blind full-read reviewers, one Fable and one Sonnet.")
LANE = re.compile(r"This lane \(role: ([^)]*)\) runs on (claude-[a-z0-9-]*[a-z0-9])")
OLD_LANE = re.compile(r"(?:Every role|[Tt]his lane) runs on (claude-[a-z0-9-]*[a-z0-9])")   # the wordings before OW-49
MODEL_ID = re.compile(r"claude-[a-z]+-[0-9](?:[0-9-]*[0-9])?")
BRIEF_MODEL = re.compile(r"^LANE-MODEL: (\S+)[ \t]*$", re.M)
# book -> (grant, the grant's own strings, the receipt under M8 whose existence ends the grant for that book)
AUTHORITY = {"Ezek": ("OW-11", OW11, "receipts/Dan_completion.json"),
             "Dan": ("OW-11", OW11, "receipts/Dan_completion.json")}
for _b in ("1Cor", "John", "Rom", "Rev", "Heb", "Matt"):
    AUTHORITY[_b] = ("OW-36", OW36, "receipts/%s_completion.json" % _b)
for _b in ("Acts", "Mark", "Luke"):
    AUTHORITY[_b] = ("OW-48", OW48, "receipts/%s_completion.json" % _b)
LEDGER_NAME = "ERROR_PATTERN_LEDGER.v1.md"
HEADING = re.compile(r"^## ")
REQUIRED = COMMON + OW11                    # the OW-11 message shape, kept under its old name
EXCEPTION_BOOKS = {"Ezek", "Dan"}           # OW-11, kept under its old name
EXPIRY_RECORD = "receipts/Dan_completion.json"
BRIEF = re.compile(r"^BRIEF: (.+?) sha256 ([0-9a-f]{64})\s*$", re.M)
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _brief_pin_check import check as brief_pin_check  # noqa: E402  (sp, brief) -> {verdict: MATCH|DRIFT|NO_TABLE}


def model_gaps(m8, book, text, brief_texts, lane_model=None):
    """Gaps between the model the message states and the lane's model (the brief's LANE-MODEL line, --lane-model)."""
    gaps = []
    named = [x for b in brief_texts for x in BRIEF_MODEL.findall(b)]
    if len(named) > 1:
        gaps.append("the brief holds %d LANE-MODEL lines" % len(named))
    known = set(named) | ({lane_model} if lane_model else set())
    if len(known) > 1:
        gaps.append("the lane's model is given two ways: %s" % ", ".join(sorted(known)))
    lanes = LANE.findall(text)
    if text.count("This lane (role:") != len(lanes) or len(lanes) > 1:
        gaps.append("the message must hold one readable lane sentence, not %d" % text.count("This lane (role:"))
    for role, model in lanes:
        try:
            if lane_sentence(book, role, model, m8) not in text:
                gaps.append("the lane sentence differs from the one built for %s, role %s, %s" % (book, role, model))
        except SystemExit as e:
            gaps.append(str(e))
        others = sorted(set(MODEL_ID.findall(text)) - {model})
        if others:
            gaps.append("the message names another model: %s" % ", ".join(others))
        if not known:
            gaps.append("the lane's model is unknown: no LANE-MODEL line in the brief and no --lane-model")
    if known:
        stated = {m for _, m in lanes} | set(OLD_LANE.findall(text))
        if stated != known:
            gaps.append("the message states %s, the lane runs on %s"
                        % (", ".join(sorted(stated)) or "no model", ", ".join(sorted(known))))
    return gaps


def check(sp, book, text, lane_model=None):
    grant = AUTHORITY.get(book)
    if grant is None:
        gaps = [name for name, s in COMMON if s not in text]
        gaps.append("book %s is outside every owner grant (OW-11, OW-36)" % book)
    else:
        name_, strings, expiry = grant
        gaps = [name for name, s in COMMON + strings if s not in text]
        if (sp.parent / expiry).is_file():
            gaps.append("the %s grant for %s has expired: %s exists" % (name_, book, expiry))
    briefs, brief_texts = BRIEF.findall(text), []
    if not briefs:
        gaps.append("no 'BRIEF: <path> sha256 <hex>' line")
    for path, digest in briefs:
        p = Path(path)
        if not p.is_file():
            gaps.append("brief missing: %s" % path)
        elif hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            gaps.append("brief drift: %s" % path)
        else:
            brief_texts.append(p.read_text(encoding="utf-8"))
            pins = brief_pin_check(sp, p)
            if pins["verdict"] != "MATCH":
                gaps.append("brief pin check %s: %s" % (pins["verdict"], path))
    return gaps + model_gaps(sp.parent, book, text, brief_texts, lane_model)


def ledger_range(m8, grant):
    """(first, last) 1-based lines of the ledger entry '## OWNER DIRECTIVE <grant> (' up to the next '## ' heading,
    trailing blank lines dropped; None if the entry is absent or its heading occurs more than once."""
    lines = (Path(m8) / LEDGER_NAME).read_text(encoding="utf-8").splitlines()
    head = "## OWNER DIRECTIVE %s (" % grant
    starts = [i for i, x in enumerate(lines) if x.startswith(head)]
    if len(starts) != 1:
        return None
    end = next((j for j in range(starts[0] + 1, len(lines)) if HEADING.match(lines[j])), len(lines))
    while end > starts[0] + 1 and not lines[end - 1].strip():
        end -= 1
    return starts[0] + 1, end


def lane_sentence(book, role, model, m8=None):
    """The one sentence that says which model this lane runs on, and on whose word. Refuses a missing or unknown role, a
    model the role may not run on, a reader outside OW-49's five books, and OW-49 absent from the ledger."""
    m8 = Path(m8) if m8 else SP.parent
    if not role or not model:
        raise SystemExit("REFUSED: role and model are required since 2026-12-14 (OW-49), for example role='writer', "
                         "model='%s'; the paragraph says which model THIS lane runs on" % OPUS)
    if role not in ROLE_MODELS:
        raise SystemExit("REFUSED: unknown role %r; known: %s" % (role, ", ".join(sorted(ROLE_MODELS))))
    if model not in ROLE_MODELS[role]:
        raise SystemExit("REFUSED: role %s may not run on %s; allowed: %s" % (role, model, ", ".join(sorted(ROLE_MODELS[role]))))
    if model == OPUS:
        return LANE_OPUS.format(role=role, model=model)
    if book not in OW49_BOOKS:
        raise SystemExit("REFUSED: %s is not an OW-49 book; %s has no grant there for role %s" % (book, model, role))
    rng = ledger_range(m8, "OW-49")
    if rng is None:
        raise SystemExit("REFUSED: the ledger has no single '## OWNER DIRECTIVE OW-49 (' entry")
    return LANE_OW49.format(role=role, model=model, lines="%d-%d" % rng)


def authority_paragraph(book, m8=None, role=None, model=None):
    """The OW-48 authority paragraph for --book and this lane's role and model (both required), with the ledger path and
    the entries' line ranges filled from the ledger itself. Refuses a book outside OW-48, a missing role or model, and
    an entry that is absent or duplicated."""
    m8 = Path(m8) if m8 else SP.parent
    grant = AUTHORITY.get(book)
    if grant is None or grant[0] != "OW-48":
        raise SystemExit("REFUSED: %s is not an OW-48 book; its authority paragraph is not built here" % book)
    rng = ledger_range(m8, "OW-48")
    if rng is None:
        raise SystemExit("REFUSED: the ledger has no single '## OWNER DIRECTIVE OW-48 (' entry yet")
    text = OW48_PARAGRAPH.format(ledger=str(m8 / LEDGER_NAME), lines="%d-%d" % rng,
                                 lane=lane_sentence(book, role, model, m8))
    missing = [n for n, s in OW48[1:] + COMMON[:2] if s not in text]
    if missing:
        raise SystemExit("REFUSED: the OW-48 paragraph lacks %s" % ", ".join(missing))
    return text


def selftest():
    with tempfile.TemporaryDirectory() as td:
        m8 = Path(td) / "M8_fable"         # receipts and the ledger live under M8, the parent of SP
        sp = m8 / "sp_durable"
        sp.mkdir(parents=True)
        (sp / "In.txt").write_bytes(b"input\n")
        in_sha = hashlib.sha256(b"input\n").hexdigest()
        brief = sp / "B.md"
        brief.write_bytes(("| `SP\\In.txt` | `%s` |\n" % in_sha).encode("utf-8"))
        digest = hashlib.sha256(brief.read_bytes()).hexdigest()
        tail = "\nBRIEF: %s sha256 %s\n" % (brief, digest)
        good = "\n".join(s for _, s in REQUIRED) + tail
        good_nt = "\n".join(s for _, s in COMMON + OW36) + tail
        assert digest in good
        # the v10 shape: a 4-column pin table that _brief_pin_check.py reads as NO_TABLE
        wide = sp / "W.md"
        wide.write_bytes(("| `SP\\In.txt` | `%s` | 1 | input |\n" % in_sha).encode("utf-8"))
        wide_msg = good.replace(str(brief), str(wide)).replace(digest, hashlib.sha256(wide.read_bytes()).hexdigest())
        # a brief whose pinned input has drifted
        stale = sp / "S.md"
        stale.write_bytes(("| `SP\\In.txt` | `%s` |\n" % ("0" * 64)).encode("utf-8"))
        stale_msg = good.replace(str(brief), str(stale)).replace(digest, hashlib.sha256(stale.read_bytes()).hexdigest())
        cases = [("full message", good, "Dan", 0)]
        for name, s in REQUIRED:
            cases.append(("without " + name, good.replace(s, ""), "Dan", 1))
        cases += [("brief pin check NO_TABLE (4-column table)", wide_msg, "Dan", 1),
                  ("brief pin check DRIFT", stale_msg, "Dan", 1),
                  ("wrong brief digest", good.replace(digest, "0" * 64), "Dan", 1),
                  ("no BRIEF line", "\n".join(s for _, s in REQUIRED), "Dan", 1),
                  ("book outside every grant", good, "Gen", 1),
                  ("book outside every grant, NT shape", good_nt, "Gal", 1),   # was Mark until OW-48 granted it
                  # OW-36 (2026-10-14): each queue book MATCHes only on the NT shape
                  ("1Cor full NT message", good_nt, "1Cor", 0),
                  ("Matt full NT message", good_nt, "Matt", 0),
                  ("1Cor on the OW-11 message", good, "1Cor", 1),
                  ("Dan on the OW-36 message", good_nt, "Dan", 1),
                  ("1Cor NT shape with the Hebrew Bible preamble",
                   good_nt.replace(OW36[0][1], OW11[0][1]), "1Cor", 1),
                  # owner answer (b), 2026-12-09: the damaged list of the Revelation near-miss is refused, a list with
                  # a book dropped is refused, and the exact list is accepted
                  ("Rev NT message with the exact OW-36 list", good_nt, "Rev", 0),
                  ("Rev NT message with the damaged OW-36 list (2026-12-09 near-miss)",
                   good_nt.replace("1 Corinthians, John, Romans, Revelation, Hebrews and Matthew", "1 Corinthians, Rom, Revelation, Revelation, Hebrews and Matthew"), "Rev", 1),
                  ("Rev NT message with a book dropped from the OW-36 list",
                   good_nt.replace("1 Corinthians, John, Romans, Revelation, Hebrews and Matthew", "1 Corinthians, Romans, Revelation, Hebrews and Matthew"), "Rev", 1)]
        for name, s in COMMON + OW36:
            cases.append(("1Cor without " + name, good_nt.replace(s, ""), "1Cor", 1))
        # OW-48 (2026-12-09): Acts, Mark and Luke MATCH only on their own shape; Hebrews and Matthew stay on OW-36
        good_48 = "\n".join(s for _, s in COMMON + OW48) + tail
        cases += [("Acts full OW-48 message", good_48, "Acts", 0),
                  ("Mark full OW-48 message", good_48, "Mark", 0),
                  ("Luke full OW-48 message", good_48, "Luke", 0),
                  ("Acts on the OW-36 message", good_nt, "Acts", 1),
                  ("Mark on the OW-36 message", good_nt, "Mark", 1),
                  ("Heb on the OW-48 message", good_48, "Heb", 1),
                  ("Matt on the OW-48 message", good_48, "Matt", 1),
                  ("Rev on the OW-48 message", good_48, "Rev", 1),
                  ("Gal on the OW-48 message", good_48, "Gal", 1),
                  ("Luke with a damaged three-book list",
                   good_48.replace("Acts, Mark and Luke.", "Acts, Luke and Luke."), "Luke", 1),
                  ("Acts with a book dropped from the three-book list",
                   good_48.replace("Acts, Mark and Luke.", "Acts and Luke."), "Acts", 1),
                  ("Mark with the Hebrew Bible preamble", good_48.replace(OW48[0][1], OW11[0][1]), "Mark", 1)]
        for name, s in COMMON + OW48:
            cases.append(("Mark without " + name, good_48.replace(s, ""), "Mark", 1))
        fails = []
        for label, text, book, want in cases:
            got = 1 if check(sp, book, text) else 0
            if got != want:
                fails.append(label)
        n = len(cases)
        # authority_paragraph: refused before the ledger entry exists, refused for a non-OW-48 book, and once the entry
        # exists the built paragraph plus the E-19 lines and a BRIEF line MATCH for each OW-48 book
        led = m8 / LEDGER_NAME
        e19 = "\n".join(s for _, s in COMMON[2:])
        built = {}
        for label, body, book, want in [
                ("paragraph refused: no ledger entry", "## OWNER DIRECTIVE OW-44 (x) - y\n\ntext\n", "Acts", "refuse"),
                ("paragraph refused: duplicated entry",
                 "## OWNER DIRECTIVE OW-48 (x) - y\n\na\n## OWNER DIRECTIVE OW-48 (x) - z\n\nb\n", "Acts", "refuse"),
                ("paragraph refused: Heb is an OW-36 book",
                 "## OWNER DIRECTIVE OW-48 (x) - y\n\na\n", "Heb", "refuse"),
                ("paragraph built from a one-entry ledger",
                 "## E-1 (x)\n\nz\n\n## OWNER DIRECTIVE OW-48 (x) - y\n\na\nb\n\n## E-2 (x)\n\nc\n", "Acts", "5-8")]:
            led.write_text(body, encoding="utf-8")
            n += 1
            try:
                text = authority_paragraph(book, m8, "writer", OPUS)
            except SystemExit:
                text = None
            if want == "refuse":
                if text is not None:
                    fails.append(label)
            elif text is None or ("lines %s;" % want) not in text:
                fails.append(label)
            else:
                built[book] = text
        for book in ("Acts", "Mark", "Luke"):
            n += 1
            text = built.get("Acts") and authority_paragraph(book, m8, "writer", OPUS)
            msg = (OW48[0][1] + " (the book named here).\n\n" + (text or "") + "\n\n" + e19 + tail)
            if not text or check(sp, book, msg, OPUS):
                fails.append("built paragraph MATCHes for " + book)
        # OW-49 (2026-12-14): one arm per model and one mismatch each, then the pairs and messages that must be refused
        one = led.read_text(encoding="utf-8")
        led.write_text(one + "\n## OWNER DIRECTIVE OW-49 (x) - y\n\na\n\n## E-3 (x)\n\nd\n", encoding="utf-8")
        tails = {}
        for m in (OPUS, FABLE, SONNET):
            b = sp / ("L_%s.md" % m)
            b.write_bytes(("LANE-MODEL: %s\n| `SP\\In.txt` | `%s` |\n" % (m, in_sha)).encode("utf-8"))
            tails[m] = "\nBRIEF: %s sha256 %s\n" % (b, hashlib.sha256(b.read_bytes()).hexdigest())
        twice = sp / "L_twice.md"
        twice.write_bytes(("LANE-MODEL: %s\nLANE-MODEL: %s\n| `SP\\In.txt` | `%s` |\n" % (FABLE, FABLE, in_sha)).encode("utf-8"))
        tails["twice"] = "\nBRIEF: %s sha256 %s\n" % (twice, hashlib.sha256(twice.read_bytes()).hexdigest())

        def msg49(role, m, brief_of=None, book="Mark"):
            return (OW48[0][1] + " (the book named here).\n\n" + authority_paragraph(book, m8, role, m) + "\n\n" + e19
                    + (tails[brief_of] if brief_of else tail))

        fab, son, opu = msg49("reader", FABLE, FABLE), msg49("reader", SONNET, SONNET), msg49("writer", OPUS, OPUS)
        heb = good_nt.replace(tail, "") + "\n" + lane_sentence("Heb", "reader", SONNET, m8) + tails[SONNET]
        arms = [("Opus writer", opu, "Mark", None, 0), ("Fable reader", fab, "Mark", None, 0),
                ("Sonnet reader", son, "Mark", None, 0), ("Fable confirm", msg49("confirm", FABLE, FABLE), "Mark", None, 0),
                ("Fable reader, the launch model given too", fab, "Mark", FABLE, 0),
                ("Sonnet reader of an OW-36 book", heb, "Heb", None, 0),
                ("Opus message, Fable lane", msg49("writer", OPUS, FABLE), "Mark", None, 1),
                ("Fable message, Sonnet lane", msg49("reader", FABLE, SONNET), "Mark", None, 1),
                ("Sonnet message, Opus lane", msg49("reader", SONNET, OPUS), "Mark", None, 1),
                ("Fable message and brief, launched on Sonnet", fab, "Mark", SONNET, 1),
                ("Opus message and brief, launched on Fable", opu, "Mark", FABLE, 1),
                ("lane sentence, lane model unknown", msg49("reader", FABLE), "Mark", None, 1),
                ("lane sentence, lane model from the command line only", msg49("reader", FABLE), "Mark", FABLE, 0),
                ("two LANE-MODEL lines", msg49("reader", FABLE, "twice"), "Mark", None, 1),
                ("two lane sentences", fab + lane_sentence("Mark", "reader", FABLE, m8), "Mark", None, 1),
                ("a second model named", fab + "Every role runs on %s." % OPUS, "Mark", None, 1),
                ("a second model named outside any lane wording", fab + "The rows are from %s." % OPUS, "Mark", None, 1),
                ("OW-49 line range altered", re.sub(r"(same ledger, lines )\d+", r"\g<1>1", fab), "Mark", None, 1),
                ("role renamed by hand", opu.replace("role: writer", "role: reader"), "Mark", None, 1),
                ("a reader of a book outside OW-49", heb, "Rev", None, 1),
                ("older wording, brief of a Fable lane",
                 good_48.replace(tail, "") + "\nEvery role runs on %s." % OPUS + tails[FABLE], "Mark", None, 1),
                ("older wording, brief of an Opus lane",
                 good_48.replace(tail, "") + "\nEvery role runs on %s." % OPUS + tails[OPUS], "Mark", None, 0),
                ("older wording, launched on Sonnet", good_48 + "Every role runs on %s." % OPUS, "Mark", SONNET, 1),
                ("older wording, no lane model named", good_48 + "Every role runs on %s." % OPUS, "Mark", None, 0)]
        for label, text, book, given, want in arms:
            n += 1
            if (1 if check(sp, book, text, given) else 0) != want:
                fails.append(label)
        need, pair = "role and model are required", "may not run on"
        refused = [("no role and no model", {}, need), ("no model", {"role": "writer"}, need), ("no role", {"model": OPUS}, need),
                   ("unknown role", {"role": "boss", "model": FABLE}, "unknown role"),
                   ("Opus reader", {"role": "reader", "model": OPUS}, pair),
                   ("Fable writer", {"role": "writer", "model": FABLE}, pair),
                   ("Sonnet fix", {"role": "fix", "model": SONNET}, pair),
                   ("Sonnet confirm", {"role": "confirm", "model": SONNET}, pair)]
        for label, kw, why in refused:
            n += 1
            try:
                authority_paragraph("Mark", m8, **kw)
                fails.append("paragraph built: " + label)
            except SystemExit as e:
                if why not in str(e):
                    fails.append("refused for another reason: " + label)
        n += 1
        if not any("given two ways" in g for g in check(sp, "Mark", fab, SONNET)):
            fails.append("brief and command line name different models: not said")
        led.write_text(one, encoding="utf-8")                  # OW-49 gone from the ledger again
        n += 3
        try:
            lane_sentence("Mark", "reader", FABLE, m8)
            fails.append("reader sentence built with OW-49 absent from the ledger")
        except SystemExit:
            pass
        if not check(sp, "Mark", fab):
            fails.append("Fable reader MATCHes with OW-49 absent from the ledger")
        if check(sp, "Mark", opu):
            fails.append("an Opus writer does not need OW-49")
        stages = [(EXPIRY_RECORD, [("exception expired at Daniel's close", "Dan", good, 1),
                                   ("Ezekiel also expired at Daniel's close", "Ezek", good, 1),
                                   ("1Cor unaffected by Daniel's close", "1Cor", good_nt, 0)]),
                  ("receipts/1Cor_completion.json", [("1Cor expired at its own close", "1Cor", good_nt, 1),
                                                     ("John unaffected by 1Cor's close", "John", good_nt, 0)]),
                  ("receipts/Acts_completion.json", [("Acts expired at its own close", "Acts", good_48, 1),
                                                     ("Mark unaffected by Acts's close", "Mark", good_48, 0),
                                                     ("Heb unaffected by Acts's close", "Heb", good_nt, 0)])]
        # a receipt under SP is not a close: _close_book.py writes M8/receipts (the 2026-12-09 expiry-path defect)
        (sp / "receipts").mkdir()
        (sp / "receipts" / "Luke_completion.json").write_text("{}", encoding="utf-8")
        n += 1
        if check(sp, "Luke", good_48):
            fails.append("a receipt under SP/receipts does not end the Luke grant")
        (m8 / "receipts").mkdir()
        for receipt, late in stages:      # each receipt is written under M8 before its own stage only
            (m8 / receipt).write_text("{}", encoding="utf-8")
            for label, book, text, want in late:
                got = 1 if check(sp, book, text) else 0
                if got != want:
                    fails.append(label)
            n += len(late)
    print(json.dumps({"selftest": "PASS" if not fails else "FAIL", "cases": n, "fails": fails}))
    return 0 if not fails else 1


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--book")
    ap.add_argument("--message")
    ap.add_argument("--lane-model", help="the model the launch call will be given")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not (a.book and a.message):
        ap.print_usage()
        return 2
    raw = Path(a.message).read_bytes()
    gaps = check(SP, a.book, raw.decode("utf-8"), a.lane_model)
    from m8_execution_efficiency import check_launch
    gaps.extend(check_launch(SP.parent, raw.decode("utf-8"),
                            [p for p, h in BRIEF.findall(raw.decode("utf-8"))]))
    stated = sorted({m for _, m in LANE.findall(raw.decode("utf-8"))} | set(OLD_LANE.findall(raw.decode("utf-8"))))
    print(json.dumps({"verdict": "MATCH" if not gaps else "REFUSED", "gaps": gaps, "book": a.book, "states_model": stated,
                      "message_sha256": hashlib.sha256(raw).hexdigest()}, ensure_ascii=False))
    return 0 if not gaps else 1


if __name__ == "__main__":
    raise SystemExit(main())
