# land.sh LANE SITTING PACKETS JOINS|- MODEL
S="C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad"; cd "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable" || exit 1
JO=""; [ "$4" != "-" ] && JO="--joins $4"; bash Acts/writer_lanes/run_py.sh Acts/review/land_reader.py --lane $1 --out "$S/acts_rv/reader_$1" --sitting $2 --packets $3 $JO --model $5 --final "$S/acts_p0/lnd/$1/final_message.json" $6 $7
