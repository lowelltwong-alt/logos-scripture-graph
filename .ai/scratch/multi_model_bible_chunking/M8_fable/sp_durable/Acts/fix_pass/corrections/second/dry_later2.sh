# dry run of the later-answer path on made-up answers (scratch only). usage: dry_later2.sh GRADE OUTDIR [K...]   needs Z, M8, from sp_durable
G="$1"; O="$Z/$2"; shift 2; rm -rf "$O"; mkdir -p "$O/la"; echo "all 1000" > "$O/ub"; echo "all 1500" > "$O/ua"; R="bash Acts/writer_lanes/run_py.sh"; D=Acts/fix_pass/corrections
for f in "$Z"/ask/ask_K*.facts.json; do K=$(basename "$f" .facts.json); K=${K#ask_}; [ $# -gt 0 ] && [[ " $* " != *" $K "* ]] && continue
  H="Acts/decision_trail/readers/$K"; mkdir -p "$O/$H"; cp "$Z/ask/ask_$K.txt" "$O/$H/"
  $R $D/sham.py "$Z/ask" Acts "$K" "$O/$K.jsonl" 2026-12-30T03:04 "$G" > "$O/s_$K.out" 2>&1 && $R $D/land_ask_acts.py "$O/$K.jsonl" "$Z/ask/ptr_$K.txt" "$O/$H/ask_$K.txt" "$H/ask_$K.txt" "$Z/ask/ask_$K.facts.json" 2026-12-30T03:04:10Z "$O/ub" "$O/ua" "$O/la/later_answer_$K.json" > "$O/l_$K.out" 2>&1 || { echo "STOP $K"; tail -1 "$O/s_$K.out" "$O/l_$K.out"; exit 1; }
done
$R "$Z/mkcfg2.py" "$OLD" "$Z/o/worker_runs.v2.jsonl" "$Z/o/row_statements_called_false.v3.json" "$O/cfg.json" "$O/la" > "$O/cfg.out" 2>&1 && $R "$GEN" "$O/cfg.json" "$O/trail_reader_test.v1.json" > "$O/gen.out" 2>&1; echo "gen rc $?"
X=(); for p in "$O"/la/*.json; do K=$(basename "$p" .json); X+=("Acts/decision_trail/readers/${K#later_answer_}/$K.json=$p"); done
bash "$Z/chk2.sh" "$O/trail_reader_test.v1.json" "$O/chk.txt" "${X[@]}"; grep UNMET "$O/chk.txt" | cut -c1-330
