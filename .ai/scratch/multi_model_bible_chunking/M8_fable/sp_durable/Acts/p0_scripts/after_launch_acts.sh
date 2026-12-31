# usage: after_launch_acts.sh PART AGENT_ID : check the sent prompt and append the launch row (execution 1)
export PYTHONUTF8=1; SP="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"; B="d5525f7d-bc7a-4fa9-a10d-7e8b84b4ec37"; h() { sha256sum "$1" | cut -c1-64; }; cd "$SP" || exit 1
python -B Acts/p0_scripts/sent_prompt_check_acts.py Acts/writer_lanes/launch_message_$1.txt "C:/Users/lowel/.claude/projects/C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View/$B/subagents/agent-$2.jsonl" || exit 1
AT=$(date -u -d "@$(stat -L -c %W "C:/Users/lowel/AppData/Local/Temp/claude/7d39b8f3c29da5d9/$B/tasks/$2.output")" +%Y-%m-%dT%H:%M:%SZ); echo "launched $AT"
python -B Acts/writer_lanes/append_launch_row.py --part $1 --agent-id $2 --brief-sha "$(h Acts/writer_lanes/BRIEF_$1.md)" --message-sha "$(h Acts/writer_lanes/launch_message_$1.txt)" --expect-before "$(h Acts/acts_writer_attempt_receipts.jsonl)" --launched-at "$AT" | tail -1 | cut -c1-70
