# gates.sh LANE_PART...: scan each brief, then (last) gate each message; print the first whole and the others as diffs
S=/c/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_p0; SP=/c/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable; cd $SP
for x in "$@"; do python -B Rev/phase0_lanes/p0_gate.py --scan-only Rev/review/BRIEF_$x.md 2>&1 | tail -n 1 | cut -c1-90; done
echo "receipts $(wc -l < Rev/review/rev_review_attempt_receipts.jsonl)"; first=""
for x in "$@"; do python -B Rev/phase0_lanes/p0_gate.py --message Rev/review/launch_message_$x.txt > $S/gate_$x.txt; sed -n 2p $S/gate_$x.txt | cut -c1-30
 sed -n '/=====SEND=====/,/=====END SEND=====/p' $S/gate_$x.txt | sed '1d;$d' > $S/send_$x.txt; cmp $S/send_$x.txt Rev/review/launch_message_$x.txt || echo "DIFF $x"; done
for x in "$@"; do if [ -z "$first" ]; then first=$x; cat $S/send_$x.txt; else echo "#### $x against $first:"; diff $S/send_$first.txt $S/send_$x.txt | grep '^>' ; fi; done
