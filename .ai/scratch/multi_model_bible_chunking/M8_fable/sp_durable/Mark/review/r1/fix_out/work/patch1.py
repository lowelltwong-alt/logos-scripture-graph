p = "newrows.py"; s = open(p, encoding="utf-8").read()
for a, b in [
 ("and because those who ask are not the one who spoke at 13:1 (INFERRED).", "and because four named disciples now ask where one unnamed disciple had spoken at 13:1 (INFERRED)."),
 ("shuts the day by its late hour and by the departure {q:R11.11:19-21}, a village already named at 11:1 (INFERRED).", "shuts the day by its late hour and by the return to Bethany, {q:R11.11:19-21}, which 11:1 had named (INFERRED)."),
 ("'At 7:16/7:17, 9:27/9:28 and 10:9/10:10 too the public", "'At 7:16/7:17 (7:15/7:17 in SBLGNT, which prints no 7:16), 9:27/9:28 and 10:9/10:10 too the public")]:
    assert s.count(a) == 1, a; s = s.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(s)
