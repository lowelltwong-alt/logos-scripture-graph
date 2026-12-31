# rec.sh ARGS...: append_review_row.py behind the pin guard, in one process
cd "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable" || exit 1
BASHW="$(cygpath -m "$(command -v bash)")"; F=Acts/acts_review_attempt_receipts.jsonl; X=ABSENT; [ -f "$F" ] && X=$(sha256sum "$F" | cut -d' ' -f1)
exec bash Acts/writer_lanes/run_py.sh Mark/p0_scripts/guarded_run.py --target "$F" -- "$BASHW" Acts/writer_lanes/run_py.sh Acts/review/append_review_row.py "$@" --expect-before "$X"
