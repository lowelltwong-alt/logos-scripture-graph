"""Scripture wording check (owner rule of 2027-01-01: Scripture is true).

Fails when our own published words call Scripture untrue (class A), or use a
technical word that reads that way (class B). It reads every text value, key and
label in the files named in SCOPE.

  python scripts/validate_scripture_wording.py [--root DIR] [--list LIST.json] [--json OUT]

Exit 0 = clean. 1 = wording found, or a bad or unused listed place.
2 = something could not be read, or nothing was read. It never changes a file.

The list (LIST below) names exact places only: one file, one record, one field,
one word and one exact text (by sha256). If any of them changes, the entry stops
working and the place is read again. It has two parts:
  exceptions  reviewed places where the word is right, such as "myths" in 1 Timothy 1:4;
  old_record  earlier wording kept as history. This part may only shrink (MAX_OLD).
This check finds words. It cannot find doubt written in ordinary words, and it does
not read working records outside SCOPE: a reviewer must still read for meaning.
"""
import argparse, functools, hashlib, json, pathlib, re, sys, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[1]
M8 = ".ai/scratch/multi_model_bible_chunking/M8_fable"
LIST = M8 + "/checks/scripture_wording_places.json"
MAX_OLD = 82  # never raise this number: new text may not be called old
SCOPE = (  # files and folders read by this check
    M8 + "/book_chunks",
    M8 + "/book_strategy",
    M8 + "/whole_bible_chunk_map.jsonl",
    M8 + "/atlas_candidate_feed.jsonl",
    M8 + "/frontier_escalation_queue.jsonl",
    M8 + "/low_confidence_register.jsonl",
    M8 + "/LEAN_BOOK_PROCESS.v1.md",
    M8 + "/METHOD_PROPOSER_BRIEF.md",
    M8 + "/M8_PUBLIC_TRANSPARENCY_README.md",
    "docs/bible-chunking-campaign",
    "config",
    "AGENTS.md",
    "README.md",
)
NOT_READ = (  # these two files must name the words they forbid; a reviewer reads them
    "docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULES.md",
    "docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md",
)

