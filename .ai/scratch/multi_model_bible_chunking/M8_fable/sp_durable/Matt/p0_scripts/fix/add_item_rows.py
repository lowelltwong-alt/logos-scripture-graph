"""A confirm record names an asked change by its number alone. The index and the closing check need the passages, so this writes the same record with the rows of each item, taken from the change list that the record names by digest. Nothing the reader wrote is changed.
usage: add_item_rows.py CONFIRM.json FIX_LIST.json OUT.json"""
import hashlib, json, sys
from pathlib import Path
b = Path(sys.argv[1]).read_bytes(); d = json.loads(b); L = Path(sys.argv[2]).read_bytes()
if hashlib.sha256(L).hexdigest() != d["fix_list_sha256"]: sys.exit("REFUSED: another change list")
R = {i["n"]: list(dict.fromkeys(i["rows"] + [q["decision_id"] for q in i.get("new_rows") or []])) for i in json.loads(L)["items"]}
for i in d["items"]: i["rows"] = R[i["n"]]
d["item_rows_added"] = {"by": "add_item_rows.py", "from_sha256": hashlib.sha256(b).hexdigest(), "from_file": "as_assembled_by_the_reader.json"}
Path(sys.argv[3]).open("xb").write((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(len(d["items"]), "items named")
