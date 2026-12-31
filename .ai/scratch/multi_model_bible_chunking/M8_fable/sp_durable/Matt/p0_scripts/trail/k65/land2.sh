# usage: land1.sh K<n> AGENT_ID : usage after, then land_ask.v3 into asks/out
n=$1; id=$2; A="$S/matt_trail/lean/cf/k73/asks"; [ -e "$A/usage_after_$n.txt" ] || py "$SP/Matt/p0_scripts/trail/usage.py" "$n=$P/agent-$id.jsonl" > "$A/usage_after_$n.txt"
py "$A/land_ask.v3.py" "$P/agent-$id.jsonl" "$A/ptr/ptr_$n.txt" "$SP/Matt/decision_trail/readers/$n/ask_$n.txt" "Matt/decision_trail/readers/$n/ask_$n.txt" "$SP/Matt/p0_scripts/trail/k65/ask_$n.facts.json" "$(cat $A/asked_at_$n.txt)" "$A/usage_before_$n.txt" "$A/usage_after_$n.txt" "$A/out3/later_answer_$n.json"
