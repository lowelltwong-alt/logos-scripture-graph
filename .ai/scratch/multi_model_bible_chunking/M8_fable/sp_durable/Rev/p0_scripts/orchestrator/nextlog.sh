# nextlog.sh NUM "TITLE" : append bodyNUM.md (its first line is added here with the live receipt counts) to CYCLE_STATE under guard
S=/c/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_p0; SP=/c/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable
N=$(wc -l < $SP/Rev/rev_phase0_attempt_receipts.jsonl); NR=$(wc -l < $SP/Rev/review/rev_review_attempt_receipts.jsonl)
{ echo "This section covers receipts lines 1-$N (Phase 0) and review receipts lines 1-$NR."; cat; } > $S/body$1.md
PYTHONUTF8=1 python -B $S/gated.py "$(cygpath -m $SP)" Rev/freeze/CYCLE_STATE.md Rev/p0_scripts/append_cycle_state.py --title "$2" --body-file "$(cygpath -m $S/body$1.md)" --covers $N | cut -c1-50
