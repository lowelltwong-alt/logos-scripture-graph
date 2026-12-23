# What each Hebrews record checker and find test was shown (MEASURED 2026-12-22)

Asked by the coordinating session after a Matthew finding: Matthew's record readers cut the viewer's output and saw 77-94%, while a measure over the readers' own saved files said 99.5%+. Ruled: put K1's and K2's figures in the record as MEASURED (NOTES rows 5 and the reader test's earlier_readers), change no grade, row or finding, and carry these scripts and results into the record.

## Results (against the source each was given)

| Reader | Run | Source | Shown, by piece | Shown, by line |
|---|---|---|---|---|
| K1 | `ab5c73369792bbfbc` | every view its brief told it to print: rc_view.py, 239 views (rebuilt; every input unchanged) | 92.16% | 94.69% |
| K2 | `ac2c95411935b49b8` | every view its brief told it to print: rc_view2.py, 241 views (rebuilt, with decision_trail/version_read_by_K2/) | 78.08% | 84.77% |
| K3 | `a03fa899a0de733fb` | its 40 packets | 100.00% |  |
| KC1 | `aff7ab1dd145dae85` | its 3 packets | 100.00% |  |
| B1 | `acc0201ab8249948b` | its 6 text files (T01-T06) and check_division.py, a tool it ran and never printed (0% shown, not reading matter) | 100.00% of the six texts |  |
| F1 | `acc3aeb26f87bd8af` | the full saved output of the one lookup that was cut on display | 100.00% |  |
| F2 | `a7ead92e7887d038d` | the full saved output of the one lookup that was cut on display | 100.00% |  |
| F3 | `a5751edcba6e250bf` | the trail view of M8-Heb-060, rebuilt with the tool version it used (800e5d5c1644) and its index copy | 100.00% |  |

K1's own `view.py` and K2's own `cond.py` (each in its `work/` folder) cut what the viewer printed before the reader saved and read it; `*_split_text.json` and `*_split_entry.json` say what was cut. Before 2026-12-22 no reading figure existed for K1, K2, F1, F2 or F3; those for K3, KC1 and B1 (in their folders) were measured against the packets given.

## Method

`measure_seen.py`: the source is cut into 80-character pieces after removing whitespace and backslashes; a piece counts as shown if it stands in a tool result the run got back (Read's line numbers removed). The run's own words, its commands and the harness's full copy of a result (toolUseResult) do not count: the method of `readers/K3/tools/reading_check_K3.py`. Self-test: `measure_seen.py --selftest` (4 cases, one a half-cut result). `measure_lines.py`: the second figure, each line cut on its own (lines under 20 characters left out), so a different arrangement of lines cannot hide what was shown. Both show what was displayed, not what was weighed. `build_views.py` rebuilds every view a record checker's brief told it to print, in a scratch copy holding exactly the input versions its brief names, every digest checked. `scan_calls.py` lists every tool call of a run and flags pipes, filters, ranged reads and harness cuts; `calls_summary.json` keeps its counts.

## To check it again

The run records (the readers' agent transcripts) are not carried: transcripts are never committed. On the computer that ran them they are `subagents/agent-<run>.jsonl` under the Claude Code project folder of the session that launched the readers. With them:

    python -B build_views.py K1 sp_durable/Heb/review/BRIEF_K1.md rc_view.py OUT_K1
    python -B build_views.py K2 sp_durable/Heb/review/BRIEF_K2.md rc_view2.py OUT_K2 Heb/disputes.json=sp_durable/Heb/decision_trail/version_read_by_K2/disputes.json Heb/DISPUTES_Heb.md=sp_durable/Heb/decision_trail/version_read_by_K2/DISPUTES_Heb.md
    (K2's source adds `rc_view2.py words` and `rc_view2.py front`; turn views.json's views into SOURCES.json)
    python -B measure_seen.py agent-<run>.jsonl SOURCES.json OUT.json
    python -B measure_lines.py agent-<run>.jsonl SOURCES.json

Not carried: `calls.json` (scan_calls.py's full table, which holds the readers' own commands; its digest is in calls_summary.json) and the rebuilt views (made again by build_views.py from files in this folder's book). A first copy of this audit, with calls.json, is kept outside M8 in the side-session notes folder `heb_reading_audit_2026-12-22` (SHA256SUMS.txt dc771d06d539, 20 files).

`SHA256SUMS.txt` names every other file here. These were written by redirecting printed output, which gave them Windows line endings; here they are LF, their content otherwise the same as in the first copy: `K1_lines.json`, `K2_lines.json`, `K1_split_text.json`, `K1_split_entry.json`, `K2_split_text.json`, `K2_split_entry.json`.