ID_KEYS = ("chunk_decision_id", "decision_id", "span_id", "chunk_id", "id", "record_id", "issue_id", "name")
RULES = [  # class, family, pattern (run on normalised text: lower case kept, _ and camelCase split)
 ("A", "legend", r"(?i)\blegend(?:s|ary)?\b"),
 ("A", "myth", r"(?i)\bmyth(?:s|ic|ical|ological|ology|ologies|ologi[sz]ed)?\b"),
 ("A", "fiction", r"(?i)\b(?:fiction(?:al|s)?|fabricated (?:account|story|narrative|speech)|folk ?lore|sagas?|novellas?|folk[- ]?(?:tales?|narratives?|songs?|motifs?|stor(?:y|ies)))\b"),
 ("A", "fiction", r"\bfables?\b"),  # small letter only: "Fable" is also the name of an AI model
 ("A", "after the event", r"(?i)\bvaticini\w+|\bex[- ]eventu\b|\bprophe\w+ (?:written )?after the (?:event|fact)\b|\bpost[- ]event\b"),
 ("A", "untrue", r"(?i)\b(?:pious fraud|propaganda|superstiti\w+|unhistorical|ahistorical|not historical|non[- ]historical|never (?:really |actually )?happened|made[- ]up (?:account|story|speech|saying|name|tale)|implausible|exaggerat\w+|embellish\w*)\b"),
 ("A", "untrue", r"(?i)\b(?:scripture|the bible|the text|the narrator|the (?:biblical )?(?:writer|author)|moses|matthew|mark|luke|john|paul|isaiah|daniel|chronicler) (?:is|was|are) (?:mistaken|wrong|in error|confused|inventing)\b"),
 ("B", "alleged", r"(?i)\b(?:alleged(?:ly)?|purported(?:ly)?|supposed(?:ly)?) (?:miracles?|prophe\w+|prediction|resurrection|vision|sign|author\w*|healing|appearance|revelation)\b"),
 ("B", "historicity", r"(?i)\bhistoricity\b|\b(?:miracles?|resurrection|prophecy)\b[^.;]{0,40}\b(?:undecided|unresolved|not decided|not adjudicated)\b"),
 ("B", "tale", r"(?i)\btales?\b|\banecdot\w+|\b(?:miracle|wonder|hero|court|origin|etiological)[- ]stor(?:y|ies)\b|\bstory ?tellers?\b"),
 ("B", "disarray", r"(?i)\bdisarray\w*"),
 ("B", "etiology", r"(?i)\ba?etiolog\w+"),
 ("B", "late editor", r"(?i)\bredact(?:or|ors|ors'|ional|ionally|ion)\b|\beditorial (?:insertion|layers?|seams?|expansion|addition)\b|\b(?:later|secondary) (?:addition|insertion|editor|hand|layer|expansion)s?\b"),
 ("B", "source theory", r"(?i)\bdeuteronomist\w*|\bdtr ?h\b|\bjedp\b|\belohist\w*|\byahwist\w*|\bpriestly (?:source|writer|layer|account)\b|\bholiness code\b|\b(?:form|source)[- ]critic\w*|\bsource[- ]strands?\b|\b(?:two|older|variant|separate) (?:sources|traditions|versions)\b[^.;]{0,40}\b(?:joined|combined|conflated|spliced|stitched|merged|woven|retained)\b"),
 ("B", "writer denied", r"(?i)\b(?:second|third|deutero|trito)[- ]isaiah\b|\bpseud(?:onym|epigraph)\w*|\bdeutero[- ]?pauline\b|\bauthorship (?:is )?disputed\b|\bmaccabean (?:date|dating|composition|author\w*)\b"),
 ("B", "interpolation", r"(?i)\binterpolat\w+"),
 ("B", "hyperbole", r"(?i)\bhyperbol\w+"),
 ("B", "type-scene", r"(?i)\btype[- ]scenes?\b"),
 ("B", "later addition", r"(?i)\b(?:judged|thought|considered|regarded|taken|seen|treated|read|viewed|held|said|suspected|dismissed|explained)(?: to be| as)? an? (?:\w+ ){0,2}(?:additions?|insertions?|expansions?|intrusions?|gloss(?:es)?|accretions?|supplements?)\b"),
 ("B", "later addition", r"(?i)\b(?:may|might|could|must|would) (?:well |probably |possibly |perhaps )?(?:be|have been) an? (?:\w+ ){0,2}(?:additions?|insertions?|expansions?|intrusions?|gloss(?:es)?|accretions?|supplements?)\b"),
 ("B", "later addition", r"(?i)\b(?:is|was|are|were) (?:probably |possibly |likely |perhaps |often )?an? (?:later|secondary|prose|liturgical|editorial|scribal|marginal|post[- ]?exilic) (?:\w+ )?(?:additions?|insertions?|expansions?|intrusions?|gloss(?:es)?|accretions?|supplements?)\b"),
 ("B", "later addition", r"(?i)\b(?:later|secondary|subsequent|post[- ]?exilic) (?:\w+ ){1,2}(?:additions?|insertions?|expansions?|intrusions?|gloss(?:es)?|accretions?|supplements?)\b"),
 ("B", "displaced text", r"(?i)\b(?:read|taken|treat(?:ed|ing)?|regarded|seen|judged|viewed|considered|explained|call(?:ed|s)?)\b(?: [\w:.,-]+){0,6}? [\x22'\u201c]?(?:chronologically )?(?:dis|mis)placed\b(?! (?:trust|faith|hope|confidence|zeal))"),
 ("B", "displaced text", r"(?i)\b(?:dis|mis)placed[- ](?:\w+ ){0,2}(?:hypothesis|(?:verses?|text|words?|lines?|passages?|speech(?:es)?|material|sections?|oracles?|psalms?|songs?|sayings?|strophes?|stanzas?|fragments?|chapters?|notices?))\b|\b(?:dis|mis)placement of (?:the |these |this )?(?:\w+ ){0,2}(?:verses?|text|words?|lines?|passages?|speech(?:es)?|material|sections?|oracles?|psalms?|songs?|sayings?|strophes?|stanzas?|fragments?|chapters?|notices?)\b"),
 ("B", "displaced text", r"(?i)\b(?:verses?|text|words?|lines?|passages?|speech(?:es)?|material|sections?|oracles?|psalms?|songs?|sayings?|strophes?|stanzas?|fragments?|chapters?|notices?) (?:\w+ ){0,2}(?:is|are|was|were|has been|have been) (?:\w+ ){0,2}(?:displaced|misplaced|dislocated|transposed)\b|\bout of (?:its |their )(?:original|proper) (?:place|position|order)\b"),
 ("B", "rebuilt text", r"(?i)\breconstructed (?:verses?|text|lines?)\b|\bbook's growth\b|\bgrowth of the (?:book|text|psalm|collection)\b"),
]
RULES = [(c, f, re.compile(p)) for c, f, p in RULES]
TEXT = {".json", ".jsonl", ".yaml", ".yml", ".md", ".txt", ".py", ".toml", ".csv", ".ttl", ".html"}
ZERO = dict.fromkeys(map(ord, "\u00ad\u200b\u200c\u200d\u2060\ufeff"))


