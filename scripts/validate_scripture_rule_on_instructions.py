"""Check that working instructions carry the Scripture-is-true rule at the top.

The rule text is one file, docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULE_TOP.md.
The list (LIST below) has two parts:
  carry  instruction files that hold the rule themselves;
  bound  files that stay as they are, because other records name their bytes by a
         check code, or because they may change only together with a shared register
         or as a release. A note carries the rule and names each of them by its full
         path. The note stands in the same folder or in a folder above the file, but
         not at the top of the repository for a file further down.

  python scripts/validate_scripture_rule_on_instructions.py [--root DIR] [--list LIST.json]

Exit 0 = every listed file has the rule at its top. 1 = a file, a note or a list
entry is missing or wrong. 2 = the rule or the list could not be read. It never
changes a file.

"At the top" means: only front matter, blank lines and one title line may stand
before the rule. In a YAML file the rule stands first, as comment lines; only
the opening --- may stand before it.
Every file in the places named in WATCHED is taken to be an instruction, so a new one
must be added to the list. An instruction in another place is not found by this check:
whoever adds one must list it. The check reads words. It cannot tell whether a helper obeyed.

It also looks for labels that make Scripture sound made up (LABELS) in every listed
file, bound file and note, and in the planning files of LABEL_FILES. Such a word passes
only where LABEL_PLACES names the exact text, for example a sentence that forbids it.
"Fable" is also the name of an AI model, so outside LABEL_FILES only the small-letter
word standing alone is a fault. A reviewer must watch for the word with a capital.
"""
import argparse, hashlib, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LIST = ".ai/scratch/multi_model_bible_chunking/M8_fable/checks/scripture_rule_instructions.json"
RULE = "docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULE_TOP.md"
RULE_SHA256 = "a419c7e2ad911c0166953e757a6ac5bc82704e971b66c5fcbf5351bccccb3536"  # a change of the rule must be made here too, in plain sight
MIN_CARRY = 58  # the list may grow. Taking a file off it means lowering this number in plain sight
MIN_BOUND = 17  # the same for the bound files and folders
WATCHED = (  # (folder, pattern, must there be at least one)
    (".ai/prompts", "**/*", True),
    (".cursor/commands", "**/*", True),
    (".cursor/rules", "**/*", True),
    ("pipelines", "**/SKILL.md", True),
    (".claude/commands", "**/*", False),
    (".claude/agents", "**/*", False),
    (".claude/skills", "**/SKILL.md", False),
    (".", "AGENTS.md", True),
    (".", "CLAUDE.md", True),
    (".", "AI_FRONT_DOOR.md", True),
    (".", "HANDOFF_PROTOCOL.md", True),
)
LABELS = re.compile(
    r"(?i)(?<![a-z])(?:(?:short|miracle|wonder|court|hero|origin)[-_ ]*stor(?:y|ies)|(?:folk|fairy)?[-_ ]?tales?|legend(?:s|ary)?|myth(?:s|ic|ical|olog\w*)?"
    r"|folk[-_ ]?lor(?:e|ic)\w*|a?etiolog\w*)(?![a-z])"
)
FABLE = re.compile(r"(?<![\w/\\.-])fables?(?![\w/\\-]| 5\b)")  # not "M8_fable", "fable 5.1" or "Fable"
FABLE_ANY = re.compile(r"(?i)(?<![a-z])fables?(?![a-z])")
LABEL_FILES = (  # planning files that name kinds of writing. No AI model is named here, so "fable" is a fault in any form
    ".ai/control/bible_book_literature_prompt_hints.yaml",
    ".ai/control/bible_wide_chunking_research_registry.yaml",
)
OPEN_RECORD = "docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md"
_M8 = ".ai/scratch/multi_model_bible_chunking/M8_fable/"
LABEL_PLACES = (  # (file, exact text, how often, kind). Kinds:
    # forbids  the sentence itself forbids the word
    # model    the word is the name of an AI model
    # sealed   a wrong label in a bound file that cannot change yet. OPEN_RECORD must name the file
    ("AGENTS.md", "No wording, label, note or data field of ours may say or hint that Scripture is untrue, legend, myth or exaggerated.", 1, "forbids"),
    (_M8 + "sp_durable/campaign/HARDNESS_BATCH_BRIEF.md", "also fable shoudl be", 1, "model"),
    (_M8 + "CAMPAIGN_CLOSE_GATE.v1.md", "also fable shoudl be", 1, "model"),
    (_M8 + "CAMPAIGN_CLOSE_GATE.v1.md", "dont fable will prompt me", 1, "model"),
    (_M8 + "CAMPAIGN_CLOSE_GATE.v1.md", "before fable was upgraded to 5.1", 1, "model"),
    (".ai/control/bible_wide_chunking_research_registry.yaml", "How should court tales, visions,", 1, "sealed"),
)


