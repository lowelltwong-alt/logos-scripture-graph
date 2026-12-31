# rebuilds every ask file from the staged record, into ask/ (scratch only)
rm -rf "$C/ask"; mkdir -p "$C/ask"
bash Acts/writer_lanes/run_py.sh "$W/mk_ask_acts.py" "$W/out/disputes.json" "$W/out" "$W/ask" Acts/decision_trail/readers K4:005,132 K6:074 K17:058 K19:077 K21:095 K22:112 K23:114 K25:126 K26:130 K27:131 K30:146 K31:148,149,151 K32:154 > "$C/ask_build.txt" 2>&1; echo "build rc $? lines $(wc -l < "$C/ask_build.txt")"
