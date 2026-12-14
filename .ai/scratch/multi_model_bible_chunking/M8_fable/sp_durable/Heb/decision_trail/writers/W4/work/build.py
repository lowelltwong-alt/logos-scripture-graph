import json
from rows_a import A
from rows_b import B
open("W4_rows.copy.jsonl","w",encoding="utf-8",newline="\n").write("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in A+B)); print(len(A+B))