def read(p):
    """The text with plain line ends, whatever the checkout made of them."""
    return p.read_text(encoding="utf-8-sig")


def as_comment(rule):
    return "\n".join(("# " + x).rstrip() for x in rule.split("\n"))


def top_fault(name, text, rule):
    """Why the rule is not at the top of this text, or None."""
    yaml = name.endswith((".yaml", ".yml"))
    want = as_comment(rule) if yaml else rule
    at = ("\n" + text + "\n").find("\n" + want + "\n")
    if at < 0:
        return "does not hold the exact rule"
    lines = text[:at].split("\n")
    while lines and not lines[0].strip():
        lines.pop(0)
    if yaml and lines and lines[0].strip() == "---":
        lines.pop(0)
    elif lines and lines[0].strip() == "---" and "---" in [x.strip() for x in lines[1:]]:
        lines = lines[[x.strip() for x in lines[1:]].index("---") + 2:]
    lines = [x for x in lines if x.strip()]
    if lines and lines[0].startswith("# ") and not yaml:
        lines.pop(0)
    return "holds the rule, but not at the top" if lines else None


def label_faults(name, text, places, strict):
    """Labels that make Scripture sound made up, outside the exact places that are allowed."""
    text, out = " ".join(text.split()), []
    for _, words, times, kind in [x for x in places if x[0] == name]:
        if text.count(words) != times:
            out.append("%s: an allowed text stands there %d times, not %d: %r" % (name, text.count(words), times, words))
        if kind == "forbids" and not re.search(r"(?i)\b(?:no|not|never|nor|don't)\b", words):
            out.append("%s: the allowed text forbids nothing: %r" % (name, words))
        if kind == "model" and LABELS.search(words):
            out.append("%s: the allowed text holds more than a model's name: %r" % (name, words))
        if kind not in ("forbids", "model", "sealed"):
            out.append("%s: unknown kind of allowed text: %r" % (name, kind))
        text = text.replace(words, " | ")
    for pattern in (LABELS, FABLE_ANY if strict else FABLE):
        for m in pattern.finditer(text):
            out.append("%s: a label that makes Scripture sound made up: %r in %r" % (name, m.group().strip(), text[max(0, m.start() - 30):m.end() + 30]))
    return out


def good_path(x):
    return isinstance(x, str) and bool(x.strip()) and not x.startswith("/") and "\\" not in x and "*" not in x and ".." not in x.split("/")


def note_fits(note, f):
    """A whole folder needs its note inside it. A file's note stands beside it or in a folder above, short of the top of the repository."""
    at, p = pathlib.PurePosixPath(note).parent, pathlib.PurePosixPath(f)
    if f.endswith("/"):
        return at == p
    return at == p.parent or (at in p.parents and at != pathlib.PurePosixPath("."))


def load_list(f):
    d = json.loads(read(f))
    if not isinstance(d, dict) or set(d) != {"about", "carry", "bound"} or not isinstance(d["carry"], list) or not isinstance(d["bound"], list):
        raise ValueError("the list must hold exactly: about, carry, bound")
    for e in d["bound"]:
        if not isinstance(e, dict) or set(e) != {"note", "files", "why"} or not isinstance(e["files"], list):
            raise ValueError("each bound entry must hold exactly: note, files, why")
    for x in d["carry"] + [y for e in d["bound"] for y in [e["note"]] + e["files"]]:
        if not good_path(x):
            raise ValueError("not a plain path inside the repository: %r" % (x,))
    return d


