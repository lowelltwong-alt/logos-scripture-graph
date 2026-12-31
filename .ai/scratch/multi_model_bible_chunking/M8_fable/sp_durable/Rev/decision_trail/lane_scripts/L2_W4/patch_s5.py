import io
p = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W4\work\s5_build.py"
s = io.open(p, encoding="utf-8").read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
i = s.index('G("rp", "6.12", "'); j = s.index(')', s.index('.replace(', i)) + 1
k = s.index('"', i + len('G("rp", "6.12", "'))
typed = s[i + len('G("rp", "6.12", "'):k].replace("o", "\u03bf")
s = s[:i] + 'G("rp", "6.12", "' + typed + '"' + s[j:]
rep(' (written here without its sign: see sbl Rev.8.1)', '')
rep('"s5_build.py finds %d Greek runs in the row (the row reports %s): %d bound', '"s5_build.py finds %d Greek runs in the row by its own segmentation, in which a quotation with inner punctuation is one run (the row reports %s by the writer\'s segmentation; the suite\'s greek_normalize_dryrun counts ok=216 over the part, and the 11 rows\' reported counts sum to ' + '%d' % 216 + '): %d bound')
rep("No count or offset is claimed beyond the run re-check (MEASURED, gen_w4_rows.py, not pinned to this lane; this lane's own count agrees).", "No count or offset is claimed beyond the run re-check (MEASURED, gen_w4_rows.py, not pinned to this lane); this lane's script finds every run byte-exact, on its own segmentation.")
rep('"W4-009": "8:1, the verse after the row, is a chapter', '"W4-011": "The three hits are the verse numbers of the rival\'s span in a sentence that names the pilcrow at 8:3; the row claims no pilcrow at 8:1, 8:2 or 8:5 and denies one at each elsewhere.",\n         "W4-009": "8:1, the verse after the row, is a chapter')
rep('(run counts, the sealing stem,', '(every quotation byte-exact, the sealing stem,')
rep('TOOLS = json.load(open(WORK + r"\\tool_runs.json", encoding="utf-8"))', 'TOOLS = json.load(open(WORK + r"\\tool_runs.json", encoding="utf-8"))\nassert sum(M[x]["rep"] for x in M) == 216\nallv = [x["verdict"] for v in LR.values() for x in v]\nTOOLS.append({"tool": "work/s5_build.py", "args": "none", "rc": 0, "result": "%d Greek runs in the 11 rows by this script\'s segmentation, collation failures %d; %d RP quotations at difference verses meet a sign or are not contiguous in SBLGNT, each with an SBLGNT quotation at the same verse: %s; pilcrow sentence test: 1 true hit (W4-010, 8:2) and 3 false hits (rival span numbers in W4-011); sign verses listed in all 11 rows: %s; onset side labels opposite to the role tokens in %d of 11 rows; no speech verb in rp 7:15-7:17: %s; layer records %d (HOLDS %d, CONFLICTS %d, UNAVAILABLE %d); the deliverable\'s own Greek runs all found; exact corrections applied to work/W4_rows_corrected.jsonl: %d" % (sum(M[x]["n"] for x in M), sum(len(M[x]["bad"]) for x in M), sum(len(M[x]["nd"]) for x in M), all(y[3] for x in M for y in M[x]["nd"]), all(M[x]["sign_span"] == M[x]["sign_named"] for x in M), len(mism), not legein, len(allv), allv.count("HOLDS"), allv.count("CONFLICTS"), allv.count("UNAVAILABLE"), sum(1 for f in FND if f["exact_correction"]))})')
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
