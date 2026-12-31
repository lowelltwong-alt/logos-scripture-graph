# Romans: how to ask why a passage was divided as it was

Romans was divided into 86 reading passages. This index holds one line for each of them, with every recorded step: the first division, the objections,
the rulings, what changed and what is still open. Nothing here is a new judgement.

Run from the folder `sp_durable`:

```
python -B campaign/decision_index/show_decision.py --index Rom/decision_trail/index/decision_index_Rom.v1.jsonl --hardest 5
python -B campaign/decision_index/show_decision.py --index Rom/decision_trail/index/decision_index_Rom.v1.jsonl --verse Rom.1.1
```

`--hardest 5` lists the passages that were hardest to decide. `--verse` finds the passage that holds a verse. `--unit` with a passage's number prints one page on it:
whether it is settled, the story, who decided and why, the other way, and what would change it. Add `--trail` for every recorded step. `--find` with a word searches all reasons. `--help` shows the rest.

The grades are low, medium_low (fairly low), medium and high. The people named as writer, reviewers and judge are AI models, and each step says which.

**Why one passage can have two numbers.** This index numbers a passage by its part of the book, such as W2-003: part 2, third passage. The finished file
`book_chunks/Rom/chunks.jsonl` counts straight through the book instead, as in M8-Rom-012. And when passages were merged after the reviews, 13 later passages in
parts 1 and 3 moved up, so the reviews of those parts still use the first writer's number. `Rom/close/row_id_crosswalk.v1.json` gives all three numbers for every
passage, with its verses. When in doubt, go by the verses.
