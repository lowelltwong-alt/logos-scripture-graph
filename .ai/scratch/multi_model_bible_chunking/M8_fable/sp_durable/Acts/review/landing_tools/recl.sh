# recl.sh LANE AGENT MODEL : the lane got the exact message -> its launch row
S="C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad"; cd "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable" || exit 1
J="C:/Users/lowel/.claude/projects/C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View/d5525f7d-bc7a-4fa9-a10d-7e8b84b4ec37/subagents/agent-$2.jsonl"
o=$(bash Acts/writer_lanes/run_py.sh "$S/acts_p0/blind/sent.py" "$J" Acts/review/launch_message_READER_$1.txt) || { echo "MESSAGE DIFFERS: $o"; exit 1; }
echo "$o"; at=$(echo "$o" | awk '{print $2}'); bash "$S/acts_p0/blind/rec.sh" launch --lane READER_$1 --attempt acts_reader_$1_a1 --execution 1 --model $3 --agent-id $2 --launched-at "$at" > "$S/acts_p0/blind/rec_$1.txt" 2>&1; r=$?; echo "rc $r"; grep '"kind"' "$S/acts_p0/blind/rec_$1.txt" | cut -c1-240; exit $r
