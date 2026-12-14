#!/bin/bash
# usage: check.sh COPYNAME   (runs the three tools on work/COPYNAME.jsonl)
export PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1 PYTHONIOENCODING=utf-8
W="C:/Users/lowel/AppData/Local/Temp/claude/s/768519703158/scratchpad/heb_w/lane_W5/work"
T="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb"
F="$W/$1.jsonl"
python -B "$T/tools/check_tiling.py" "$F" --range Heb.9.1-Heb.10.18 > "$W/$1.tiling.txt" 2>&1; echo "tiling exit $?"
python -B "$T/writer_lanes/_validate_writer_part_heb.py" "$F" --part W5 --attempt heb_writer_W5_a1 > "$W/$1.part.txt" 2>&1; echo "part exit $?"
python -B "$T/tools/run_validator_suite.py" "$F" > "$W/$1.suite.txt" 2>&1; echo "suite exit $?"
python -B "$W/summ.py" "$W" "$1"
