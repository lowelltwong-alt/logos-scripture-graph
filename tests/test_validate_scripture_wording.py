"""Planted-fault tests for scripts/validate_scripture_wording.py."""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("validate_scripture_wording", ROOT / "scripts" / "validate_scripture_wording.py")
V = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(V)

PLANT = {  # every planted text must be found, with this class
    "The charge's forward look ends the legend": "A", "prophetic_judgment_legend": "A", "legendary-figure spelling": "A",
    "the mythic sea-monster": "A", "voice_rahav_mythic_imagery": "A", "an ex eventu historical survey in prophetic dress": "A",
    "prophecy-vs-vaticinium crux": "A", "folktale triadic structure": "A", "court-novella chunking by scene": "A",
    "Jotham's fable": "A", "the numbers are exaggerated": "A", "royal propaganda for David": "A",
    "a prophecy written after the event": "A", "Luke is mistaken here": "A",
    "literary_court_tale_vision": "B", "the cult etiology": "B", "the Bamah aetiology": "B", "redactional_epilogue": "B",
    "the Deuteronomistic History": "B", "Second Isaiah begins": "B", "a pseudonymous letter": "B", "a later addition": "B",
    "the supposed miracle": "B", "Miracle/historicity/ethics remain undecided": "B", "two sources were joined": "B",
    "a later interpolation": "B", "betrothal_type_scene": "B", "courtTale": "B", "authorship disputed": "B", "court hyperbole": "B",
    "the third-cycle disarray": "B",
    "The word to Judah may be an addition": "B", "The verse is often judged an addition": "B",
    "The passage is often judged a prose expansion": "B", "often read as a prose insertion": "B",
    "a later liturgical addition": "B", "this is a secondary prose supplement": "B", "the line was a marginal gloss": "B",
    "Treating verses 13-23 as displaced Zophar material": "B", "This pair has sometimes been read as displaced from its position": "B",
    "Reading 8:30-35 as chronologically displaced material": "B", "read 6:17-19 as displaced from 6:9-10": "B",
    "which some call \"misplaced\"": "B", "favoring the displaced-material hypothesis": "B", "these verses are dislocated": "B",
    "the verse stands out of its original place": "B", "this is a doubly reconstructed verse": "B",
    "a judgement about the book's growth": "B", "the growth of the text": "B",
    "le\u00adgend": "A", "\uff2c\uff25\uff27\uff25\uff2e\uff24": "A", "ex\neventu": "A",
}
CLEAN = [
    "The account ends with the prophet's burial.", "a parable told by Jesus", "false prophets spoke in the king's name",
    "These words are missing from two early copies.", "They cast lots before the LORD",
    "Model: claude-fable-5-1, folder M8_fable, Fable boss", "the punctuation of printed editions", "retrospective summary",
    "Jonah was three days in the fish", "the prophecy is fulfilled", "the redacted copy",
    "the psalm moves from misplaced trust to rightly placed trust", "the people were displaced from their land",
    "The clause has a fronted topic, a dislocated construction", "v.21 has already displaced the scene to the next day",
    "double-image simile mapped onto misplaced trust", "not as evidence the seam itself is misplaced",
    "In addition, the king spoke", "the gloss in the lexicon is 'servant'", "God added fifteen years to his life",
    "a reconstructed passage is a reading", "the growth of the church", "an addition to the list of cities",
]
TEXT = "Cunningly devised myths"


def entry(text=TEXT, words="myths", **change):
    e = dict(file="a.jsonl", record="R1", field="note", words=words, text_sha256=V.sha(text),
             reason="Scripture's own word, quoted from the verse", reviewed_by="a named reviewer")
    e.update(change)
    return e


def run(tmp_path, files, exceptions=(), old=(), scope=None):
    for name, value in files.items():
        p = tmp_path / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(value if isinstance(value, str) else json.dumps(value, ensure_ascii=False), encoding="utf-8")
    listing = tmp_path / "places_list.txt"
    listing.write_text(json.dumps({"about": "test", "exceptions": list(exceptions), "old_record": list(old)}), encoding="utf-8")
    return V.check(tmp_path, listing, tuple(files) if scope is None else scope)


def clean(r):
    return not (r["hits"] or r["bad_list"] or r["errors"])


@pytest.mark.parametrize("text,cls", PLANT.items())
def test_planted_text_is_found(text, cls):
    assert cls in {h[0] for h in V.find(text)}


@pytest.mark.parametrize("text", CLEAN)
def test_clean_text_passes(text):
    assert V.find(text) == []


def test_every_rule_is_exercised():
    assert {r[1] for r in V.RULES} == {h[1] for t in PLANT for h in V.find(t)}


