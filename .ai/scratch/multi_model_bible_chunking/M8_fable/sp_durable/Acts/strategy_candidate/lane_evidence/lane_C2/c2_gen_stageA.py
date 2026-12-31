"""Lane C2 Stage A generator: writes c2_independent_reading.json (LF) from the seam judgements below,
attaching script-sliced witness text on both sides of each seam (WEB tail of the previous verse, WEB and RP head of
the seam verse). Records the sha256 in final_message.md. Run once; never edit the output afterwards."""
import json, re, hashlib
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_C2"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"

def load_greek(name):
    d = {}
    with open(SP + "\\Acts\\" + name, encoding="utf-8") as f:
        for ln in f.read().split("\n"):
            if "\t" in ln:
                r, t = ln.split("\t", 1); d[r] = t
    return d
def load_web():
    d, order, ch, cur = {}, [], None, None
    with open(SP + r"\Acts\Acts_web_clean.txt", encoding="utf-8") as f:
        for ln in f.read().split("\n"):
            m = re.match(r"^===== ACTS (\d+) =====$", ln)
            if m: ch = int(m.group(1)); cur = None; continue
            m = re.match(r"^\[v\] (\d+) ?(.*)$", ln)
            if m: cur = "Acts.%d.%s" % (ch, m.group(1)); d[cur] = m.group(2); order.append(cur); continue
            if ln.strip() in ("", "\u00b6"): continue
            if cur: d[cur] += " " + ln.strip()
    return d, order
rp = load_greek("Acts_rp.txt"); web, order = load_web()
def clean(t):
    t = t.replace("[fn]", "").replace("|q1", "").replace("|q2", "").replace("\u00b6", "")
    return re.sub(r"\s+", " ", t).strip()
real = [r for r in order if clean(web[r])]          # skips WEB empty markers
pos = {r: i for i, r in enumerate(real)}

