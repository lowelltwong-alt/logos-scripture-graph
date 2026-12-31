SP=/c/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable; cd "$SP" || exit 1; export PYTHONIOENCODING=utf-8
N=/c/Users/lowel/AppData/Roaming/Claude/side-session-notes/local_f077ec81-ff5c-48f2-8473-8241f49e34e1
V=/c/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_p0/trail1/r212/v17; Z=$(cygpath -m "$V"); R="bash Acts/writer_lanes/run_py.sh"; Q=Acts/fix_pass/corrections/second/ask
AD="C:/Users/lowel/.claude/projects/C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View/d5525f7d-bc7a-4fa9-a10d-7e8b84b4ec37/subagents"
id() { awk -v k="$1" '$1==k{print $2}' "$V/ids.txt"; }
