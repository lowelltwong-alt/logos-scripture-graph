# file.sh LANE AGENT TOKENS TOOLS MS : measures into review/measures/LANE and the landing row (outcome text in lnd/LANE/outcome.txt)
S="C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad"; cd "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable" || exit 1
D="$S/acts_p0/lnd/$1"; mkdir -p "Acts/review/measures/$1"; P=""; for f in final_message_full.txt coverage.json text_shares.json opened.json order.txt; do tr -d '\r' < "$D/$f" > "$D/lf_$f"; P="$P --pair $D/lf_$f=review/measures/$1/$f=$(sha256sum "$D/lf_$f" | cut -d' ' -f1)"; done
bash Acts/writer_lanes/run_py.sh Acts/p0_scripts/guarded_install_acts.py $P > "$D/install.txt" 2>&1 || { echo "INSTALL FAILED"; tail -3 "$D/install.txt"; exit 1; }
K=RS; [ "${1:0:1}" = F ] && K=RF; O=""; for f in Acts/decision_trail/readers/$K/$1/*.json; do O="$O --output $f"; done
bash "$S/acts_p0/blind/rec.sh" landing --attempt acts_reader_$1_a1 --execution 1 --agent-id $2 --outcome-file "$D/outcome.txt" --tokens $3 --tools $4 --ms $5 $O > "$D/rec.txt" 2>&1; echo "landing row rc $?"; grep '"kind"' "$D/rec.txt" | cut -c1-200
