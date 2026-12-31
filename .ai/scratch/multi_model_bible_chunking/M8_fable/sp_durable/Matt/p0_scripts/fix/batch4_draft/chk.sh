# usage: chk.sh OUTDIR ROWS_BEFORE RULED : change, tiling, suite and wording checks of one build, on private copies
L="$1"; SP="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"; cd "$SP"; mkdir -p "$L/su"; cp "$L/rows_fixed.jsonl" "$L/su/rows.jsonl"
python -B Matt/review/check_fix_pass.py --before "$2" --after "$L/rows_fixed.jsonl" --list "$L/FIX_LIST.json" --log "$L/FIX_LOG.json" --out "$L/fix_check.json" </dev/null | cut -c1-300
python -B Matt/tools/check_tiling.py "$L/su/rows.jsonl" --range Matt.1.1-Matt.28.20 </dev/null | grep -E "status|problems"
python -B Matt/tools/run_validator_suite.py "$L/su/rows.jsonl" </dev/null | grep -E "\": \"" | cut -c1-120
python -B Matt/review/check_final_rows.py --rows "$L/rows_fixed.jsonl" --work "$L/w_final" --ruled "$3" --out "$L/final_check.json" </dev/null | tail -2 | cut -c1-600
