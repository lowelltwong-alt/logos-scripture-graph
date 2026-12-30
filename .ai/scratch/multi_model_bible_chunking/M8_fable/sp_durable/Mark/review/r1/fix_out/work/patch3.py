def ed(p, L):
    s = open(p, encoding="utf-8").read()
    for a, b in L:
        assert s.count(a) == 1, a; s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
ed("newrows.py", [
 ("and cut off from it the question stands alone, without its answer (INFERRED).", "and a row of 13:3-4 has neither the saying it asks about nor the answer it gets (INFERRED)."),
 ("reaches back to the ruin foretold in 13:2, while the question is left without its answer (INFERRED).", "reaches back to the ruin foretold in 13:2, so that the question stands here without its occasion and without its answer (INFERRED)."),
 (" 'What answers the rival is the last clause", " 'At 11:8 the subject also turns from the messengers to the many, and the garments go from the animal to the road (INFERRED).',\n 'What answers the rival is the last clause")])
ed("apply.py", [
 ("the subject turns to the herdsmen and the action leaves the shore for the town and the fields (INFERRED)", "the new subject takes the action from the shore to the town and the fields (INFERRED)"),
 ("(REPORTED: the strategy); the edges stand on any of them (INFERRED).", "(REPORTED: the strategy); neither edge rests on how they are read (INFERRED).")])
