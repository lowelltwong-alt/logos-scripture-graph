# ask_pre.sh K...   before the question is sent: filed files equal the staged ones, memory CLEAR, use so far, the time; then prints the message
. "$(dirname "$0")/ask_env.sh"; mkdir -p "$V/later"
for K in "$@"; do
  [ -e "$V/later/asked_at_$K" ] && { echo "STOP: $K was already asked"; exit 1; }
  cmp "$V/ask/ask_$K.txt" "Acts/decision_trail/readers/$K/ask_$K.txt" && cmp "$V/ask/ptr_$K.txt" "$Q/ptr_$K.txt" && cmp "$V/ask/ask_$K.facts.json" "$Q/ask_$K.facts.json" || { echo "STOP: $K is not filed as staged"; exit 1; }
  $R Acts/fix_pass/tools/usage.py "$K=$AD/agent-$(id "$K").jsonl" > "$V/later/ub_$K" 2>&1 || { echo "STOP usage $K"; exit 1; }
done
[ "$(sha256sum Acts/disputes.json | cut -c1-12)" = 26bc55159f2a ] || { echo "STOP: the record changed"; exit 1; }
python -X utf8 -B "$(cygpath -m "$N")/mem_disk_check.py" > "$V/later/mem_$1" 2>&1; rc=$?; tail -1 "$V/later/mem_$1" | cut -c1-200; [ $rc -eq 0 ] || { echo "STOP memory rc $rc"; exit 1; }
for K in "$@"; do date -u +%FT%H:%M:%SZ > "$V/later/asked_at_$K"; echo "== $K to $(id "$K") at $(cat "$V/later/asked_at_$K")"; cat "$Q/ptr_$K.txt"; done
