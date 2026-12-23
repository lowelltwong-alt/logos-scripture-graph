python -B rows_a.py && python -B rows_b.py && python -B build.py
python -B "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/tools/check_tiling.py" W4_rows.copy.jsonl --range Heb.7.11-Heb.8.13 | head -c 600; echo
python -B "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/writer_lanes/_validate_writer_part_heb.py" W4_rows.copy.jsonl --part W4 --attempt heb_writer_W4_a1 > val.json; echo "validator rc=$?"
python -B "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/tools/run_validator_suite.py" W4_rows.copy.jsonl > suite.out 2>&1; echo "suite rc=$?"
python -B rep.py