def check(root, listing=None, watched=WATCHED, rule_sha=RULE_SHA256, min_carry=MIN_CARRY, min_bound=MIN_BOUND, label_files=LABEL_FILES, places=LABEL_PLACES):
    """Returns (faults, errors, number of files that hold the rule)."""
    root, faults, n = pathlib.Path(root), [], 0
    try:
        rule = read(root / RULE).strip("\n")
        d = load_list(listing or root / LIST)
    except (ValueError, OSError, KeyError, TypeError) as e:
        return [], ["cannot read the rule or the list: %s" % e], 0
    if hashlib.sha256(rule.encode("utf-8")).hexdigest() != rule_sha:
        faults.append("%s: the rule text was changed" % RULE)
    carry, bound = d["carry"], [f for e in d["bound"] for f in e["files"]]
    notes = [e["note"] for e in d["bound"]]
    every = carry + bound + notes
    faults += ["%s: listed twice" % x for x in sorted({x for x in every if every.count(x) > 1})]
    if len(carry) < min_carry:
        faults.append("the list names %d instruction files, fewer than the fixed %d" % (len(carry), min_carry))
    if len(bound) < min_bound:
        faults.append("the list names %d bound files, fewer than the fixed %d" % (len(bound), min_bound))
    for name in carry + notes:
        try:
            text = read(root / name)
        except (OSError, ValueError) as e:
            faults.append("%s: cannot be read (%s)" % (name, type(e).__name__))
            continue
        n += 1
        bad = top_fault(name, text, rule)
        if bad:
            faults.append("%s: %s" % (name, bad))
    for e in d["bound"]:
        if not e["files"] or len(str(e["why"]).split()) < 4:
            faults.append("%s: the entry names no file or gives no reason" % e["note"])
        text = read(root / e["note"]) if (root / e["note"]).is_file() else ""
        for f in e["files"]:
            p = root / f
            if not (p.is_dir() if f.endswith("/") else p.is_file()):
                faults.append("%s: listed but not there" % f)
            if not note_fits(e["note"], f):
                faults.append("%s: its note is not in the same folder or in a folder above it" % f)
            if "`%s`" % f not in text:
                faults.append("%s: its note does not name it" % f)
    look = set(label_files) | {x for x in every if not x.endswith("/")} | {x[0] for x in places}
    look |= {p.relative_to(root).as_posix() for x in bound if x.endswith("/") for p in (root / x).rglob("*") if p.is_file()}
    for name in sorted(look):
        try:
            text = read(root / name)
        except (OSError, ValueError) as e:
            if name not in every:  # a listed file that is gone is a fault already
                faults.append("%s: cannot be read for labels (%s)" % (name, type(e).__name__))
            continue
        faults += label_faults(name, text, places, name in label_files)
    for name in sorted({x[0] for x in places if x[3] == "sealed"}):
        if name not in bound or not (root / OPEN_RECORD).is_file() or "`%s`" % name not in read(root / OPEN_RECORD):
            faults.append("%s: holds a wrong label, but is not a bound file that the public record names" % name)
    known = set(every)
    for folder, pattern, needed in watched:
        found = sorted(p for p in (root / folder).glob(pattern) if p.is_file()) if (root / folder).is_dir() else []
        if needed and not found:
            faults.append("%s/%s: nothing found in a watched place" % (folder, pattern))
        for p in found:
            name = p.relative_to(root).as_posix()
            if name not in known:
                faults.append("%s: an instruction that is not on the list" % name)
    return faults, [], n


def main(argv=None):
    a = argparse.ArgumentParser()
    a.add_argument("--root", default=str(ROOT))
    a.add_argument("--list")
    o = a.parse_args(argv)
    faults, errors, n = check(o.root, pathlib.Path(o.list) if o.list else None)
    for x in errors + faults:
        print("!! " + x)
    print("validate_scripture_rule_on_instructions: read %d files | faults %d" % (n, len(faults) + len(errors)))
    if faults or errors:
        print("Put the text of %s under the title of the file and add the file to %s. Replace a wrong label with a plain one, such as account or narrative." % (RULE, LIST))
    return 2 if errors else 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
