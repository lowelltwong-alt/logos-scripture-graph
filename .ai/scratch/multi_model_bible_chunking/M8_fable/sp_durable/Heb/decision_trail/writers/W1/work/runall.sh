W="$1"; T="$2"; F="$3"
python -B "$T/writer_lanes/_validate_writer_part_heb.py" "$F" --part W1 --attempt heb_writer_W1_a1 > "$W/part_validator.json"
python -B -c "
import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8')); print(d['verdict'],d['check_tiling'],d['tiling']); [print('P',x) for x in d['problems']]; [print('W',x) for x in d['warnings']]" "$W/part_validator.json"
python -B "$T/tools/run_validator_suite.py" "$F" > "$W/suite_stdout.json"
python -B "$W/flags.py" "$F.validator_report.json" 170 | head -c 7000
python -B -c "
import json,sys
d=json.load(open(sys.argv[1],encoding='utf-8')); print(json.dumps(d['summary'])); print({k:v.get('status') for k,v in d.items() if isinstance(v,dict) and 'status' in v})" "$F.validator_report.json"