MODEL = re.compile(r"(?i)\bclaude[-_ ]fable[\w.-]*|\bM\d+_fable\d*\b|\bfable_(?:boss|end|lane|judge|check|ruling|opus)\w*|\bboss_fable\w*|\bfor_fable_\w+|\bfable-(?:orchestrator-)?authored\b|\bfable(?: orchestrator|_5_orch\w+|-kernels)\b|\bm\d-fable\b|\bmodel \'fable\'|\bopus (?:\u2192|->) fable\b")  # names of AI models and folders


def norm(t):
    t = MODEL.sub(" ", t)
    t = unicodedata.normalize("NFKC", t).translate(ZERO)
    t = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", t)
    t = re.sub(r"[\u2010-\u2014]", "-", t)
    return re.sub(r"[\s_]+", " ", t)


@functools.lru_cache(maxsize=None)  # keys and labels repeat many times
def find(t):
    """All (class, family, words, the words with their surroundings) in one text."""
    n = norm(t)
    return sorted({(c, f, m.group(0), n[max(0, m.start() - 80):m.end() + 80]) for c, f, r in RULES for m in r.finditer(n)})


class Pairs(list):
    """A JSON object kept as pairs, so a repeated key cannot hide a value."""


def walk(v, path, rec):
    if isinstance(v, Pairs):
        d = dict(v)
        for k in ID_KEYS:
            if isinstance(d.get(k), str):
                rec = d[k]
                break
        for k, x in v:
            yield rec, (path + "." + k).strip("."), k, True
            yield from walk(x, (path + "." + k).strip("."), rec)
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from walk(x, path + "[%d]" % i, rec)
    elif isinstance(v, str):
        yield rec, path, v, False


def values(p):
    raw = p.read_bytes().decode("utf-8").replace("\r\n", "\n")  # same result with either line ending
    load = lambda s: json.loads(s, object_pairs_hook=Pairs)
    if p.suffix == ".json":
        yield from walk(load(raw), "", "")
    elif p.suffix == ".jsonl":
        for i, l in enumerate(raw.split("\n"), 1):
            if l.strip():
                yield from walk(load(l), "", "line %d" % i)
    else:  # paragraphs, so that a phrase broken over two lines is still found
        buf = []
        for l in raw.split("\n") + [""]:
            if l.strip():
                buf.append(l)
            elif buf:
                yield "", "paragraph", "\n".join(buf), False
                buf = []


def sha(t):
    return hashlib.sha256(t.encode("utf-8")).hexdigest()


