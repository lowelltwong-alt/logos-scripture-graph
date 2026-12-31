# rec.sh LANE PART AGENTID: audit the sent text against the gated text, then record the launch row
S=/c/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_p0; TD="C:/Users/lowel/.claude/projects/C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View/9c1714af-600f-4fcc-bdef-ab98f3be8902/subagents"
python -B $S/audit_sent.py "$TD" $3="$(cygpath -m $S)/send_$1_$2.txt" > $S/audit_$1_$2.txt 2>&1
grep -q " MATCH$" $S/audit_$1_$2.txt || { echo "$1 $2 AUDIT NOT MATCH - not recorded"; exit 2; }
cd $S && PYTHONUTF8=1 python -B record_launch.py --kind review --lane $1 --part $2 --agent-id $3 --gate-file gate_$1_$2.txt > $S/rec_$1_$2.txt 2>&1; echo "$1 $2 rc=$? $(tail -n 1 $S/rec_$1_$2.txt | cut -c1-90)"
