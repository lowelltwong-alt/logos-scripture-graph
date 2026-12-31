p = "gen_w8.py"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:70]); s = s.replace(a, b)
rep("confirms the same words stand on each side of the verse line (MEASURED)", "confirms the same words stand across the verse line (MEASURED)")
rep("[WARRANT-onset:far] the first cry ends on its cause", "[WARRANT-onset:far] the opening cry ends on its cause")
rep("where the narrower rival would end its first row (INFERRED)", "where the narrower rival would end its opening row (INFERRED)")
rep('"lament of the first group over the city"', '"lament of the kings over the city"')
rep("18:10 closes the first lament on", "18:10 closes the kings' lament on")
rep("[WARRANT-onset:far] the first lament closes on", "[WARRANT-onset:far] the kings' lament closes on")
rep("its first sentence closes this group's cry", "its opening sentence closes this group's cry")
rep("ends the first exchange (INFERRED)", "ends the opening exchange (INFERRED)")
rep('"PANTOKRATOR_TITLE 19:6 (SBLGNT only)"', '"PANTOKRATOR_TITLE 19:6 (SBLGNT, not RP)"')
rep("and m_w8.py finds the one-hour phrase at 18:10, 18:17 and 18:19 only in the chapter (MEASURED).",
    "and m_w8.py sweeps the chapter and counts the one-hour phrase in three verses, 18:10, 18:17 and 18:19 (MEASURED).")
rep("and m_w8.py finds the verb of judging of 18:20 again only at 19:2, which ties 18:20 forward to the acclamation (MEASURED).",
    "and m_w8.py sweeps the book and counts the verb of judging of 18:20 in two verses, 18:20 and 19:2, which ties 18:20 forward to the acclamation (MEASURED).")
rep("and m_w8.py finds that verb form only at 18:20 and 19:2 in the book (MEASURED).",
    "and m_w8.py's sweep of the book counts that verb form in two verses, 18:20 and 19:2 (MEASURED).")
rep("m_w8.py finds the command to write at 1:11,", "m_w8.py's sweep of the book counts the command to write in twelve verses, 1:11,")
rep("and the refusal with the fellow-servant clause only at 19:10 and 22:9, beside", "and the refusal with the fellow-servant clause in two verses, 19:10 and 22:9, beside")
open(p, "w", encoding="utf-8", newline="\n").write(s); print("ok")