S = [  # (WEB ref of first verse of the new unit, level, confidence, closing-side signal, opening-side signal, note)
("1:6","subsection","medium","recap of the forty days and the command to wait (1:3-5) ends in the Lord's own words","resumptive 'therefore' + new scene: the disciples come together and ask a question","prologue extent unsure: 1:1-2 address and recap; rivals at 1:3 or 1:4"),
("1:12","section","high","the two men's word closes the ascension scene ('will come back in the same way')","'Then' + return journey with a place notice (Olivet to Jerusalem)",""),
("1:15","subsection","medium","1:14 summary of persevering prayer with the list of names","'In these days' + Peter stands up among the disciples (speech frame)","rival: 1:12-26 one unit"),
("2:1","section","high","the lot falls on Matthias, 'counted with the eleven apostles'","time notice: the day of Pentecost; new event",""),
("2:5","subsection","medium","2:4 outpouring and speaking in other languages","'Now there were' + new cast: devout Jews from every nation",""),
("2:14","subsection","high","the crowd's double reaction, perplexity and mockery ('filled with new wine')","Peter stands with the eleven and addresses the men of Judea",""),
("2:37","subsection","high","climactic conclusion addressed to 'all the house of Israel'","audience reaction ('cut to the heart') and their question","speech ends by audience reaction; dialogue continues 2:38-40"),
("2:42","subsection","medium","response and count ('about three thousand souls')","iterative summary of the community's life","rivals: 2:41 (resumptive particle) or 2:43 (RP pilcrow)"),
("3:1","section","high","growth notice: 'The Lord added ... day by day'","new scene: Peter and John go up to the temple at the hour of prayer","the phrase 'to the same place / together' closes the previous verse in SBLGNT and opens this one in RP; disclosure only"),
("3:11","subsection","medium","the people see and recognise the healed man, 'filled with wonder'","the people run together at Solomon's porch; speech frame follows",""),
("4:1","subsection","medium","speech ends: 'turning away every one of you from your wickedness'","'As they spoke' + arrest by priests, captain and Sadducees","interruption closes the speech; the narrative runs on"),
("4:5","subsection","medium","'it was now evening' + growth notice (about five thousand)","'the next day' + new cast: rulers, elders, scribes",""),
("4:13","subsection","medium","speech climax: 'no other name under heaven'","the council's reaction to their boldness",""),
("4:23","section","high","release ('they let them go') + narrator's note on the man's age","'Being let go' + they come to their own company (new place and cast)",""),
("4:32","section","high","prayer answered: the place shaken, 'spoke the word of God with boldness'","summary of the believers' common life",""),
("4:36","subsection","low","summary closes: 'distribution was made to each'","a named individual example (Joses called Barnabas)","rivals: no seam (4:36-37 illustrates 4:32-35), or 4:36-5:11 as paired examples"),
("5:1","subsection","medium","Barnabas lays the money 'at the apostles' feet'","'But a certain man' + a contrasting named pair (Ananias, Sapphira)",""),
("5:12","section","high","'Great fear came on the whole assembly' (repeats 5:5)","summary of signs and wonders by the apostles' hands",""),
("5:17","section","high","'they were all healed'","the high priest rises up: new antagonist, arrest",""),
("5:34","subsection","medium","the council's reaction ('determined to kill them') closes the apostles' answer","Gamaliel stands up in the council (speech frame)",""),
("6:1","section","high","resumptive close: 'never stopped teaching and preaching Jesus'","'in those days' + growing number + complaint",""),
("6:8","macro","high","growth notice: 'The word of God increased'","new protagonist introduced (Stephen, full of faith and power)",""),
("7:2","subsection","medium","the high priest's question 'Are these things so?'","the speech opens ('Brothers and fathers, listen') after a short frame inside the same verse","rival 7:1; frame and speech share 7:2"),
("7:54","subsection","high","invective close: the law received 'and didn't keep it'","audience reaction ('cut to the heart')","speech ends by audience reaction"),
("8:4","macro","medium","Stephen buried; Saul ravages the assembly (8:2-3)","resumptive 'those who were scattered' preach the word; Philip in Samaria follows","rival seam 8:1; that verse holds both the close (Saul consenting) and the open (persecution, scattering)"),
("8:9","subsection","medium","'There was great joy in that city'","a new named character (Simon) introduced",""),
("8:14","subsection","medium","Simon's belief and amazement","the apostles at Jerusalem hear: new cast arrives",""),
("8:26","section","high","resumptive close: return to Jerusalem preaching in Samaritan villages","an angel of the Lord speaks to Philip: new road, new character",""),
("9:1","section","high","Philip preaches 'until he came to Caesarea'","return to Saul ('still breathing threats'), resuming 8:3",""),
("9:10","subsection","medium","three days without sight, food or drink","a new character (Ananias) and a vision",""),
("9:20","subsection","low","sight restored, baptism, 'took food and was strengthened'","a stay with the Damascus disciples (inside 9:19) then immediate synagogue preaching","the turn falls inside 9:19 (RP mid-verse pilcrow); rival 9:19"),
("9:23","subsection","medium","Saul 'confounded the Jews ... proving that this is the Christ'","time notice ('many days were fulfilled') + plot",""),
("9:26","subsection","medium","escape through the wall in a basket","arrival in Jerusalem",""),
("9:32","macro","high","summary notice: the assemblies 'had peace and were built up'","return to Peter travelling; Lydda",""),
("9:36","subsection","medium","'they turned to the Lord'","new place and character (Joppa, Tabitha)",""),
("10:1","section","high","Peter 'stayed many days in Joppa with a tanner named Simon'","new place and character (Caesarea, Cornelius)",""),
("10:9","subsection","medium","Cornelius 'sent them to Joppa'","'on the next day' + Peter on the housetop (vision)",""),
("10:17","subsection","medium","the vessel 'received up into heaven'","Peter perplexed while the messengers arrive",""),
("10:24","subsection","low","the messengers lodged (10:23a)","next-day departure (10:23b), next-day arrival at Caesarea","the turn falls inside 10:23 (RP mid-verse pilcrow); rival 10:23"),
("10:34","subsection","medium","Cornelius: 'to hear all things that have been commanded you'","Peter opens his mouth (speech frame)",""),
("10:44","subsection","medium","speech ends: remission of sins for everyone who believes","'While Peter was still speaking' the Spirit falls","interruption closes the speech"),
("11:1","section","high","'asked him to stay some days'","the report reaches the apostles and brothers in Judea",""),
("11:4","subsection","low","criticism: 'You went in to uncircumcised men'","Peter begins to explain 'in order' (speech frame)",""),
("11:19","section","high","'God has also granted to the Gentiles repentance to life'","resumes the wording of 8:4 ('those who were scattered'); new place Antioch",""),
("11:27","subsection","medium","'disciples were first called Christians in Antioch'","'in these days' + prophets come down from Jerusalem",""),
("12:1","section","high","relief sent 'by the hands of Barnabas and Saul'","'about that time' + new antagonist (King Herod)",""),
("12:6","subsection","low","resumptive: Peter kept in prison, constant prayer","the night before Herod's hearing; the angel",""),
("12:18","subsection","low","Peter 'departed, and went to another place'","'when it was day' + stir among the soldiers",""),
("12:20","subsection","medium","Herod goes down to Caesarea and stays there","new conflict with Tyre and Sidon",""),
("13:1","macro","medium","growth notice (12:24) + Barnabas and Saul complete the errand of 11:30 (12:25)","new place and cast: prophets and teachers at Antioch","rival 12:25 (directly after the growth notice)"),
("13:4","subsection","medium","'they sent them away'","resumptive: sent out by the Holy Spirit, to Seleucia and Cyprus",""),
("13:13","section","high","the proconsul believes, astonished at the teaching","departure from Paphos ('Paul and his company'); John leaves",""),
("13:16","subsection","medium","the rulers of the synagogue invite a word of exhortation","Paul stands up and gestures (speech frame)",""),
("13:42","subsection","high","speech ends with a prophetic quotation ('a work which you will in no way believe')","going out of the synagogue; request for the next Sabbath","speech ends with a quotation"),
("13:44","subsection","medium","the synagogue breaks up; urged 'to continue in the grace of God'","'the next Sabbath' + the whole city gathers",""),
("14:1","section","medium","shaking off the dust; 'filled with joy and with the Holy Spirit'","place notice: in Iconium","arrival at Iconium is already told at 13:51"),
("14:8","subsection","high","'There they preached the Good News'","new place and character (Lystra, a lame man)",""),
("14:19","subsection","medium","they 'hardly stopped the multitudes from making a sacrifice'","hostile Jews arrive from Antioch and Iconium",""),
("14:21","subsection","low","departure to Derbe","the return journey through the cities",""),
("15:1","macro","high","return to Antioch, report, 'stayed there with the disciples for a long time'","new cast from Judea and a new dispute",""),
("15:6","subsection","medium","the Pharisee believers' demand","the apostles and elders gather",""),
("15:12","subsection","medium","Peter's speech ends: saved 'just as they are'","the multitude falls silent; narrated report of Barnabas and Paul",""),
("15:13","subsection","medium","the narrated report of signs among the Gentiles","after their silence James answers (speech frame inside the verse)",""),
("15:22","subsection","high","James's speech ends: Moses 'read in the synagogues every Sabbath'","'Then it seemed good': decision of apostles, elders and assembly",""),
("15:30","section","high","the letter ends with its farewell","resumptive: the envoys come to Antioch",""),
("15:36","macro","high","Paul and Barnabas 'stayed in Antioch, teaching and preaching'","'after some days' + Paul's proposal to revisit",""),
("16:1","subsection","low","Paul and Silas go through Syria and Cilicia","arrival at Derbe and Lystra; Timothy introduced",""),
("16:6","macro","medium","summary notice: the assemblies 'increased in number daily'","travel through Phrygia and Galatia; the Spirit forbids","the travel runs on across the notice"),
("16:11","subsection","medium","'concluding that the Lord had called us'","resumptive sailing from Troas to Macedonia",""),
("16:16","subsection","medium","Lydia 'persuaded us'","on the way to prayer: a new character (a slave girl)",""),
("16:19","subsection","medium","'It came out that very hour'","her masters see their loss; arrest",""),
("16:25","subsection","medium","'secured their feet in the stocks'","'about midnight': prayer, hymns, earthquake",""),
("16:35","subsection","medium","the jailer 'rejoiced greatly, with all his household'","'when it was day': the magistrates send word",""),
("17:1","section","high","they encourage the brothers 'and departed'","travel through Amphipolis and Apollonia to Thessalonica",""),
("17:10","section","high","security taken from Jason; 'they let them go'","sent away by night to Beroea",""),
("17:16","section","high","the escorts depart with instructions","Paul waiting at Athens",""),
("17:22","subsection","medium","narrator's aside on Athenian curiosity","Paul stands in the middle of the Areopagus (speech frame)",""),
("17:32","subsection","high","speech ends: God 'raised him from the dead'","reaction to the resurrection: some mock","reaction interrupts and closes the speech"),
("18:1","section","high","converts named (Dionysius, Damaris)","'after these things' + departure from Athens to Corinth",""),
("18:5","subsection","low","reasoning in the synagogue every Sabbath","Silas and Timothy arrive from Macedonia",""),
("18:12","subsection","medium","'a year and six months, teaching'","a new official (Gallio) and a tribunal",""),
("18:18","subsection","medium","'Gallio didn't care about any of these things'","Paul stays on, then departs from Corinth",""),
("18:24","subsection","medium","'strengthening all the disciples'","a new character (Apollos)","rival 18:23, which opens a journey"),
("19:1","section","medium","Apollos in Achaia 'powerfully refuted the Jews'","'while Apollos was at Corinth' + return to Paul at Ephesus",""),
("19:8","subsection","medium","'They were about twelve men in all'","synagogue ministry for three months",""),
("19:11","subsection","low","'all those who lived in Asia heard the word'","summary of special miracles",""),
("19:21","macro","high","growth notice: 'the word of the Lord was growing and becoming mighty'","'after these things had ended' + Paul's resolve: 'I must also see Rome'",""),
("19:23","section","high","'he himself stayed in Asia for a while'","'about that time' + no small disturbance",""),
("19:35","subsection","low","the two-hour chant 'Great is Artemis'","the town clerk quiets the crowd (speech frame)",""),
("20:1","section","high","the clerk 'dismissed the assembly'","'after the uproar had ceased' + departure",""),
("20:7","subsection","medium","'stayed seven days' at Troas","'on the first day of the week': gathering",""),
("20:13","subsection","medium","'brought the boy in alive, and were greatly comforted'","voyage by ship to Assos",""),
("20:17","section","medium","'hurrying to be in Jerusalem on the day of Pentecost'","from Miletus he summons the Ephesian elders",""),
("20:36","subsection","medium","speech ends with a saying of the Lord Jesus","'when he had spoken these things': kneeling and prayer",""),
("21:1","section","high","'they accompanied him to the ship'","departure by sea",""),
("21:7","subsection","low","farewell at Tyre; 'they returned home'","voyage completed to Ptolemais, then Caesarea",""),
("21:15","subsection","medium","'The Lord's will be done'","'after these days' + going up to Jerusalem",""),
("21:17","macro","medium","lodging arranged with Mnason","arrival at Jerusalem; reception by the brothers","rival 21:15"),
("21:27","section","high","purification 'until the offering was offered'","time notice (the seven days) + Jews from Asia",""),
("21:37","subsection","medium","'Away with him!'","about to be brought into the barracks: exchange with the commander",""),
("22:22","subsection","high","speech ends: 'I will send you out far from here to the Gentiles'","'They listened to him until he said that'","interruption closes the speech"),
("22:30","section","high","the commander afraid, having bound a Roman","'on the next day' + the council summoned",""),
("23:11","subsection","medium","Paul taken into the barracks","'the following night': the Lord stands by him",""),
("23:12","section","high","'you must testify also at Rome'","'when it was day' + conspiracy",""),
("23:23","subsection","medium","'Tell no one'","the commander orders the transfer",""),
("23:31","subsection","medium","the letter ends (a farewell word in RP only)","resumptive: the soldiers carry out the order",""),
("24:1","section","high","'kept in Herod's palace'","'after five days' + the accusers arrive",""),
("24:10","subsection","medium","'The Jews also joined in the attack'","Paul answers (defence frame inside the verse)",""),
("24:22","subsection","medium","speech ends with Paul's own quoted cry about the resurrection","Felix defers them",""),
("24:24","subsection","medium","custody with privileges","'after some days' + Felix with Drusilla",""),
("25:1","section","medium","two years pass; Felix leaves Paul in bonds","resumptive: Festus enters the province and goes up to Jerusalem","rival 24:27"),
("25:6","subsection","medium","'let them accuse him'","at Caesarea after ten days; the tribunal",""),
("25:13","section","high","'To Caesar you shall go'","'when some days had passed' + Agrippa and Bernice",""),
("25:23","subsection","medium","'Tomorrow ... you shall hear him'","resumptive 'on the next day' + the audience hall",""),
("26:1","subsection","low","Festus: no charges to specify","Agrippa's permission and Paul's gesture","rival: no seam inside 25:23-26:32"),
("26:24","subsection","high","speech ends: 'light to the people and to the Gentiles'","Festus interrupts with a loud voice","interruption closes the speech"),
("26:30","subsection","medium","'except for these bonds'","the king rises",""),
("27:1","macro","high","'if he had not appealed to Caesar'","decision to sail for Italy",""),
("27:9","subsection","medium","arrival at Fair Havens (travel end)","'when much time had passed' + Paul's warning",""),
("27:14","subsection","low","'sailed along Crete, close to shore'","'before long' + the storm wind",""),
("27:21","subsection","medium","'all hope that we would be saved was now taken away'","long without food; Paul stands up (speech frame)",""),
("27:27","subsection","medium","'we must run aground on a certain island'","'the fourteenth night' + nearing land",""),
("27:33","subsection","low","the soldiers cut away the boat","'while the day was coming on' + Paul urges food",""),
("27:39","subsection","medium","'throwing out the wheat into the sea'","'when it was day' + the land seen",""),
("28:1","section","high","'they all escaped safely to the land'","'when we had escaped' + the island named (inclusio on escape)",""),
("28:7","subsection","medium","the islanders say 'he was a god'","new character (Publius) and his lands",""),
("28:11","section","high","provisions put on board","'after three months' + departure",""),
("28:16","subsection","medium","'he thanked God, and took courage'","'when we entered into Rome' + custody arrangement",""),
("28:17","section","high","permitted to stay with a soldier guarding him","'after three days' + Jewish leaders summoned",""),
("28:23","subsection","medium","'everywhere it is spoken against'","an appointed day; many come to his lodging",""),
("28:30","section","high","Paul's final word ('they will also listen'), with the departure verse that RP and WEB print","closing summary of two whole years",""),
]

