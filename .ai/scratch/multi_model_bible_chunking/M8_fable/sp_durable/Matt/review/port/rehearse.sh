# usage: rehearse.sh MIRROR_REVIEW_DIR OUT_PREFIX      every sitting, both join packets, then the two sittings-joined commands
cd "$1" || exit 1; F="$2"; m=claude-sonnet-5-5
python -B fake_reader.py "$F" </dev/null 2>&1 | tail -2; python -B fake_join_reader.py "$F" </dev/null 2>&1 | tail -2
for n in "1 1-4" "2 5-8" "3 9-12"; do set -- $n; python -B assemble_review.py --out "$F$1" --reviewer-model $m --packets-range $2 </dev/null 2>&1 | tail -1 | cut -c1-520; done
for n in "1 91-91" "2 92-92"; do set -- $n; python -B assemble_review.py --out "$F$1" --reviewer-model $m --packets r1/joins/packets --packets-range $2 </dev/null 2>&1 | tail -1 | cut -c1-420; done
python -B assemble_review.py --join "S1=${F}1:1-4,S2=${F}2:5-8,S3=${F}3:9-12" --join-readings "S1=${F}1:91-91,S2=${F}2:92-92" --to "${F}_review.json" --reviewer-model $m </dev/null 2>&1 | tail -1 | cut -c1-900
