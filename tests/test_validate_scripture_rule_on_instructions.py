"""Planted-fault tests for scripts/validate_scripture_rule_on_instructions.py."""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location(
    "validate_scripture_rule_on_instructions", ROOT / "scripts" / "validate_scripture_rule_on_instructions.py"
)
v = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(v)

REAL = v.read(ROOT / v.RULE).strip("\n")
NOTE = "bound/SCRIPTURE_IS_TRUE_READ_FIRST.md"
FILES = {
    "AGENTS.md": "# Agents\n\n" + REAL + "\n\nWork.\n",
    "CLAUDE.md": "# Claude\n\n" + REAL + "\n\nWork.\n",
    "AI_FRONT_DOOR.md": REAL + "\n\nNo title here.\n",
    "HANDOFF_PROTOCOL.md": "\n# Handoff\n" + REAL + "\n",
    ".ai/prompts/one.md": "# One\n\n" + REAL + "\n\nWork.\n",
    ".cursor/commands/two.md": "# Two\n\n" + REAL + "\n\nWork.\n",
    ".cursor/rules/three.mdc": "---\ndescription: x\n---\n\n# Three\n\n" + REAL + "\n\nWork.\n",
    "pipelines/a/SKILL.md": "---\nname: x\n---\n\n" + REAL + "\n\nWork.\n",
    "hints.yaml": v.as_comment(REAL) + "\n---\na: 1\n",
}


class Tree:
    """A small repository that passes, so that each test can plant one fault."""

    def __init__(self, root):
        self.root = root
        for name, text in FILES.items():
            self.put(name, text)
        self.put(v.RULE, REAL + "\n")
        self.put("bound/CONTRACT.md", "# Contract\n")
        self.put(NOTE, "# Read this first\n\n" + REAL + "\n\nIt governs `bound/CONTRACT.md`.\n")
        self.listing = {
            "about": "x",
            "carry": sorted(FILES),
            "bound": [{"note": NOTE, "files": ["bound/CONTRACT.md"], "why": "a record names its bytes"}],
        }

    def put(self, name, text, newline="\n"):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline=newline)

    def faults(self, **kw):
        self.put(v.LIST, json.dumps(self.listing))
        kw = {"places": (), "label_files": ("hints.yaml",), **kw}
        faults, errors, self.read = v.check(self.root, min_carry=kw.pop("min_carry", len(FILES)), min_bound=kw.pop("min_bound", 1), **kw)
        return errors + faults


@pytest.fixture
def tree(tmp_path):
    return Tree(tmp_path)


def only(faults, *parts):
    assert len(faults) == 1, faults
    assert all(p in faults[0] for p in parts), faults


def test_a_good_tree_passes(tree):
    assert tree.faults() == []
    assert tree.read == len(FILES) + 1


def test_the_repository_passes():
    assert v.main([]) == 0


def test_the_list_cannot_be_shorter_than_the_fixed_number():
    d = v.load_list(ROOT / v.LIST)
    assert len(d["carry"]) == v.MIN_CARRY
    assert sum(len(e["files"]) for e in d["bound"]) == v.MIN_BOUND


@pytest.mark.parametrize("name", sorted(FILES))
def test_a_file_without_the_rule_fails(tree, name):
    want = v.as_comment(REAL) if name.endswith(".yaml") else REAL
    tree.put(name, FILES[name].replace(want, "Work well."))
    only(tree.faults(), name, "does not hold the exact rule")


@pytest.mark.parametrize("old,new", [("entirely true", "true"), ("never to decide", "or to decide"), ("\n- ", "\n* "), ("don't have", "do not have")])
def test_one_changed_word_fails(tree, old, new):
    assert old in REAL
    tree.put("AGENTS.md", FILES["AGENTS.md"].replace(old, new))
    only(tree.faults(), "AGENTS.md", "does not hold the exact rule")


def test_a_cut_last_line_fails(tree):
    tree.put("AGENTS.md", "# Agents\n\n" + REAL.rsplit("\n", 1)[0] + "\n\nWork.\n")
    only(tree.faults(), "AGENTS.md", "does not hold the exact rule")


@pytest.mark.parametrize("before", ["# Agents\n\nDo this first.\n\n", "# Agents\n\n## Work\n\n", "# Agents\n\n# More\n\n", "---\na: 1\n\nDo this first.\n\n"])
def test_the_rule_lower_down_fails(tree, before):
    tree.put("AGENTS.md", before + REAL + "\n")
    only(tree.faults(), "AGENTS.md", "not at the top")