def tail(r, n=9):
    w = clean(web[r]).split(); return ("~ " if len(w) > n else "") + " ".join(w[-n:])
def head(t, n):
    w = clean(t).split(); return " ".join(w[:n]) + (" ~" if len(w) > n else "")
seams = []
for ref, lvl, conf, cl, op, note in S:
    r = "Acts." + ref.replace(":", ".")
    prev = real[pos[r] - 1]
    seams.append({"at": ref, "level": lvl, "confidence": conf, "closing_side": cl, "opening_side": op,
                  "slices": {"WEB_prev_verse_tail": [prev[5:].replace(".", ":"), tail(prev)],
                             "WEB_head": head(web[r], 9), "RP_head": head(rp[r], 5)},
                  "note": note})

macro = [
 {"shape": "growth_and_summary_notice_panels", "seams": ["6:8", "9:32", "13:1 (rival 12:25)", "16:6", "19:21"],
  "for": ["Five compact notices of the word or the assemblies growing stand at 6:7, 9:31, 12:24, 16:5 and 19:20; each is followed by a new cast, place or onset.",
          "6:7, 12:24 and 19:20 share the wording of the word growing; 9:31 and 16:5 share 'the assemblies' growing in number."],
  "against": ["Summary and growth notices are far more than five (2:41, 2:47, 4:4, 4:32-35, 5:12-16, 5:42, 11:21, 11:24, 13:49, 17:12, 28:30-31); choosing five is a reader's selection.",
              "16:5 sits inside a running travel sequence (16:1-10): the seam after it is weaker than the others.",
              "12:24 is followed by 12:25, which completes the errand of 11:30: the panel turn is 12:25 or 13:1.",
              "The last panel (19:21-28:31) is about nine chapters, far longer than the others, and holds its own strong seams (21:17, 27:1)."]},
 {"shape": "geographic_programme_of_1_8", "seams": ["8:4 (rival 8:1)", "13:1"],
  "for": ["1:8 names Jerusalem, Judea and Samaria, and the uttermost part of the earth.",
          "8:1 scatters the assembly 'throughout the regions of Judea and Samaria'; 13:47 repeats 'to the uttermost parts of the earth'; the book ends in Rome."],
  "against": ["The narrative outruns the programme: the Ethiopian (8:26-40), Cornelius (10) and Antioch with Cyprus and Phoenicia (11:19-26) come before 13.",
              "Paul returns to Jerusalem (15, 21-23) and six chapters of custody (21:17-26:32) sit in Judea inside the last stage.",
              "Rome is never called the end of the earth in the text."]},
 {"shape": "two_leading_figures_Peter_then_Paul", "seams": ["13:1"],
  "for": ["Peter dominates 1-5, 8:14-25, 9:32-11:18 and 12; he leaves 'to another place' at 12:17.",
          "From 13:9 ('Saul, who is also called Paul') Paul leads to the end."],
  "against": ["Saul is introduced at 7:58-8:3 and called in 9:1-30, and works at Antioch from 11:25.",
              "Peter speaks again at 15:7-11; Stephen (6-7) and Philip (8) carry whole sections without either figure; Barnabas leads 11:22-26 and is named first until 13:7."]},
 {"shape": "mission_itinerary", "seams": ["13:1", "15:1", "15:36", "18:23 or 18:24", "21:17", "27:1"],
  "for": ["13:2-3 and 14:26 form an inclusio: sent out from Antioch, returned to Antioch 'to the grace of God for the work which they had fulfilled'.",
          "Departures and returns are marked by travel notices; 27:1 opens the sea voyage."],
  "against": ["The text never numbers journeys.",
              "18:22-23 compresses a return and a new departure into one run of clauses, and the Apollos episode (18:24-28) interrupts at once.",
              "19:21 turns the narrative toward Jerusalem and Rome in the middle of the Asian ministry."]},
 {"shape": "resolve_and_journey_to_Rome_from_19_21", "seams": ["19:21"],
  "for": ["19:21 'I must also see Rome' is echoed by 23:11 ('you must testify also at Rome') and 27:24 ('You must stand before Caesar').",
          "From 19:21 on, the narrative moves toward Jerusalem and then Rome without a new mission base."],
  "against": ["19:23-41 and 20:1-6 still narrate Ephesus and Macedonia, so the turn is announced before the narrative follows it.",
              "It leaves one very long unit that needs strong internal seams (21:17, 27:1)."]},
]

