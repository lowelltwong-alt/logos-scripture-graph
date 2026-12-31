"""plan_def: the Acts parent and part spans (WEB face), the single source the measurement and generator scripts read.
Lane S, attempt acts_strategy_a1#e1. Verse counts are never typed here: the generator measures them from
acts_lib.WEB_VERSES."""

PARENTS = [
    ("P01", "1:1", "1:14", "Prologue, commission, ascension and the waiting company (Luke 24 overlap)"),
    ("P02", "1:15", "1:26", "Peter's address and the choice of Matthias"),
    ("P03", "2:1", "2:47", "Pentecost: the event, Peter's speech with its frame and response, the community summary"),
    ("P04", "3:1", "4:22", "The lame man healed, the portico speech broken off, the arrest and first hearing"),
    ("P05", "4:23", "5:16", "Release and prayer; the common life, Barnabas, Ananias and Sapphira; the signs summary"),
    ("P06", "5:17", "5:42", "Second arrest, night release, hearing, Gamaliel, flogging and teaching summary"),
    ("P07", "6:1", "6:7", "The Seven appointed; growth notice"),
    ("P08", "6:8", "8:3", "Stephen: accusation, speech with its frame, death; the persecution and Saul"),
    ("P09", "8:4", "8:25", "Philip in Samaria; Simon; the apostles' visit"),
    ("P10", "8:26", "8:40", "Philip and the Ethiopian official"),
    ("P11", "9:1", "9:31", "Saul's call, Damascus and Jerusalem; summary notice"),
    ("P12", "9:32", "9:43", "Peter at Lydda and Joppa"),
    ("P13", "10:1", "10:48", "Cornelius: visions, journey, speech, the Spirit and baptism"),
    ("P14", "11:1", "11:18", "Peter's account at Jerusalem (the second telling)"),
    ("P15", "11:19", "11:30", "The church at Antioch; the famine relief"),
    ("P16", "12:1", "12:24", "Herod: James killed, Peter freed, Herod's death; growth notice"),
    ("P17", "12:25", "13:12", "Return to Antioch, the sending of Barnabas and Saul, Cyprus"),
    ("P18", "13:13", "13:52", "Pisidian Antioch: the synagogue speech with its frame and the double response"),
    ("P19", "14:1", "14:28", "Iconium, Lystra and Derbe; the return to Antioch"),
    ("P20", "15:1", "15:35", "The Jerusalem meeting, the letter and its delivery"),
    ("P21", "15:36", "16:5", "The parting, Timothy, the decisions delivered; summary notice"),
    ("P22", "16:6", "16:15", "The way blocked, the Macedonian vision, Lydia"),
    ("P23", "16:16", "16:40", "Philippi: the slave girl, the prison, the jailer, the release"),
    ("P24", "17:1", "17:15", "Thessalonica and Berea"),
    ("P25", "17:16", "17:34", "Athens: the Areopagus speech with its frame and response"),
    ("P26", "18:1", "18:23", "Corinth, Gallio, the itinerary back to Antioch and out again"),
    ("P27", "18:24", "19:7", "Apollos; the twelve at Ephesus"),
    ("P28", "19:8", "19:20", "Ephesus: the hall, the healings, Sceva's sons, the books burned; growth notice"),
    ("P29", "19:21", "19:41", "The resolve for Jerusalem and Rome; the riot at Ephesus"),
    ("P30", "20:1", "20:16", "Macedonia and Greece; Troas and Eutychus; the coasting voyage"),
    ("P31", "20:17", "20:38", "Miletus: the farewell speech with its frame and parting"),
    ("P32", "21:1", "21:16", "The voyage to Caesarea; Tyre; Agabus"),
    ("P33", "21:17", "21:26", "Jerusalem: James and the elders, the vow"),
    ("P34", "21:27", "22:29", "The temple riot, the arrest, the defence to the people broken off, the citizenship"),
    ("P35", "22:30", "23:11", "Before the council; the night vision"),
    ("P36", "23:12", "23:35", "The plot, the transfer to Caesarea, the tribune's letter"),
    ("P37", "24:1", "25:12", "Before Felix and before Festus; the appeal to Caesar"),
    ("P38", "25:13", "26:32", "Agrippa and Bernice; the defence before Agrippa broken off; the verdict"),
    ("P39", "27:1", "27:44", "The voyage, the storm and the shipwreck"),
    ("P40", "28:1", "28:16", "Malta and the road to Rome"),
    ("P41", "28:17", "28:31", "Rome: the Jewish leaders, the Isaiah citation, the open ending"),
]

PARTS = [
    ("W01", "1:1", "2:47"),
    ("W02", "3:1", "5:42"),
    ("W03", "6:1", "8:3"),
    ("W04", "8:4", "9:43"),
    ("W05", "10:1", "12:24"),
    ("W06", "12:25", "14:28"),
    ("W07", "15:1", "16:40"),
    ("W08", "17:1", "19:41"),
    ("W09", "20:1", "21:26"),
    ("W10", "21:27", "23:35"),
    ("W11", "24:1", "26:32"),
    ("W12", "27:1", "28:31"),
]

# The notice-panel frame adopted in section 1: panel closures (WEB face).
PANELS = [
    ("I", "1:1", "6:7"), ("II", "6:8", "9:31"), ("III", "9:32", "12:24"),
    ("IV", "12:25", "16:5"), ("V", "16:6", "19:20"), ("VI", "19:21", "28:31"),
]
