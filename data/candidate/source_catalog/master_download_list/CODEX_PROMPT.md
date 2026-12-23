You are reviewing the Logos master download list. Do not download any source file. Work only on the list files.

Files: master_download_list.csv, image_text_pairs.csv and README.md (read the README's Goal, Rules and Columns first; they define what the list is for and what counts as in scope).

Tasks:
1. Check every row against the Goal and Rules. Flag: wrong or dead official URLs (check with an HTTP HEAD request, nothing larger than 5 MB), unofficial or pirate sources, licence statements that don't match the source's own terms page, wrong rights class, wrong format group (images vs machine-readable text), and duplicates (same work listed twice under different IDs).
2. Find gaps: important items nobody has listed. Look especially at Greek NT and Septuagint papyri and codices, Hebrew Bible manuscripts, ancient versions, early printed Bibles, critical editions, lexicons, the church fathers' and theologians' commentaries, homilies and letters to each other, patristic Scripture-citation data, and open machine-readable Bible datasets. For each image witness, look for a machine-readable transcription and pair them in image_text_pairs.csv.
3. Mark the "Quotes Scripture" column for fathers, commentaries and letters (Very heavy / Heavy / Moderate).
4. Add new rows in exactly the same columns, with IDs prefixed `new.`, Status "Not yet listed (gap)", and "Listed in: Codex". Fix errors in place and describe each fix.

Output: open a pull request on the branch your session allows, changing only the list files (and a short CHANGES note listing every fix and addition with its reason and the source page you checked). Follow the repo's AGENTS.md conventions for task IDs, handoff and commit trailers. Do not change any other files. Only the owner decides source rights; mark anything uncertain "Check terms".
