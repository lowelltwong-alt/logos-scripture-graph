import json, sys
# build_summary.py BUILD_OUT: the gate-relevant fields of a build_review_launch.py result
d = json.load(open(sys.argv[1], encoding='utf-8'))
print({k: str(d.get(k))[:60] for k in ('brief_pin_check', 'launch_message_check', 'launch_message_gaps', 'missing_pins', 'word_study_extract')})
