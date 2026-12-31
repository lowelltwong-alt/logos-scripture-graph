import hashlib, sys
from pathlib import Path
from pre_guard import require_clear
S = Path(__file__).parent; SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); N = Path(sys.argv[1])
t = (S / "stories_draft.md").read_text(encoding="utf-8")
for a, b in [("Readers pressed two other homes for it: a row of its own, or the voice that began at 18:4.", "Two other homes are on record for it: a row of its own, or the voice that began at 18:4, and readers pressed the question."),
 ("The case for that is fair: another group answers, with its own words, and the verbs turn to the future. The boss ordered the two joined.", "The case for that is fair: another group answers, with its own words, and the verbs turn to the future. The boss ordered the two joined, and a rewrite did it."),
 (" A rewrite joined the rows, and a second ruling confirmed it. The editions differ on one verb in 4:9, but the decision does not rest on it.", " A second ruling confirmed the join, and it does not rest on the one verb in 4:9 where the editions differ."),
 ("(18:16/18:17 kept)", "(18:16/18:17 kept; medium-low and low confidence)"), ("(18:8/18:9 kept, for a different reason)", "(18:8/18:9 kept, for a different reason; medium-low confidence)")]:
    assert t.count(a) == 1, a; t = t.replace(a, b)
rel = "Rev/decision_trail/hard_decisions_stories.DRAFT.v0.md"; assert not (SP / rel).exists(); require_clear(rel); B = t.encode("utf-8"); assert b"\r" not in B
(SP / rel).write_bytes(B); assert (SP / rel).read_bytes() == B; (N / "REV_hard_decisions_stories.DRAFT.v0.md").write_bytes(B); print("installed", rel, hashlib.sha256(B).hexdigest()[:12], len(B), "bytes")