def load_list(f):
    """The reviewed places. Returns ({key: part}, faults)."""
    d = json.loads(f.read_text(encoding="utf-8"))
    bad, keys = [], {}
    if set(d) != {"about", "exceptions", "old_record"}:
        return {}, ["the list must hold exactly: about, exceptions, old_record"]
    if len(d["old_record"]) > MAX_OLD:
        bad.append("old_record has %d entries, more than the fixed %d: it may only shrink" % (len(d["old_record"]), MAX_OLD))
    for part in ("exceptions", "old_record"):
        for i, e in enumerate(d[part]):
            who = "%s %d: " % (part, i)
            if set(e) != {"file", "record", "field", "words", "text_sha256", "reason", "reviewed_by"}:
                bad.append(who + "wrong set of entries")
                continue
            if any(not str(e[k]).strip() for k in ("file", "field", "words", "reason", "reviewed_by")) or "*" in e["file"] + e["record"] + e["field"] + e["words"]:
                bad.append(who + "empty or wildcard entry")
            if not re.fullmatch(r"[0-9a-f]{64}", e["text_sha256"]):
                bad.append(who + "text_sha256 is not a sha256")
            if re.search(r"pending|test run|not an approval|not (yet )?reviewed|\btodo\b|\btbd\b", e["reviewed_by"], re.I):
                bad.append(who + "not reviewed yet")
            if len(e["reason"].split()) < 4:
                bad.append(who + "the reason is too short to review")
            k = (e["file"], e["record"], e["field"], e["words"], e["text_sha256"])
            if k in keys:
                bad.append(who + "the same place is listed twice")
            keys[k] = part
    return keys, bad


def check(root, listing=None, scope=SCOPE):
    root = pathlib.Path(root)
    errors, hits, used, files, nval, todo = [], [], set(), 0, 0, []
    try:
        keys, bad = load_list(listing or root / LIST)
    except (ValueError, OSError, KeyError, TypeError) as e:
        keys, bad = {}, ["cannot read the list: %s" % e]
    for s in scope:
        a = root / s
        found = sorted(x for x in a.rglob("*") if x.is_file()) if a.is_dir() else [a] if a.is_file() else []
        if not found:
            errors.append("not found or empty: " + s)
        todo += found
    for p in todo:
        name = p.relative_to(root).as_posix()
        if name in NOT_READ:
            continue
        for c, f, w, _ in find(name):
            hits.append(dict(file=name, record="", field="(file name)", cls=c, family=f, words=w, text=name))
        if p.suffix.lower() not in TEXT:
            continue
        try:
            for rec, field, t, iskey in values(p):
                nval += 1
                for c, f, w, near in find(t):
                    # a record: its whole text must be unchanged; a page: the words and 80 characters on each side
                    k = (name, rec, field, w, sha(t if p.suffix in (".json", ".jsonl") else near))
                    if k in keys:
                        used.add(k)
                        continue
                    hits.append(dict(file=name, record=rec, field=field, cls=c, family=f, words=w, text=t, near=near, text_sha256=k[4]))
            files += 1
        except (ValueError, OSError, RecursionError) as e:
            errors.append("cannot read %s: %s" % (name, e))
    bad += ["listed but no longer there, remove the entry: %s | %s | %s | %s" % k[:4] for k in keys if k not in used]
    if not files or not nval:
        errors.append("nothing was read")
    return dict(files=files, values=nval, hits=hits, errors=errors, bad_list=bad, listed=len(used))


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--root", default=str(ROOT))
    a.add_argument("--list")
    a.add_argument("--json")
    o = a.parse_args(argv)
    r = check(o.root, pathlib.Path(o.list) if o.list else None)
    for h in r["hits"][:200]:
        print("%s  %s | %s | %s | %s: \"%s\"" % (h["cls"], h["file"], h["record"], h["field"], h["family"], h["words"]))
    for e in (r["bad_list"] + r["errors"])[:200]:
        print("!! " + e)
    print("validate_scripture_wording: read %(files)d files, %(values)d values" % r, "| found", len(r["hits"]), "| listed places", r["listed"])
    if r["hits"]:
        print("See docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULES.md: say what the text says in faithful words.")
    if o.json:
        pathlib.Path(o.json).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    return 2 if r["errors"] else 1 if r["hits"] or r["bad_list"] else 0


if __name__ == "__main__":
    sys.exit(main())
