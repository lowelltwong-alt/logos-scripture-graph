from pathlib import Path
M = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects\memory")
(M / "m8-issue-ontology-knowledge-graph-2026-12-14.md").write_text('''---
name: m8-issue-ontology-knowledge-graph-2026-12-14
description: Lowell 2026-12-14 - wants an evidence-built ontology of chunking issue types with relations, a knowledge graph, a card for every AI worker (instructions, model, reference works), open to any AI; requirements file path
metadata:
  type: project
---

On 2026-12-14 (Revelation chat) Lowell asked for a full taxonomy and ontology of every kind of issue met in Bible chunking, designed from the issues actually found, with the relations between types ("a type or couson or hier or dependant"), across Greek and Hebrew, kinds of writing, corpora and all books; able to grow later into exegesis, doctrine, theology and the church fathers' debates; a knowledge graph; and a record of each subagent (name, instructions, model, and "what is theur knowledg base for greek ... was it the right type of greek (coine)"). It must be "stream lined and robust" and "transparent for future ai ... even if its anothe rai like gpt it can still know hot you did it and improved this process and pick it up and do a version".

**Why:** future audit, spotting weak workers later, and letting any AI run the next version.

**How to apply:** requirements are in the shared notes file `ONTOLOGY_REQUIREMENTS.v0.md` (folder `side-session-notes/local_f077ec81-ff5c-48f2-8473-8241f49e34e1`), handed to the session m8-decision-index (local_95036444-ba6b-48dd-a98c-684a852f0d53). Census before design; TEXT, WORK and RECORD issues kept apart; nothing canonical until Lowell adopts it; upper layers (doctrine, fathers) are link points only. A model's training cannot be inspected: record the reference works given and test each model with known answers. Related: [[m8-decision-trail-mandatory]], [[m9-share-lessons-not-method]], [[world-view-logos-project]].
''', encoding="utf-8", newline="\n")
i = M / "MEMORY.md"; s = i.read_text(encoding="utf-8"); assert "m8-issue-ontology-knowledge-graph" not in s
i.write_text(s.rstrip("\n") + "\n- [M8 issue ontology + knowledge graph + agent cards (2026-12-14)](m8-issue-ontology-knowledge-graph-2026-12-14.md) — evidence-built ontology of chunking issues with relations, graph, a card per AI worker, open to any AI; requirements file in the shared notes.\n", encoding="utf-8", newline="\n")
p = M / "m9-share-lessons-not-method.md"; t = p.read_text(encoding="utf-8"); a = "Related: [[m8-fable-chunking-campaign]]"; assert t.count(a) == 1
p.write_text(t.replace(a, '''**Check before every hand-over (added 2026-12-14):** re-read the list above before giving Lowell anything meant for Codex or ChatGPT, and search the text for book names, verse numbers, edition names and paths into M8. On 2026-12-14 the Revelation session's first Codex prompt (the decision-trail rule) carried three real M8 boundary decisions with their evidence and paths to the index and label draft; it was replaced the same day by `CODEX_PROMPT_decision_trail_SAFE_v2.md` in the shared notes. Later that day Lowell wrote that the whole record should be open so "anothe rai like gpt ... can still know hot you did it"; whether M9 may read M8's method before its own work is frozen was put to him and is his decision.

''' + a), encoding="utf-8", newline="\n"); print("memory written")
