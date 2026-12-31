#!/bin/sh
# Measure, land and record one Fable sitting. usage: land_fable.sh F1 AGENT "1-4" "91-91|-" TOKENS TOOLS MS   (run from sp_durable; S and P in the environment)
set -u; L=$1; A=$2; O="$S/luke_rv/reader_$L"; R=Luke/luke_review_attempt_receipts.jsonl; T=Luke/decision_trail/readers/RF/$L; M="$S/luke_rv/meas"; mkdir -p "$M"
J=""; [ "$4" = "-" ] || J="--joins $4"; OUTS="--output $O/part_review.json"; [ "$4" = "-" ] || OUTS="$OUTS --output $O/join_review.json"
rm -f "$M/$L.json"
python -X utf8 -B Luke/review/read_coverage.py "$P/agent-$A.jsonl" --sp Luke/review --packets $3 $J --json "$M/$L.json" > "$M/$L.txt" && \
python -X utf8 -B Luke/review/check_opened.py "$P/agent-$A.jsonl" $L > "$M/$L.opened.json" && grep -q '"count": 0' "$M/$L.opened.json" && \
{ [ -f "$O/final_message.txt" ] || python -X utf8 -B Luke/review/final_message.py "$P/agent-$A.jsonl" "$O/final_message.txt"; } && \
python -X utf8 -B Luke/review/land_reader.py --lane $L --out "$O" --packets $3 $J --model claude-fable-5-2 --final "$O/final_message.txt" && \
cp -n "$M/$L.json" $T/lane_read_coverage.v1.json && cp -n "$M/$L.opened.json" $T/lane_opened.v1.json && python -X utf8 -B Luke/review/check_sent.py "$P/agent-$A.jsonl" Luke/review/launch_message_READER_$L.txt > $T/lane_sent_and_model.v1.json && \
python -X utf8 -B Luke/review/fable_outcome.py $L "$3" "$4" > "$O/outcome.txt" && cat "$O/outcome.txt" && \
python -X utf8 -B Luke/review/append_review_row.py landing --attempt luke_reader_${L}_a1 --execution 1 --agent-id $A --outcome-file "$O/outcome.txt" --tokens $5 --tools $6 --ms $7 $OUTS --expect-before $(sha256sum $R | cut -c1-64) | tail -1