def test_the_rule_after_data_in_yaml_fails(tree):
    tree.put("hints.yaml", "---\na: 1\n---\n" + v.as_comment(REAL) + "\n")
    only(tree.faults(), "hints.yaml", "not at the top")


def test_the_rule_after_the_opening_line_of_yaml_passes(tree):
    tree.put("hints.yaml", "---\n" + v.as_comment(REAL) + "\na: 1\n---\nb: 2\n")
    assert tree.faults() == []


def test_windows_line_ends_and_a_byte_order_mark_are_read(tree):
    tree.put("AGENTS.md", "\ufeff" + FILES["AGENTS.md"], newline="\r\n")
    assert tree.faults() == []


def test_a_listed_file_that_is_gone_fails(tree):
    (tree.root / "hints.yaml").unlink()
    only(tree.faults(), "hints.yaml", "cannot be read")


def test_a_missing_note_fails(tree):
    (tree.root / NOTE).unlink()
    assert any(NOTE in x and "cannot be read" in x for x in tree.faults())


def test_a_note_without_the_rule_fails(tree):
    tree.put(NOTE, "# Read this first\n\nIt governs `bound/CONTRACT.md`.\n")
    only(tree.faults(), NOTE, "does not hold the exact rule")


def test_a_note_that_does_not_name_its_file_fails(tree):
    tree.put(NOTE, "# Read this first\n\n" + REAL + "\n")
    only(tree.faults(), "bound/CONTRACT.md", "does not name it")


def test_a_bound_file_that_is_gone_fails(tree):
    (tree.root / "bound/CONTRACT.md").unlink()
    only(tree.faults(), "bound/CONTRACT.md", "not there")


def test_a_note_in_another_folder_fails(tree):
    tree.put("other/X.md", "# X\n")
    tree.put(NOTE, "# Read\n\n" + REAL + "\n\n`bound/CONTRACT.md` `other/X.md`\n")
    tree.listing["bound"][0]["files"].append("other/X.md")
    only(tree.faults(), "other/X.md", "not in the same folder")


ABOVE = "bound/deep/er/SKILL.md"


def note_above(tree, named="`" + ABOVE + "`", note=NOTE, file=ABOVE):
    """A note that stands in a folder above the file it governs."""
    tree.put(file, "# Skill\n")
    tree.put(note, "# Read\n\n" + REAL + "\n\nIt governs `bound/CONTRACT.md` and " + named + ".\n")
    if note == NOTE:
        tree.listing["bound"][0]["files"].append(file)
    else:
        tree.listing["bound"].append({"note": note, "files": [file], "why": "a shared register must change with it"})


def test_a_note_in_a_folder_above_passes(tree):
    note_above(tree)
    assert tree.faults() == []


@pytest.mark.parametrize("named", ["`SKILL.md`", "`deep/er/SKILL.md`", "`er/SKILL.md`", "`bound/deep/`", "`/" + ABOVE + "`", ABOVE, "the skill below"])
def test_a_note_above_that_does_not_give_the_full_path_fails(tree, named):
    note_above(tree, named)
    only(tree.faults(), ABOVE, "does not name it")


def test_a_missing_note_above_fails(tree):
    note = "bound/deep/SCRIPTURE_IS_TRUE_READ_FIRST.md"
    note_above(tree, note=note)
    assert tree.faults() == []
    (tree.root / note).unlink()
    assert any(note in x and "cannot be read" in x for x in tree.faults())


@pytest.mark.parametrize("note", ["SCRIPTURE_IS_TRUE_READ_FIRST.md", "bound/deep/er/below/SCRIPTURE_IS_TRUE_READ_FIRST.md", "bound/deep/other/SCRIPTURE_IS_TRUE_READ_FIRST.md", "bound/dee/SCRIPTURE_IS_TRUE_READ_FIRST.md"])
def test_a_note_at_the_top_below_or_to_the_side_fails(tree, note):
    note_above(tree, note=note)
    only(tree.faults(), ABOVE, "not in the same folder or in a folder above it")


def test_a_note_at_the_top_still_governs_a_file_at_the_top(tree):
    note_above(tree, named="`TOP.md`", note="SCRIPTURE_IS_TRUE_READ_FIRST.md", file="TOP.md")
    assert tree.faults() == []


