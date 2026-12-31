import json
M={
(11,"183","26:48"):"The row says the sign agreed at 26:48 is the plan that 26:50 carries out; the verse gives the command to seize.",
(11,"183","26:50"):"The row says the sign of 26:48 is carried out here, so the plan closes; the verse repeats the seizing verb.",
(11,"177","26:19"):"The row says the request of 26:17 is carried out here; the verse reports the preparation done.",
(11,"178","26:25"):"The row says Judas asks last and is answered, closing the round of questions; the reply stands here.",
(11,"180","26:31"):"The row says Jesus' prediction opens the road exchange; the verse is that prediction.",
(11,"181","26:41"):"The row says a maxim ends the first round of prayer; the verse ends on this saying.",
(11,"185","26:56"):"The row says the disciples' flight closes the arrest narrative; the verse closes on the flight clause.",
(11,"187","26:59"):"The row says the aim of the hearing is stated at its opening; the verse states the search for false witness.",
(11,"187","26:66"):"The row says the vote of the council closes the formal hearing; the verse gives the verdict.",
(11,"189","26:72"):"The row counts denials against the saying of 26:34; the verse carries the second denial.",
(11,"189","26:73"):"The row weighs a rival onset for the third challenge here; the verse opens with a time phrase and new speakers.",
(11,"189","26:75"):"The row says the weeping ends the scene and resolves the count; the verse closes on it.",
(11,"190","27:2"):"The row says the handover to the governor closes 27:1-2; the verse ends on the binding and handing over.",
(11,"192","27:14"):"The row says the exchange closes on the governor's reaction; the verse ends on his wonder.",
(11,"192","27:15"):"The row says the next verse opens background on a custom; this verse begins with the feast custom.",
(11,"193","27:17"):"The row says the offer of a choice is made here; the verse puts the question to the gathered crowd.",
(11,"193","27:20"):"The row says the persuasion of the crowds closes the row; the verse reports it.",
(11,"194","27:23"):"The row says the last cry ends the exchanges; the verse carries the loud cry for crucifixion.",
(11,"195","27:24"):"The row says Pilate's act starts here; the verse opens with his seeing the uproar.",
(12,"199","27:46"):"The row says a loud cry at the ninth hour begins the cry bracket; the verse has it.",
(12,"199","27:50"):"The row says a second loud cry closes the bracket with the death; the verse has both.",
(12,"200","27:54"):"The row says the soldiers' confession closes the signs unit with a spoken response; the verse has it.",
(12,"201","27:61"):"The row says the being-there clause of 27:55 recurs at 27:61; the verse repeats the clause.",
(12,"206","28:15"):"The row says the narrator's aside closes the scene from outside the story's time; the verse ends on it.",
}
for n in (11,12):
    p=f"../R{n:02d}.json"
    d=json.load(open(p,encoding="utf-8"))
    for r in d["rows"]:
        seen=set()
        for c in r["checked"]:
            k=(n,r["decision_id"][-3:],c["ref"])
            if k in M and len(c["claim"])<45 and k not in seen:
                c["claim"]=M[k]; seen.add(k)
    json.dump(d,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
