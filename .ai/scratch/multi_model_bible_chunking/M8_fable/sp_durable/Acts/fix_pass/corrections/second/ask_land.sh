# ask_land.sh K   after the answer came back: lands it from the reader's own transcript, create-only, and files it beside the reader's first report
. "$(dirname "$0")/ask_env.sh"; K="$1"; I=$(id "$K"); H="Acts/decision_trail/readers/$K"
$R Acts/fix_pass/tools/usage.py "$K=$AD/agent-$I.jsonl" > "$V/later/ua_$K" 2>&1 || { echo STOP usage; exit 1; }
$R Acts/fix_pass/corrections/land_ask_acts.py "$AD/agent-$I.jsonl" "$Q/ptr_$K.txt" "$H/ask_$K.txt" "$H/ask_$K.txt" "$Q/ask_$K.facts.json" "$(cat "$V/later/asked_at_$K")" "$Z/later/ub_$K" "$Z/later/ua_$K" "$Z/later/later_answer_$K.json" > "$V/later/land_$K.out" 2>&1; rc=$?; echo "land rc $rc"; tail -c 600 "$V/later/land_$K.out"; [ $rc -eq 0 ] || exit 1
$R "$Z/closectx.py" "$AD" "$K=$I"
sed -i 's/\r$//' "$V/later/later_answer_$K.json"
$R Acts/fix_pass/tools/mk_install_steps.py "$Z/later/steps_$K.json" "$(cygpath -m "$SP")" --pair "$Z/later/later_answer_$K.json=decision_trail/readers/$K/later_answer_$K.json" > "$V/later/mk_$K.out" 2>&1 || { echo STOP steps; tail -2 "$V/later/mk_$K.out"; exit 1; }
mkdir -p "$V/later/log_$K"; $R Acts/fix_pass/tools/run_steps.py "$Z/later/steps_$K.json" "$Z/later/log_$K" > "$V/later/run_$K.out" 2>&1; echo "file rc $?"; cmp "$V/later/later_answer_$K.json" "$H/later_answer_$K.json" && echo "filed $(sha256sum "$H/later_answer_$K.json" | cut -c1-12)"