def test_a_note_above_cannot_govern_a_whole_folder(tree):
    note_above(tree, named="`" + ABOVE + "` and `bound/deep/`")
    tree.listing["bound"][0]["files"][1:] = ["bound/deep/"]
    only(tree.faults(), "bound/deep/", "not in the same folder")


def test_taking_a_bound_file_off_the_list_fails(tree):
    note_above(tree)
    assert tree.faults(min_bound=2) == []
    tree.listing["bound"][0]["files"].remove(ABOVE)
    only(tree.faults(min_bound=2), "bound files, fewer than the fixed")


def test_a_whole_folder_can_be_governed_by_a_note_inside_it(tree):
    tree.put(NOTE, "# Read\n\n" + REAL + "\n\n`bound/`\n")
    tree.listing["bound"][0]["files"] = ["bound/"]
    assert tree.faults() == []


@pytest.mark.parametrize("name", [".ai/prompts/new.md", ".ai/prompts/deep/new.txt", ".cursor/commands/new.md", ".cursor/rules/new.mdc", "pipelines/b/c/SKILL.md", ".claude/commands/new.md", ".claude/agents/new.md", ".claude/skills/x/SKILL.md"])
def test_a_new_instruction_must_be_listed(tree, name):
    tree.put(name, "# New\n\n" + REAL + "\n")
    only(tree.faults(), name, "not on the list")


def test_an_empty_watched_place_fails(tree):
    (tree.root / ".ai/prompts/one.md").unlink()
    tree.listing["carry"].remove(".ai/prompts/one.md")
    only(tree.faults(min_carry=1), ".ai/prompts", "nothing found")


def test_taking_a_file_off_the_list_fails(tree):
    tree.listing["carry"].remove("hints.yaml")
    only(tree.faults(), "fewer than the fixed")


def test_a_file_listed_twice_fails(tree):
    tree.listing["carry"].append("hints.yaml")
    only(tree.faults(), "hints.yaml", "listed twice")


def test_a_changed_rule_fails_even_if_every_file_follows_it(tree):
    for name, text in {**FILES, v.RULE: REAL + "\n", NOTE: v.read(tree.root / NOTE)}.items():
        tree.put(name, text.replace("It is entirely true", "It is true"))
    only(tree.faults(), v.RULE, "was changed")


@pytest.mark.parametrize("text", ["", "{", "[]", '{"about": "x", "carry": []}', '{"about": "x", "carry": ["../a.md"], "bound": []}', '{"about": "x", "carry": ["*.md"], "bound": []}', '{"about": "x", "carry": [], "bound": ["a"]}'])
def test_a_bad_list_is_an_error(tree, text):
    tree.put("bad.json", text)
    faults, errors, n = v.check(tree.root, tree.root / "bad.json")
    assert errors and n == 0
    assert v.main(["--root", str(tree.root), "--list", str(tree.root / "bad.json")]) == 2


LABEL_WORDS = [
    "short story", "short_story", "short-story", "Short stories", "miracle_story", "tale", "court_tale", "court-tale", "Tales", "folktale", "fairy tale",
    "lions_tale_with_hymn", "legend", "legendary", "legends", "myth", "mythic", "mythological", "folklore", "folk-lore", "fable", "fables",
    "etiology", "etiological_narrative", "aetiology", "court\ntales",
]


@pytest.mark.parametrize("word", LABEL_WORDS)
@pytest.mark.parametrize("name", ["AGENTS.md", "bound/CONTRACT.md", NOTE, "hints.yaml"])
def test_a_label_that_makes_scripture_sound_made_up_fails(tree, name, word):
    text = (tree.root / name).read_text(encoding="utf-8")
    tree.put(name, text + "\n# Ruth: " + word + " and dialogue\n")
    only(tree.faults(), name, "sound made up")


def test_a_label_in_a_planning_file_that_is_not_listed_for_the_rule_fails(tree):
    tree.put("registry.yaml", "q: [court_tale, dialogue]\n")
    only(tree.faults(label_files=("registry.yaml",)), "registry.yaml", "sound made up")


def test_a_label_in_a_governed_folder_fails(tree):
    tree.put("family/deep/one.yaml", "a: short_story\n")
    tree.put("family/SCRIPTURE_IS_TRUE_READ_FIRST.md", "# Read\n\n" + REAL + "\n\nIt governs `family/`.\n")
    tree.listing["bound"].append({"note": "family/SCRIPTURE_IS_TRUE_READ_FIRST.md", "files": ["family/"], "why": "a record names its bytes"})
    only(tree.faults(), "family/deep/one.yaml", "sound made up")


