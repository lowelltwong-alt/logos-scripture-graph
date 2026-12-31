# prep.sh LANE PART: build one review launch, print its summary, make OUT\work
S=/c/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_p0; SP=/c/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable
cd $SP && PYTHONUTF8=1 python -B Rev/review/build_review_launch.py --lane $1 --part $2 > $S/build_$1_$2.txt 2>&1; echo "$1 $2 build exit=$?"
python -B $S/build_summary.py $S/build_$1_$2.txt 2>&1 | tail -c 330; mkdir -p $S/../rev_r/lane_$1_$2/work; sha256sum Rev/review/BRIEF_$1_$2.md | cut -c1-12
