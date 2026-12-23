"""The list the reader test takes for its later answers. usage, from sp_durable: mk_later.py OUT.json"""
import hashlib,json,sys
from pathlib import Path
p="Mark/review/r1/record_K4_out/later_answer_K4.json"; b=Path(p).read_bytes(); d=json.loads(b)
Path(sys.argv[1]).write_bytes((json.dumps([{"run":d["run"],"record":p,"record_sha256":hashlib.sha256(b).hexdigest(),"note":"One question about the reason at 14:12-16 (W10-004), which this reader had called thin; its first mark stays in grades. It now calls the reason real. It also says that it is no independent grader here, because two sentences of the reason are its own words, and that the point about where the words stop is only weak support. Both go to the end review."}],ensure_ascii=False,indent=1)+"\n").encode("utf-8"))
