# How this reader's texts and marks were made

1. `mk_blind_texts.py` makes the six bare texts, T01.md to T06.md, from `Heb_rp.txt`, `Heb_sbl.txt` and `Heb_web_clean.txt`. They are not copied here; `verse_numbers_B1.v1.json` gives the digest of each and turns the verse numbers 1 to 303 back into chapter and verse.
2. `scan_blind.py` searched everything the reader was given for our breaks, passages, counts and chapters (`scan_B1.v1.json`), and found seven of seven planted faults.
3. `BRIEF_B1.template.md` and `build_blind_launch.py` made the brief and the launch message (`review/BRIEF_B1.md`, `review/launch_message_B1.txt`). `check_division.py` is the form check the reader ran on its own file.
4. `reading_check_B1.py` measured, on the run's own record, what was on the reader's screen and in what order.
5. `mark_blind_division.py` laid its breaks beside ours (`marks_B1.v1.json`). `mk_b1_rows.py` wrote its two receipt rows.

`work/` holds the two small scripts the reader wrote to join its six files into one.