hard = [
 {"where": "1:1-11", "why": "The prologue has no clean end: a first-person address (1:1-2) runs into a recap (1:3-5) that shifts from reported to direct speech inside 1:4 with no frame verb; 1:6 is the first scene onset."},
 {"where": "1:15-26", "why": "Peter's speech (1:16-22) holds a passage on Judas's death and the field's name (1:18-19) that can be read as the speaker's or the narrator's; the two Psalm quotations (1:20) end inside the speech, which resumes in 1:21."},
 {"where": "2:14-41", "why": "Speech extent: the address ends at 2:36, but Peter speaks again in dialogue (2:38-39) and 2:40 summarises 'many other words'; the speech-keyed reading and the scene-keyed reading end at different verses."},
 {"where": "2:41-47", "why": "Whether 2:41 closes Pentecost and 2:42 opens the summary, or 2:43 does (the RP pilcrow there is one edition's mark and decides nothing)."},
 {"where": "2:47-3:1", "why": "The words for 'together' close 2:47 in SBLGNT and open 3:1 in RP; the verse boundary is the same in both, so the seam is not moved, but a writer quoting the edge must not assume one attachment."},
 {"where": "3:11-4:4", "why": "The temple speech ends by interruption (4:1, 'As they spoke'); the narrative runs straight on into the arrest, so whether the unit ends at 3:26 or at 4:4 is a writer's judgement."},
 {"where": "4:23-31", "why": "A prayer quotes Psalm 2 (4:25-26) and applies it (4:27-28): where the quotation ends and the application begins is inside the prayer."},
 {"where": "4:32-5:11", "why": "Barnabas (4:36-37) is either the summary's example or the first of two contrasting examples with Ananias and Sapphira."},
 {"where": "5:34-40", "why": "Gamaliel's speech ends at 5:39; the words 'They agreed with him' close SBLGNT's 5:39 and open RP's 5:40 (measured), so a seam between 5:39 and 5:40 would leave the audience's assent on different sides in the two Greek witnesses."},
 {"where": "6:7", "why": "The growth notice closes 6:1-6 and may also close the whole of 1:1-6:7; 6:7 itself must stay with what precedes it."},
 {"where": "7:1-2", "why": "The hearing frame (7:1) and the speech onset share a verse with a short frame clause (7:2 'He said'); a speech-keyed unit must start at 7:1 or 7:2 and never cut the frame from the speech."},
 {"where": "7:2-53", "why": "Speech-internal turns (Abraham, Joseph at 7:9, Moses at 7:17, the anaphora at 7:35-38, the tabernacle at 7:44, the invective at 7:51) are units of the speech, not of the narrative frame."},
 {"where": "7:54-8:4", "why": "8:1 holds both the close of Stephen's death (Saul consenting) and the opening of the persecution and scattering; no boundary can fall inside it, so the seam is 7:60/8:1 or 8:3/8:4, each leaving part of 8:1-3 on the 'wrong' side."},
 {"where": "8:32-33", "why": "The Isaiah quotation's extent inside the narrative and its relation to the eunuch's question (8:34)."},
 {"where": "9:19", "why": "The healing closes and the stay with the Damascus disciples opens inside 9:19; a verse-level seam must choose 9:19 or 9:20."},
 {"where": "9:31", "why": "The notice may close only 9:1-30 or the whole of 8:4-9:31; the scope is a writer's judgement."},
 {"where": "10:23", "why": "The lodging of the messengers closes and Peter's departure opens inside 10:23."},
 {"where": "10:34-48", "why": "Peter's speech is interrupted by the Spirit falling (10:44); the speech is unfinished by the text's own account, so its end is the interruption, not a rhetorical close."},
 {"where": "11:4-18", "why": "Peter's retelling repeats chapter 10 as a speech; it ends with a rhetorical question (11:17) and the hearers' silence and praise (11:18)."},
 {"where": "12:24-13:3", "why": "12:24 (growth notice), 12:25 (errand of 11:30 completed, John Mark taken along) and 13:1 (new list at Antioch) give three candidate turns; 12:25 is also a variant site in its destination, which is disclosure, never boundary evidence."},
 {"where": "13:16-52", "why": "The synagogue speech ends with a prophetic quotation (13:41); 13:42-43 and 13:44-52 are two responses on two Sabbaths, either one unit with the speech or separate."},
 {"where": "14:14-18", "why": "The Lystra speech is framed by the apostles rushing in (14:14) and closed by the narrator ('Even saying these things'), not by a reaction verse."},
 {"where": "14:26-15:2", "why": "14:26-28 closes the journey by inclusio with 13:2-3; 15:1-2 starts a new dispute but is still at Antioch, so a writer may join 15:1-2 to the end of 14 or to the council."},
 {"where": "15:7-21", "why": "Peter's and James's speeches each begin inside a verse after a frame (15:7, 15:13); the Amos quotation ends at 15:17 or 15:18: in SBLGNT 15:18 is two words completing the quotation, in RP it is a full sentence that can be read as James's comment."},
 {"where": "15:23-29", "why": "The letter begins inside 15:23 after 'They wrote these things by their hand' and ends with a farewell in 15:29; its extent is clear, but a boundary at its start cannot cut 15:23."},
 {"where": "15:33-35", "why": "A WEB verse marker carrying only a footnote sits between 15:33 and 15:35; it is not a verse of the book and no seam may be keyed to it."},
 {"where": "16:1-10", "why": "The summary notice (16:5) falls inside continuous travel; the first-person narration begins at 16:10, a feature of the narration and not a boundary by itself."},
 {"where": "17:22-34", "why": "The Areopagus speech ends when the hearers react to 'the resurrection of the dead' (17:32); whether the speech was finished is the text's own open question."},
 {"where": "18:18-19:1", "why": "18:23 opens a journey, 18:24-28 interrupts with Apollos, 19:1 returns to Paul with a time link to Apollos; the turn may be 18:23, 18:24 or 19:1."},
 {"where": "19:21-22", "why": "Paul's resolve looks back ('after these things had ended') and forward ('I must also see Rome'), and 19:23 returns to Ephesus 'about that time': a hinge that may close the Ephesus section or open the last movement."},
 {"where": "19:35-41", "why": "The town clerk's speech ends at 19:40 and the narrator's close follows as 19:41; SBLGNT prints those closing words inside its preceding verse, so no boundary may fall between 19:40 and 19:41."},
 {"where": "20:18-38", "why": "The Miletus speech begins inside 20:18 after a frame, has internal turns at 20:22, 20:25 and 20:32, and ends with a quoted saying of the Lord Jesus (20:35)."},
 {"where": "21:15-17", "why": "Arrival at Jerusalem is told twice (21:15 going up, 21:17 arrival): the turn into the Jerusalem section is 21:15 or 21:17."},
 {"where": "21:37-22:2", "why": "Paul's exchange with the commander, the frame ('he spoke to them in the Hebrew language', 21:40) and the speech onset (22:1) cross a chapter division; the narrator's aside at 22:2 interrupts the speech and 22:3 resumes it; the speech ends by interruption at 22:22."},
 {"where": "22:30-23:11", "why": "The hearing's frame (22:30) and its first words (23:1) are split by a chapter division; the night appearance (23:11) may close the hearing or open what follows."},
 {"where": "23:25-30", "why": "The letter is introduced at 23:25 and ends at 23:30; RP closes it with a farewell word, SBLGNT prints none, so the closing signal is witness-dependent though the extent is not."},
 {"where": "24:2-9", "why": "Tertullus's speech begins inside 24:2 and ends at 24:8; inside it lie the numbering zone (24:7 printed only in RP; 24:6 and 24:8 shorter in SBLGNT); the end at 24:8 and the reaction at 24:9 are common to all witnesses."},
 {"where": "24:10-21", "why": "Paul's defence begins inside 24:10 after a frame and ends with his own cry quoted (24:21)."},
 {"where": "24:27-25:1", "why": "24:27 closes Felix's two years and introduces Festus: the hinge verse may close or open."},
 {"where": "25:23-26:32", "why": "Festus's presentation (25:24-27), the permission and gesture (26:1), the speech (26:2-23), Festus's interruption and the dialogue (26:24-29) and the verdict (26:30-32): one audience scene or several units."},
 {"where": "27:1-44", "why": "The voyage has many time notices (27:9, 27:14, 27:20, 27:27, 27:33, 27:39) and three short speeches by Paul (27:10, 27:21-26, 27:33-34); grain is a writer's choice."},
 {"where": "28:25-31", "why": "Paul's final word with the Isaiah quotation (28:26-27) ends at 28:28; RP and WEB then print the departure verse 28:29, which SBLGNT does not, so a unit ending there ends at 28:28 in SBLGNT; whether 28:30-31 is its own unit or closes the Rome section is open."},
]