def test_a_missing_planning_file_fails(tree):
    only(tree.faults(label_files=("gone.yaml",)), "gone.yaml", "cannot be read")


@pytest.mark.parametrize("word", ["Fable 5.1", "M8_fable", "claude-fable-5-1", "m8-fable", "fable 5.1", "M8_fable/book", "details", "talent", "metallic", "a long history"])
def test_the_name_of_a_model_and_ordinary_words_pass(tree, word):
    tree.put("AGENTS.md", FILES["AGENTS.md"] + "\nUse " + word + " here.\n")
    assert tree.faults() == []


@pytest.mark.parametrize("word", ["Fable", "court_fable", "M8_fable"])
def test_fable_in_any_form_fails_in_a_planning_file(tree, word):
    tree.put("hints.yaml", FILES["hints.yaml"] + "b: " + word + "\n")
    only(tree.faults(), "hints.yaml", "sound made up")


BAN = "Never call it a legend or a tale."


def test_a_listed_sentence_that_forbids_the_word_passes(tree):
    tree.put("AGENTS.md", FILES["AGENTS.md"] + "\nNever call it\na legend or a tale.\n")
    assert tree.faults(places=(("AGENTS.md", BAN, 1, "forbids"),)) == []


def test_a_forbidding_sentence_that_is_not_listed_fails(tree):
    tree.put("AGENTS.md", FILES["AGENTS.md"] + "\n" + BAN + "\n")
    assert len(tree.faults()) == 2


@pytest.mark.parametrize("more", ["\nRuth is a tale.\n", "\n" + BAN + "\n"])
def test_a_listed_sentence_covers_only_itself(tree, more):
    tree.put("AGENTS.md", FILES["AGENTS.md"] + "\n" + BAN + "\n" + more)
    assert len(tree.faults(places=(("AGENTS.md", BAN, 1, "forbids"),))) == 1


@pytest.mark.parametrize("words,kind,why", [
    ("Ruth is a tale.", "forbids", "forbids nothing"),
    ("a fable or legend", "model", "more than a model"),
    ("Ruth is a tale.", "other", "unknown kind"),
    ("Ruth is a tale.", "sealed", "not a bound file"),
])
def test_an_allowed_text_of_the_wrong_kind_fails(tree, words, kind, why):
    tree.put("AGENTS.md", FILES["AGENTS.md"] + "\n" + words + "\n")
    only(tree.faults(places=(("AGENTS.md", words, 1, kind),)), "AGENTS.md", why)


def test_an_allowed_text_that_is_gone_fails(tree):
    only(tree.faults(places=(("AGENTS.md", BAN, 1, "forbids"),)), "AGENTS.md", "0 times")


def test_a_wrong_label_in_a_bound_file_must_be_named_in_the_public_record(tree):
    place = (("bound/CONTRACT.md", "court tales", 1, "sealed"),)
    tree.put("bound/CONTRACT.md", "# Contract\n\nHow are court tales divided?\n")
    only(tree.faults(places=place), "bound/CONTRACT.md", "public record")
    tree.put(v.OPEN_RECORD, "`bound/CONTRACT.md` holds a wrong label.\n")
    assert tree.faults(places=place) == []
    tree.put("bound/CONTRACT.md", "# Contract\n\nHow are court tales divided? More tales.\n")
    only(tree.faults(places=place), "bound/CONTRACT.md", "sound made up")


def test_a_missing_rule_file_is_an_error(tree):
    (tree.root / v.RULE).unlink()
    assert "cannot read the rule" in tree.faults()[0]


def test_an_entry_without_a_reason_fails(tree):
    tree.listing["bound"][0]["why"] = "x"
    only(tree.faults(), NOTE, "gives no reason")


def test_exit_code_of_a_fault(tree):
    tree.faults()
    tree.put("AGENTS.md", "# Agents\n")
    assert v.main(["--root", str(tree.root)]) == 1


def test_the_check_changes_no_file(tree):
    tree.faults()
    before = {p: p.read_bytes() for p in tree.root.rglob("*") if p.is_file()}
    v.main(["--root", str(tree.root)])
    assert before == {p: p.read_bytes() for p in tree.root.rglob("*") if p.is_file()}
