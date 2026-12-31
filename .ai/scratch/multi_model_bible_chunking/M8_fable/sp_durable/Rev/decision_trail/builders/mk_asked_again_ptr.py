"""mk_asked_again_ptr.py: from the approved full messages (rec/aa_inst), the same messages with the entries moved to one file per reader.
The message keeps every other word; where the entries stood it names the file and its sha256. The entries file holds exactly the entry texts that were printed."""
import json, re, hashlib
from pathlib import Path
SRC, OUT = Path("rec/aa_inst"), Path("rec/aa_ptr"); OUT.mkdir(exist_ok=True)
DEST = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\decision_trail\readers\R%d\asked_again_entries_R%d.txt"
man = json.load(open(SRC / "asked_again_manifest.json", encoding="utf-8"))
for k in (2, 3, 4, 5):
    t = (SRC / ("asked_again_R%d.txt" % k)).read_text(encoding="utf-8")
    blocks = re.findall(r"(The entry for [^\n]+, as it now stands:\n\{\n.*?\n\}\n)", t, flags=re.S)
    ents = "\n".join(b for b in blocks); ef = OUT / ("asked_again_entries_R%d.txt" % k); ef.write_text(ents, encoding="utf-8", newline="\n")
    h = hashlib.sha256(ef.read_bytes()).hexdigest()
    first = t.index(blocks[0]); last = t.index(blocks[-1]) + len(blocks[-1])
    n = len(blocks)
    new = t[:first] + ("The %s, as %s now stand%s, %s printed whole in the file %s (sha256 %s). Please read that file whole before you answer.\n" % ("entry" if n == 1 else "entries", "it" if n == 1 else "they", "s" if n == 1 else "", "is" if n == 1 else "are", DEST % (k, k), h)) + t[last:]
    new = new.replace("is printed below as it now stands.", "is in the file named below, as it now stands.").replace("are printed below as they now stand.", "are in the file named below, as they now stand.")
    new = new.replace("You may open your reasons files above by their exact path;", "You may open that file and your reasons files above by their exact paths;").replace("You may open your reasons file above by its exact path;", "You may open that file and your reasons file above by their exact paths;")
    assert "printed below" not in new and "that file and your reasons" in new, new[-400:]
    p = OUT / ("asked_again_R%d.txt" % k); p.write_text(new, encoding="utf-8", newline="\n")
    assert "With the entry as it now stands, how do you grade the reason: real, thin or false? Give your reason." in new
    print("R%d message %d chars %s | entries file %d chars %s" % (k, len(new), hashlib.sha256(p.read_bytes()).hexdigest()[:12], len(ents), h[:12]))
