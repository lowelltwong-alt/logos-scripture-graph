# pre.sh LANE : memory, disk, then the gate as the last command before the launch
S="C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad"; SP="C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"; cd "$SP" || exit 1
powershell -NoProfile -Command '$o=Get-CimInstance Win32_OperatingSystem; "commit free GB {0:N1}" -f ($o.FreeVirtualMemory/1MB)'; df -h /c | tail -1 | awk '{print "disk free " $4}'; date -u +%Y-%m-%dT%H:%M:%SZ
bash Acts/writer_lanes/run_py.sh 1Cor/review/tools/prelaunch_gate.py --book Acts --message "$SP/Acts/review/launch_message_READER_$1.txt" > "$S/acts_p0/blind/gate_$1.txt"; echo "gate rc $?"; sed -n 1p "$S/acts_p0/blind/gate_$1.txt"