meta = {
 "lane": "acts_strategy_check_c2_a1", "execution": "acts_strategy_check_c2_a1#e1", "model": "claude-opus-5-5 (OW-25 grader_fallback)",
 "method": "Stage A, text first: every verse of the book read through c2_read.py as WEB text and RP incipit with RP pilcrow positions; hard places sliced in full in RP, SBLGNT and WEB; candidate, plan, hardness file and readiness record not opened.",
 "face": "Every reference is on the WEB face (WEB = RP at offset zero); no dual is written.",
 "evidence_rules": "Seams rest on narrative transitions, change of place, time or cast, speech frames and reactions, address forms, summary and growth notices, inclusio. RP pilcrows are noted only as single-witness edition evidence; SBLGNT signs and 'we' narration are not used as boundary evidence; WEB paragraphing, chapter and verse divisions, footnote sites, capitalization and punctuation are not used.",
 "measured_witness_shifts": "c2_boundary_shift.py: three places where RP and SBLGNT put the same words on different sides of a verse boundary (2:10-11, inside a list; 2:47-3:1; 5:39-40), plus 19:41, which SBLGNT prints inside its preceding verse.",
 "seam_count": len(S), "by_level": {}, "by_confidence": {},
}
for s in seams:
    meta["by_level"][s["level"]] = meta["by_level"].get(s["level"], 0) + 1
    meta["by_confidence"][s["confidence"]] = meta["by_confidence"].get(s["confidence"], 0) + 1
