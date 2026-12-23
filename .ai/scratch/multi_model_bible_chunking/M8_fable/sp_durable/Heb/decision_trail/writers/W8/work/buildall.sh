set -e
for u in 18 19 20 21 22; do python -B u$u.py >/dev/null; done
cat unit_P18.rows.jsonl unit_P19.rows.jsonl unit_P20.rows.jsonl unit_P21.rows.jsonl unit_P22.rows.jsonl > $1
T="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb"
python -B "$T/tools/check_tiling.py" $1 --range Heb.12.14-Heb.13.25 | grep status
python -B "$T/writer_lanes/_validate_writer_part_heb.py" $1 --part W8 --attempt heb_writer_W8_a1 | python -B -c "import json,sys; d=json.load(sys.stdin); print(d['verdict'],d['problems'],d['warnings'])"
python -B "$T/tools/run_validator_suite.py" $1 > suite.out 2>&1 || true
python -B flags.py $1.validator_report.json | head -c 7000
