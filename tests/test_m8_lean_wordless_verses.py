"""WEB numbers five verses that carry no words. lean_quality_check accepts a tiling with or without them, and nothing else less."""
import importlib.util
from pathlib import Path

CHECK = Path(__file__).resolve().parents[1] / ".ai/scratch/multi_model_bible_chunking/M8_fable/checks/lean_quality_check.py"
spec = importlib.util.spec_from_file_location("lean_quality_check_wordless", CHECK)
lqc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lqc)
WORDLESS = {"Luke": [(17, 36)], "Acts": [(8, 37), (15, 34), (24, 7)], "Rom": [(16, 25)]}


def ok(book, *spans):
    return lqc.check_rows(book, [{"span": f"{book}.{a}-{book}.{b}", "decision_id": "t"} for a, b in spans])["coverage_ok"]


def last(book):
    return "%d.%d" % list(lqc.web_verses(lqc.OSIS_TO_USFM[book]))[-1]


def test_only_these_five_verses_are_wordless():
    found = {b: [k for k, t in lqc.web_verses(u).items() if not t] for b, u in lqc.OSIS_TO_USFM.items()}
    assert {b: v for b, v in found.items() if v} == WORDLESS


def test_wordless_verse_may_be_taken_in_or_left_out():
    assert ok("Rom", ("1.1", "16.24")) and ok("Rom", ("1.1", "16.25"))
    assert ok("Acts", ("1.1", "15.33"), ("15.35", last("Acts"))) and ok("Acts", ("1.1", "15.34"), ("15.35", last("Acts")))
    assert ok("Luke", ("1.1", "17.35"), ("17.37", last("Luke")))


def test_a_verse_with_words_is_still_required_once_and_in_order():
    assert not ok("Rom", ("1.1", "16.23"))
    assert not ok("Acts", ("1.1", "15.32"), ("15.34", last("Acts")))
    assert not ok("Luke", ("1.1", "17.36"), ("17.36", last("Luke")))
    assert not ok("Luke", ("17.37", last("Luke")), ("1.1", "17.35"))
    assert not lqc.check_rows("Rom", [])["coverage_ok"]
