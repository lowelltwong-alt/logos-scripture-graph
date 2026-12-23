#!/bin/bash
python -B "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/lexical/lexical_layer.py" --book Heb lemma "$1" > "ab_$2.txt"
awk '/^---- abbott_smith/{f=1;next} /^---- /{f=0} f' "ab_$2.txt" | head -${3:-8} | cut -c1-${4:-300}
