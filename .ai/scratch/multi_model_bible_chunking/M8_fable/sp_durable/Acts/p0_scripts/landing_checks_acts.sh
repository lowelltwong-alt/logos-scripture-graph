# usage: landing_checks_acts.sh PART AGENT_ID [EXECUTION] : all landing checks on a finished part, short output. Writes only in scratch.
export PYTHONUTF8=1; S="C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad"; SP="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
N="${3:-1}"; LANE="$S/acts_w/lane_$1"; [ "$N" = 1 ] || LANE="${LANE}_e$N"
R="C:/Users/lowel/.claude/projects/C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View/d5525f7d-bc7a-4fa9-a10d-7e8b84b4ec37/subagents/agent-$2.jsonl"; F="$LANE/$1_rows.jsonl"; L="$S/acts_p0/lnd/$1"; mkdir -p "$L"; cd "$SP"
[ -f "$LANE/final_message.json" ] || python -B Acts/p0_scripts/final_message_acts.py "$R" "$LANE/final_message.json"
echo "rows sha $(sha256sum "$F" | cut -c1-64)"
python -B Acts/p0_scripts/part_coverage_acts.py "$R" --part $1 | cut -c1-600
[ -f "$L/run_facts_e$N.json" ] || python -B Acts/p0_scripts/run_facts_acts.py "$R" "acts_writer_$1_a1#e$N" "$L/run_facts_e$N.json"
rm -rf "$L/v"; python -B Acts/writer_lanes/verify_landed_part_acts.py --part $1 --rows "$F" --work "$L/v" > "$L/verify.json"; echo "verify rc=$?"
grep -o '"verdict": "[A-Z]*"\|"hard_status": "[A-Z]*"\|"english": [0-9]*\|"greek": [0-9]*\|"\(high\|medium\|medium_low\|low\)": [0-9]*\|"warnings": [0-9]*' "$L/verify.json" | tr '\n' ' '; echo; sed -n '/"problems"/,/\]/p;/"quotes_not_found"/,/\]/p;/"for_a_reader"/,/\]/p' "$L/verify.json" | cut -c1-200
echo "-- quotes"; python -B Acts/p0_scripts/check_all_quotes_acts.py "$F" | tail -4 | cut -c1-200
echo "-- marks"; python -B Acts/p0_scripts/check_mark_claims_acts.py "$F" | cut -c1-300
echo "-- church"; python -B Acts/p0_scripts/check_tradition_claims_acts.py "$F" | cut -c1-300
echo "-- places"; python -B Acts/p0_scripts/check_place_claims_acts.py --words Acts/lexical/acts_words.v1.jsonl "$F" | cut -c1-420
echo "-- SBLGNT signs and phrase counts"; python -B Acts/p0_scripts/check_signs_and_forms_acts.py "$SP" "$F" | cut -c1-330
echo "-- wording, all landed parts and this one"; python -B Acts/writer_lanes/check_landed_wording_acts.py $(ls Acts/writer_landed/W*/W*_rows.jsonl | grep -v "/$1/") "$F" > "$L/wording.json"; grep -o '"verdict": "[A-Z]*"\|"same_reason_sentence": \[\]\|"watch_7_word_runs_total": [0-9]*' "$L/wording.json" | tr '\n' ' '; echo; sed -n '/"ngram7_offending"/,/\]/p' "$L/wording.json" | cut -c1-160; grep -A1 '"rows": [0-9]' "$L/wording.json" | grep -v '^--' | paste - - | tr -s ' ' | cut -c1-110 | head -14
echo "-- inline Python typed in this run"; python -B Acts/p0_scripts/inline_audit_acts.py "$R" | grep '"form"\|"at"\|program_ch'