doc = {"seams": seams, "macro_shapes": macro, "hard_places": hard, "meta": meta}
p = OUT + r"\c2_independent_reading.json"
data = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
with open(p, "wb") as f:
    f.write(data)
h = hashlib.sha256(data).hexdigest()
fm = """# Lane C2 final message (acts_strategy_check_c2_a1#e1) - STAGE A COMPLETE, Stage B not started
- c2_independent_reading.json sha256 (recorded before Stage B): %s
- verdict: (pending Stage B)
- DEFECT count by kind: (pending Stage B)
- strategy_check_c2.json sha256: (pending)
- pinned digests: all 16 match (c2_digest_check.json)
- E-19: I ran no listing and no glob.
""" % h
with open(OUT + r"\final_message.md", "w", encoding="utf-8", newline="\n") as f:
    f.write(fm)
with open(OUT + r"\c2_stageA_progress.jsonl", "a", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps({"execution": "acts_strategy_check_c2_a1#e1", "unit": "stageA_complete", "file": "c2_independent_reading.json",
                        "sha256": h, "next_cursor": "stageB_open_candidate"}) + "\n")
print("seams", len(S), meta["by_level"], meta["by_confidence"], "hard", len(hard), "sha256", h)
for s in seams[:2] + seams[-1:]:
    print(json.dumps(s, ensure_ascii=False)[:400])
