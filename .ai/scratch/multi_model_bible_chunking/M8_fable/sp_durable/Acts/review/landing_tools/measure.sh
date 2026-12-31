# measure.sh LANE AGENT SITTING TEXTS PACKETS JOINS|- : what the lane was shown, what it opened, which model, times
S="C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad"; cd "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable" || exit 1
J="C:/Users/lowel/.claude/projects/C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View/d5525f7d-bc7a-4fa9-a10d-7e8b84b4ec37/subagents/agent-$2.jsonl"; RUN=Acts/writer_lanes/run_py.sh; L=$1; D="$S/acts_p0/lnd/$L"; mkdir -p "$D"
bash $RUN "$S/acts_p0/blind/final_two.py" "$J" "$D"
JO=""; [ "$6" != "-" ] && JO="--joins $6"
bash $RUN Acts/review/read_coverage.py "$J" --sp Acts/review --texts $4 --packets $5 $JO --json "$D/coverage.json"
bash $RUN Acts/review/text_shares.py "$D/text_shares.json" "$L=$J|$4|$5|$6"
bash $RUN Acts/review/check_opened.py "$J" $L > "$D/opened.json"; tr -d '\n' < "$D/opened.json" | tr -s ' ' | cut -c1-1800; echo
bash $RUN "$S/acts_p0/blind/models.py" "$J"; ls -la --time-style=full-iso "$S/acts_rv/reader_$L" | awk '{print substr($7,1,8), $9, $5}' | grep json
