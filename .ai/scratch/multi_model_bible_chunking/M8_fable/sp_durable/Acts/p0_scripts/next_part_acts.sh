# usage: next_part_acts.sh PART : refresh the used runs, install the template, make the lane folder, build the launch, run the gate LAST
set -u; export PYTHONUTF8=1; S="C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad"; SP="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"; O="$S/acts_p0/cc/tpl_$1.md"
h() { sha256sum "$1" | cut -c1-64; }; cd "$SP" || exit 1; rm -f "$O"
python -B Acts/p0_scripts/refresh_used_runs_acts.py "$O" || exit 1
if [ "$(h "$O")" != "$(h Acts/writer_lanes/BRIEF_W.template.md)" ]; then python -B Acts/p0_scripts/gated_replace_acts.py --pair "$O=writer_lanes/BRIEF_W.template.md=$(h Acts/writer_lanes/BRIEF_W.template.md)=$(h "$O")" > "$O.log" 2>&1 || { tail -2 "$O.log"; exit 1; }; tail -1 "$O.log"; fi
python -B Acts/p0_scripts/check_brief_examples_acts.py Acts/writer_lanes/BRIEF_W.template.md | tr -d '\n' && echo || exit 1
mkdir -p "$S/acts_w/lane_$1/work" && python -B Acts/writer_lanes/build_writer_launch.py --part $1 > "$O.build" || exit 1
grep -o '"range": "[^"]*"\|"brief_sha256": "[^"]*"\|"message_sha256": "[^"]*"\|"pins_ok": [a-z]*\|"launch_check": "[A-Z]*"' "$O.build" | tr '\n' ' '; echo
python -B 1Cor/review/tools/prelaunch_gate.py --book Acts --message Acts/writer_lanes/launch_message_$1.txt | grep 'GATE\|^BRIEF\|EFFICIENCY-'