def test_deep_value_and_label(tmp_path):
    r = run(tmp_path, {"a.json": {"id": "R1", "x": [{"y": ["fine", "the legend"]}], "court_tale": 1}})
    assert {h["field"] for h in r["hits"]} == {"x[0].y[1]", "court_tale"}
    assert {h["record"] for h in r["hits"]} == {"R1"}


def test_repeated_key_cannot_hide_a_value(tmp_path):
    assert len(run(tmp_path, {"a.json": '{"n":"the legend","n":"the account"}'})["hits"]) == 1


def test_phrase_over_two_lines(tmp_path):
    assert len(run(tmp_path, {"a.md": "# T\n\nan ex\neventu survey\n"})["hits"]) == 1


def test_file_name_is_read(tmp_path):
    assert run(tmp_path, {"court_tale_notes.md": "fine"})["hits"]


def test_listed_place_passes_and_only_there(tmp_path):
    assert clean(run(tmp_path, {"a.jsonl": {"id": "R1", "note": TEXT}}, [entry()]))
    for other in ({"id": "R2", "note": TEXT}, {"id": "R1", "other": TEXT}, {"id": "R1", "note": TEXT + " again"}):
        r = run(tmp_path, {"a.jsonl": other}, [entry()])
        assert r["hits"] and r["bad_list"]  # the word is reported, and the entry no longer fits anything


def test_line_endings_make_no_difference(tmp_path):
    page = "The rule forbids\nthe word legend\nin our notes.\n"
    near = V.find(page.rstrip("\n"))[0][3]
    e = entry(near, "legend", file="a.md", record="", field="paragraph")
    for end in (b"\n", b"\r\n"):
        run(tmp_path, {"a.md": "x"}, [e])
        (tmp_path / "a.md").write_bytes(page.encode().replace(b"\n", end))
        assert clean(V.check(tmp_path, tmp_path / "places_list.txt", ("a.md",)))


def test_page_entry_stops_when_its_surroundings_change(tmp_path):
    page = "The rule forbids the word legend in our notes.\n"
    near = [h[3] for h in V.find(page.rstrip("\n"))][0]
    e = entry(near, "legend", file="a.md", record="", field="paragraph")
    assert clean(run(tmp_path, {"a.md": page}, [e]))
    assert run(tmp_path, {"a.md": page.replace("forbids", "allows")}, [e])["hits"]


@pytest.mark.parametrize("change", [
    {"reason": ""}, {"reason": "ok"}, {"field": "*"}, {"file": "*.jsonl"}, {"reviewed_by": " "}, {"reviewed_by": "PENDING"}, {"reviewed_by": "TEST RUN, not an approval"}, {"reviewed_by": "not yet reviewed"},
    {"text_sha256": "abc"}, {"extra": 1},
])
def test_bad_entry_fails(tmp_path, change):
    assert run(tmp_path, {"a.jsonl": {"id": "R1", "note": TEXT}}, [entry(**change)])["bad_list"]


def test_unused_and_doubled_entries_fail(tmp_path):
    assert run(tmp_path, {"a.jsonl": {"id": "R1", "note": "fine"}}, [entry()])["bad_list"]
    assert run(tmp_path, {"a.jsonl": {"id": "R1", "note": TEXT}}, [entry()], [entry()])["bad_list"]


def test_old_record_may_not_grow(tmp_path):
    rows = [{"id": "R%d" % i, "note": TEXT} for i in range(V.MAX_OLD + 1)]
    text = "\n".join(json.dumps(r) for r in rows)
    old = [entry(record=r["id"]) for r in rows]
    assert run(tmp_path, {"a.jsonl": text}, old=old)["bad_list"]
    assert clean(run(tmp_path, {"a.jsonl": "\n".join(text.split("\n")[1:])}, old=old[1:]))


def test_unreadable_missing_or_empty_is_not_a_pass(tmp_path):
    assert run(tmp_path, {"b.json": "{broken"})["errors"]
    assert run(tmp_path, {"b.json": {"n": "fine"}}, scope=("b.json", "none.json"))["errors"]
    assert run(tmp_path, {"e.jsonl": ""})["errors"]
    missing = V.check(tmp_path, tmp_path / "no_such_list.json", ("b.json",))
    assert missing["bad_list"]


def test_it_changes_nothing(tmp_path):
    run(tmp_path, {"a.json": {"n": "the legend"}})
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    V.check(tmp_path, tmp_path / "places_list.txt", ("a.json",))
    assert {p.name: p.read_bytes() for p in tmp_path.iterdir()} == before


def test_scope_and_list_exist_in_this_repository():
    for s in V.SCOPE:
        assert (ROOT / s).exists(), s
    keys, bad = V.load_list(ROOT / V.LIST)
    assert keys and not bad
