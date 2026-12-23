# usage: check.sh WORKDIR NAME   (runs the three permitted tools on a private copy)
SP="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
W="$1"; N="$2"
python -B "$SP/Heb/tools/check_tiling.py" "$W/$N.jsonl" --range Heb.4.14-Heb.7.10 | grep -E '"status"|"problems"'
python -B "$SP/Heb/writer_lanes/_validate_writer_part_heb.py" "$W/$N.jsonl" --part W3 --attempt heb_writer_W3_a1 > "$W/$N.val.json"
sed -n '/"problems"/,$p' "$W/$N.val.json"
python -B "$SP/Heb/tools/run_validator_suite.py" "$W/$N.jsonl" > "$W/$N.suite.out" 2>&1
python -B "$W/rep.py" "$W/$N.jsonl.validator_report.json" > "$W/$N.rep.txt"
python -B -c "import json,sys; print(json.dumps(json.load(open(sys.argv[1],encoding='utf-8'))['summary']))" "$W/$N.jsonl.validator_report.json"
grep -vE 'vocabulary|WARRANT|DISCLOSURE|"QUOTE"|"ANCHOR"|far_side|FAR_SIDE|worst_reuse|"rows": [0-9]+, "gram"' "$W/$N.rep.txt" | cut -c1-420
