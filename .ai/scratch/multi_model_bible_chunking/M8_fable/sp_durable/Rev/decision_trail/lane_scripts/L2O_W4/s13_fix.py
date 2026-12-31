O='C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/work/'
def ed(fn, E):
    s=open(O+fn,encoding='utf-8').read()
    for a,b in E:
        assert s.count(a)==1,(fn,s.count(a),a); s=s.replace(a,b)
    open(O+fn,'wb').write(s.encode('utf-8'))
ed('s09_findings.py',[
 ('(REPORTED, B:87-Re-morphgnt.txt), lemma row G4450, gloss "fiery red"\')','(REPORTED, B:87-Re-morphgnt.txt); its link to lemma row G4450 is INFERRED (K_B_STRONG_TBESG_FORM), whose gloss in TBESG is "fiery red" (REPORTED as that lexicon\\\'s claim)\')'),
 ('is the word of SBLGNT (sbl:Rev.6.4:4, lemma row G4450)','is the word of SBLGNT (sbl:Rev.6.4:4, an adjective in the nominative, REPORTED; lemma row G4450 by an INFERRED link)'),
])
ed('s10_build.py',[
 ("['G4442', 'G4450', ('G4442', AS), ('G4450', AS), ('G4450', OC)]","[('sbl:Rev.6.4:4', 'strongs'), 'G4442', 'G4450', ('G4442', AS), ('G4450', AS), ('G4450', OC)]"),
 ("['G4442', 'G4450'], C, 'red2'","[('sbl:Rev.6.4:4', 'strongs'), 'G4442', 'G4450'], C, 'red2'"),
])
ed('hand_checks.json',[
 ('lemma key G4450 (fiery red); both REPORTED.','lemma key G4450 (fiery red). The parses and RP\'s number are REPORTED; the number of the SBLGNT word is INFERRED, and the case and the part of speech, which are REPORTED, carry the finding.'),
 ('is another lexeme (G3752 beside G3753) and is disclosed.','has another lemma in MorphGNT (REPORTED) than RP\'s word in TBESG (G3752 by an INFERRED link, beside G3753) and is disclosed.'),
 (' {"tool": "work/s10_build.py", "args": "none", "rc": 0, "result": "this deliverable written with LF endings; its Greek collated as greek_collation says"}',
  ' {"tool": "work/s12_num.py", "args": "none", "rc": 0, "result": "re-measured for the findings: 65 RP verse starts, none at a chapter\'s first verse; 3 signs at 7:9; 6 signs in 7:14-7:17; SBLGNT present, present, future, future at 7:15 (2) and 7:17 (2); G4450: rp 0, sbl 2"},\n {"tool": "work/s10_build.py", "args": "none", "rc": 0, "result": "this deliverable written with LF endings; its Greek collated as greek_collation says"},\n {"tool": "work/s11_verify.py", "args": "none", "rc": 0, "result": "run on each build: every old text found exactly once in its field (or equal to the whole list), summary recomputed, 8 checks on each of 11 rows, every claim text found in its row, 0 CR bytes"}'),
])
print('ok')
