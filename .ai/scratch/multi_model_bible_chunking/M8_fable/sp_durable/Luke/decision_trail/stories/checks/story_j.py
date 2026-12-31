import sys; sys.path.insert(0, sys.argv[1]); from story_facts import *
for i in sys.argv[2:]:
    for w in V: x = V[w][i]; print(i, w, x["closeness"], "own first", x["my_reading_first"], "unsure", near(w, i), "|", x["strongest_rival"][:520], "| NOTE:", (x.get("note") or "-")[:240])
