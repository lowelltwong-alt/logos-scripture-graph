# $1 = private copy to check (in work)
SP="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
python -B "$SP/Heb/tools/check_tiling.py" "$1" --range Heb.10.19-Heb.10.39 | tail -2
python -B "$SP/Heb/writer_lanes/_validate_writer_part_heb.py" "$1" --part W6 --attempt heb_writer_W6_a1 | sed -n '/"problems"/,$p'
python -B "$SP/Heb/tools/run_validator_suite.py" "$1" > "$1.suite.out" 2>&1; echo "suite exit $?"
python -B "$(dirname "$1")/rep.py" "$1.validator_report.json" | head -c 5000
