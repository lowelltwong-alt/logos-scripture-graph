# dry run of the whole later-answer path on made-up answers (scratch only). usage: dry_later.sh GRADE OUTDIR   needs C, W, M8, from sp_durable
G="$1"; O="$C/$2"; OW="$W/$2"; rm -rf "$O"; mkdir -p "$O/la"; echo "all 1000" > "$O/ub"; echo "all 1500" > "$O/ua"; R="bash Acts/writer_lanes/run_py.sh"
for f in "$C"/ask/ask_K*.facts.json; do K=$(basename "$f" .facts.json); K=${K#ask_}; H="Acts/decision_trail/readers/$K"; mkdir -p "$O/$H"; cp "$C/ask/ask_$K.txt" "$O/$H/"
  $R "$W/sham.py" "$W/ask" Acts "$K" "$OW/$K.jsonl" 2026-12-30T03:04 "$G" > /dev/null && $R "$W/land_ask_acts.py" "$OW/$K.jsonl" "$W/ask/ptr_$K.txt" "$OW/$H/ask_$K.txt" "$H/ask_$K.txt" "$W/ask/ask_$K.facts.json" 2026-12-30T03:04:10Z "$OW/ub" "$OW/ua" "$OW/la/later_answer_$K.json" > "$O/l_$K.out" 2>&1 || { echo "STOP $K"; tail -1 "$O/l_$K.out"; exit 1; }
done
$R "$W/mkcfg.py" "$W" "$OW/la" > /dev/null && cp "$C/cfg.json" "$O/cfg.json" && $R "$W/gen_reader_test_acts.py" "$OW/cfg.json" "$OW/trail_reader_test.v1.json" > "$O/gen.out" 2>&1; echo "gen rc $?"
$R "$W/mkcfg.py" "$W" > /dev/null   # put the real config back
X=(); for p in "$O"/la/*.json; do K=$(basename "$p" .json); X+=("Acts/decision_trail/readers/${K#later_answer_}/$K.json=$OW/la/$K.json"); done
TEST="$OW/trail_reader_test.v1.json" bash "$C/chk.sh" "$O/chk.txt" "${X[@]}"
