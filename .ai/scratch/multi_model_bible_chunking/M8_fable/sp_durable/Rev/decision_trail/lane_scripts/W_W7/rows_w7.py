# row specs for W7; executed inside gen_w7.py (helpers R, S, G, PT, add in scope)

def r01():
    return dict(a=(14,1), b=(14,5), parent=PT["P24"], ut="vision_report", conf="medium",
        lit="vision report: a company with the Lamb on the mount, with an interior hearing",
        sig=["VISION and KAI_IDOU at 14:1", "AUDITION at 14:2", "RP pilcrow at 14:6", "seam 13:18/14:1 grade B", "SBLGNT signs at 14:1, 14:3, 14:4, 14:5"],
        rat=[f"The row opens at 14:1 with {R(14,1,0,4)}, where rev_device_inventory.json records VISION and KAI_IDOU, and a new figure enters with {R(14,1,4,7)} (EXTRACTED).",
             "The verse before ends the cipher of the beast with a call for insight, so the prior unit closes at 13:18 (INFERRED).",
             f"The company counted at 14:1 as {R(14,1,15,19)} is named again at 14:3 as {R(14,3,24,28)}, as Rev_rp.txt reads (EXTRACTED).",
             f"At 14:4 the demonstrative {R(14,4,0,2)} keeps the same company in view, so 14:1-14:5 describe one group (INFERRED).",
             f"The row closes at 14:5 on the causal clause {R(14,5,8,11)}, which ends the description (INFERRED).",
             f"At 14:6 {R(14,6,0,2)} brings another angel, and rev_device_inventory.json records VISION there (EXTRACTED)."],
        rej=[f"The rival cuts at 14:1/14:2, leaving 14:1 as a one-verse vision and starting a new row with the hearing {R(14,2,0,2)} (INFERRED).",
             "It falls because the count at 14:3 ties the sound back to the company of 14:1, and book_strategy_Rev.md does not list 14:1 among its one-verse candidates (EXTRACTED).",
             "A second rival cuts at 14:3/14:4, where the demonstrative clauses begin, and it falls because those clauses describe the company already counted (INFERRED)."],
        dev=[f"14:2 carries AUDITION with {R(14,2,0,3)}, a hearing inside the vision rather than a new scene (INFERRED)."],
        refs=[f"rp:Rev.14.1 [WARRANT-onset:near] {G(14,1,0,4)} heads the verse, a VISION and KAI_IDOU site in rev_device_inventory.json (EXTRACTED)",
              "rp:Rev.13.18 [WARRANT-onset:far] the cipher saying ends the beast material before the new vision (INFERRED)",
              f"rp:Rev.14.5 [WARRANT-close:near] {G(14,5,8,11)} ends the description in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.6 [WARRANT-close:far] {G(14,6,0,2)} heads a new vision in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.2 [DISCLOSURE-device] AUDITION {G(14,2,0,3)} in Rev_rp.txt (EXTRACTED)"])
add(r01)

def r02():
    return dict(a=(14,6), b=(14,13), parent=PT["P25"], ut="vision_report", conf="medium_low",
        lit="vision report: three proclaiming angels and a heavenly voice with the Spirit's reply",
        sig=["VISION and NATIONS_LIST at 14:6", "ordinal chain at 14:8 and 14:9", "AUDITION, BEATITUDE and GRAPSON at 14:13", "RP pilcrows at 14:6, 14:8, 14:9, 14:13 and 14:14", "seam 14:5/14:6 grade B", "seam 14:13/14:14 grade B"],
        rat=[f"The row opens at 14:6 with {R(14,6,0,4)}, a VISION site that rev_device_inventory.json records with NATIONS_LIST (EXTRACTED).",
             f"Three angels follow in a chain, since {R(14,8,0,5)} and {R(14,9,0,6)} tie the later messengers to the earlier by ordinal and verb, as Rev_rp.txt reads (EXTRACTED).",
             f"At 14:12 the saying {R(14,12,0,6)} turns from the warning to the saints and stands on the closing side (INFERRED).",
             f"The repose promised at 14:13, {R(14,13,21,23)}, answers {R(14,11,10,14)} at 14:11, so the heavenly voice belongs with the third angel's warning (INFERRED).",
             f"The row closes at 14:13 on the Spirit's reply {R(14,13,17,21)} (INFERRED).",
             f"At 14:14 {R(14,14,0,4)} heads a new vision of a seated figure, and rev_device_inventory.json records VISION with KAI_IDOU there (EXTRACTED).",
             "Where the third angel's speech ends, at 14:11 or at 14:12, stays open, and the row holds both verses either way (INFERRED)."],
        rej=[f"The rival gives 14:13 a row of its own, opened by the hearing {R(14,13,0,2)} and the command {R(14,13,7,8)} (INFERRED).",
             "RP also prints a pilcrow at 14:13, which supports that rival, per pmarks_Rev.json (EXTRACTED).",
             "It falls because the repose wording ties 14:13 back to 14:11, and the parent P25 in strategy_plan_Rev.json ends at 14:13 (EXTRACTED).",
             "A second rival cuts at 14:12/14:13, setting the saints' saying apart as a close, and it falls with the same repose link (INFERRED)."],
        dev=[f"At 14:13 the BEATITUDE {R(14,13,8,11)} and GRAPSON follow the AUDITION formula, and here the beatitude is closing-side, starting no row (INFERRED).",
             f"Rev_sbl.txt reads {S(14,13,22,23)} at 14:13 for the RP verb of repose (EXTRACTED)."],
        refs=[f"rp:Rev.14.6 [WARRANT-onset:near] {G(14,6,0,4)} heads the verse, VISION in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.14.5 [WARRANT-onset:far] {G(14,5,8,11)} ends the prior description in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.13 [WARRANT-close:near] {G(14,13,8,11)} and {G(14,13,17,21)} end the heavenly exchange in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.14 [WARRANT-close:far] {G(14,14,0,2)} heads a new vision in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.8 [DISCLOSURE-device] ordinal chain {G(14,8,0,5)} in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.11 [DISCLOSURE-note] {G(14,11,10,14)} is the lack of repose that 14:13 answers, per Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.13 [DISCLOSURE-device] AUDITION {G(14,13,0,2)} with BEATITUDE and GRAPSON in Rev_rp.txt (EXTRACTED)",
              f"sbl:Rev.14.13 [DISCLOSURE-note] {G(14,13,22,23,'sbl')} is the SBLGNT verb of repose in Rev_sbl.txt (EXTRACTED)"])
add(r02)

def r03():
    return dict(a=(14,14), b=(14,16), parent=PT["P26"], ut="vision_report", conf="medium",
        lit="vision report: the reaping by the figure on the cloud",
        sig=["VISION and KAI_IDOU at 14:14", "command and execution at 14:15 and 14:16", "RP pilcrows at 14:14 and 14:17", "seam 14:13/14:14 grade B"],
        rat=[f"The row opens at 14:14 with {R(14,14,0,4)}, VISION with KAI_IDOU in rev_device_inventory.json, and a seated figure {R(14,14,10,14)} (EXTRACTED).",
             f"An angel from the sanctuary calls {R(14,15,16,22)} at 14:15, and at 14:16 {R(14,16,0,2)} with {R(14,16,13,17)} carries the command out, as Rev_rp.txt reads (EXTRACTED).",
             "Command and execution end together at 14:16, which closes the reaping by the seated figure (INFERRED).",
             f"At 14:17 {R(14,17,0,4)} brings a further agent with a sickle of his own (INFERRED)."],
        rej=[f"The rival holds 14:14-14:20 as one row for both reapings in P26, since each half has a sickle, a command and an execution verb, {R(14,16,0,2)} and {R(14,19,0,2)} (INFERRED).",
             "It falls because 14:17 brings a new agent with a new command and a vintage in place of grain, so the two panels read as two units (INFERRED)."],
        dev=["14:15 carries a loud command from the sanctuary and no family formula of rev_device_inventory.json (EXTRACTED)."],
        refs=[f"rp:Rev.14.14 [WARRANT-onset:near] {G(14,14,0,4)} heads the verse, VISION and KAI_IDOU in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.14.13 [WARRANT-onset:far] {G(14,13,17,21)} ends the prior exchange in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.16 [WARRANT-close:near] {G(14,16,13,17)} completes the command in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.17 [WARRANT-close:far] {G(14,17,0,4)} brings a new agent in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.15 [DISCLOSURE-note] {G(14,15,16,22)} is the command in Rev_rp.txt (EXTRACTED)",
              "web:Rev.14.17-Rev.14.20 [DISCLOSURE-note] the vintage panel that the rival would join, in Rev_web_clean.txt (EXTRACTED)"])
add(r03)

def r04():
    return dict(a=(14,17), b=(14,20), parent=PT["P26"], ut="vision_report", conf="medium",
        lit="vision report: the vintage and the winepress",
        sig=["new agent at 14:17", "command at 14:18", "execution at 14:19", "RP pilcrow at 14:17", "seam 14:20/15:1 grade C"],
        rat=[f"The row opens at 14:17 with {R(14,17,0,6)} and a second sharp sickle, {R(14,17,11,15)}, a new agent after the reaping of 14:16 (INFERRED).",
             f"At 14:18 another angel, {R(14,18,0,6)}, calls {R(14,18,23,31)}, and at 14:19 {R(14,19,0,2)} with {R(14,19,20,25)} carries it out, as Rev_rp.txt reads (EXTRACTED).",
             f"The row closes at 14:20 with {R(14,20,8,13)} and the measure {R(14,20,18,22)}, the end of the vintage (INFERRED).",
             f"At 15:1 {R(15,1,0,4)} turns to a new scene in heaven, and rev_device_inventory.json records VISION there (EXTRACTED)."],
        rej=["The rival holds 14:14-14:20 as one row for both reapings, and it falls because 14:17 brings a new agent and a new command (INFERRED).",
             "A second rival carries the row on into 15:1, reading the plagues as the outcome of the winepress, and it falls because 15:1 opens with a vision formula and a new subject at a parent seam (INFERRED)."],
        dev=["14:17 carries no family formula in rev_device_inventory.json, so its onset rests on the new agent and the narrative verb (EXTRACTED)."],
        refs=[f"rp:Rev.14.17 [WARRANT-onset:near] {G(14,17,0,6)} brings a new agent in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.16 [WARRANT-onset:far] {G(14,16,13,17)} completes the prior command in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.20 [WARRANT-close:near] {G(14,20,18,22)} ends the vintage in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.15.1 [WARRANT-close:far] {G(15,1,0,4)} heads a new vision in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.14.18 [DISCLOSURE-note] {G(14,18,23,31)} is the second command in Rev_rp.txt (EXTRACTED)",
              "web:Rev.14.14-Rev.14.16 [DISCLOSURE-note] the reaping panel that the rival would join, in Rev_web_clean.txt (EXTRACTED)"])
add(r04)

def r05():
    return dict(a=(15,1), b=(15,1), parent=PT["P27"], ut="vision_report", conf="medium_low",
        lit="vision heading: the sign of seven angels with the final plagues",
        sig=["VISION at 15:1", "sign series member at 15:1", "RP pilcrow at 15:2", "seam 14:20/15:1 grade C", "completion verb shared with 15:8"],
        rat=[f"The row is 15:1 alone, opened by {R(15,1,0,7)}, which rev_device_inventory.json records as VISION (EXTRACTED).",
             f"The series register in book_strategy_Rev.md holds 15:1 in the sign series, named here by {R(15,1,2,4)} with no ordinal (EXTRACTED).",
             f"The verse states its whole subject at once, {R(15,1,10,17)}, and {R(15,1,17,24)} gives the reason (INFERRED).",
             f"The completion verb returns at 15:8 in {R(15,8,22,27)}, which frames the parent from this heading, as Rev_rp.txt reads (EXTRACTED).",
             "book_strategy_Rev.md names 15:1 among its one-verse candidates (EXTRACTED).",
             f"At 15:2 a further {R(15,2,0,2)} turns to the glassy sea and the victors (INFERRED)."],
        rej=[f"The rival joins 15:1 to 15:2-15:4 as one vision run, since both verses open with {R(15,2,0,2)} and there is no RP pilcrow at 15:1, per Rev_rp.txt (EXTRACTED).",
             "It falls because 15:1 states the plague subject that 15:5-15:8 take up, while 15:2-15:4 turn to the victors and their ode (INFERRED).",
             "A second rival reads 15:1 as the heading of the bowl chapter, and the parent seam after 15:8 in strategy_plan_Rev.json keeps that reading inside P27 (EXTRACTED)."],
        dev=["Which way 15:1 faces is a question for review, and the row argues both faces without deciding it (INFERRED)."],
        refs=[f"rp:Rev.15.1 [WARRANT-onset:near] {G(15,1,0,7)} heads the verse, VISION in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.14.20 [WARRANT-onset:far] {G(14,20,18,22)} ends the vintage in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.15.1 [WARRANT-close:near] {G(15,1,17,24)} completes the heading in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.15.2 [WARRANT-close:far] {G(15,2,0,5)} heads a further vision in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.15.8 [DISCLOSURE-note] {G(15,8,22,27)} takes up the completion verb, per Rev_rp.txt (EXTRACTED)",
              "web:Rev.15.2-Rev.15.8 [DISCLOSURE-note] the rest of P27 that the rivals would join, in Rev_web_clean.txt (EXTRACTED)"])
add(r05)

def r06():
    return dict(a=(15,2), b=(15,4), parent=PT["P27"], ut="vision_report", conf="medium_low",
        lit="vision report with an embedded hymn of the victors",
        sig=["VISION at 15:2", "speech verb at 15:3", "PANTOKRATOR_TITLE at 15:3", "RP pilcrows at 15:2 and 15:5", "reading at 15:3 disclosed"],
        rat=[f"The row opens at 15:2 with {R(15,2,0,7)}, VISION in rev_device_inventory.json, and the victors {R(15,2,8,13)} (EXTRACTED).",
             f"The ode starts at 15:3 with {R(15,3,1,5)} and the speech verb {R(15,3,14,15)}, and it runs to {R(15,4,23,28)} at 15:4, as Rev_rp.txt reads (EXTRACTED).",
             f"The hymn ends at 15:4, because at 15:5 the narrator's verb {R(15,5,3,4)} resumes the narrative (INFERRED).",
             f"At 15:3 RP reads {R(15,3,32,36)} and SBLGNT reads {S(15,3,32,36)}, and the WEB has \u201cKing of the nations\u201d (web:Rev.15.3) with RP, per Rev_rp.txt, Rev_sbl.txt and Rev_web_clean.txt (EXTRACTED).",
             "The row is typed as a vision report, since 15:2 carries no speech verb to head a hymn row (INFERRED)."],
        rej=[f"The rival lets 15:2-15:4 face back and joins them to 15:1 under one vision, since both verses begin with {R(15,2,0,2)} (INFERRED).",
             "It falls because 15:2 brings new figures and the ode, while 15:1 states the plague subject (INFERRED).",
             "A further rival gives 15:3-15:4 a hymn row of its own, and it falls because the hymn stays with its introduction at 15:2 (INFERRED)."],
        dev=[f"At 15:3 the PANTOKRATOR_TITLE {R(15,3,21,26)} stands inside the ode and is no boundary signal (INFERRED)."],
        refs=[f"rp:Rev.15.2 [WARRANT-onset:near] {G(15,2,0,7)} heads the verse, VISION in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.15.1 [WARRANT-onset:far] {G(15,1,17,24)} completes the heading in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.15.4 [WARRANT-close:near] {G(15,4,23,28)} ends the ode in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.15.5 [WARRANT-close:far] {G(15,5,0,4)} heads a new vision in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.15.3 [DISCLOSURE-device] PANTOKRATOR_TITLE {G(15,3,21,26)} in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.15.3 [DISCLOSURE-note] RP reads {G(15,3,32,36)} in Rev_rp.txt (EXTRACTED)",
              f"sbl:Rev.15.3 [DISCLOSURE-note] SBLGNT reads {G(15,3,32,36,'sbl')} in Rev_sbl.txt (EXTRACTED)"])
add(r06)

def r07():
    return dict(a=(15,5), b=(15,8), parent=PT["P27"], ut="vision_report", conf="medium_low",
        lit="vision report: the sanctuary opened and the seven angels equipped",
        sig=["VISION_META_TAUTA at 15:5", "DOXOLOGY formula inside 15:7", "RP pilcrow at 15:5", "seam 15:8/16:1 grade C"],
        rat=[f"The row opens at 15:5 with {R(15,5,0,4)}, VISION_META_TAUTA in rev_device_inventory.json, and the opened sanctuary {R(15,5,5,12)} (EXTRACTED).",
             f"The seven come out at 15:6 as {R(15,6,2,10)}, receive {R(15,7,10,13)} at 15:7, and at 15:8 entry is barred {R(15,8,22,30)} (INFERRED).",
             f"The completion verb {R(15,8,23,24)} at 15:8 echoes {R(15,1,20,21)} at 15:1, as Rev_rp.txt reads (EXTRACTED).",
             "The row ends at 15:8 with the sanctuary closed, and P27 ends there in strategy_plan_Rev.json (EXTRACTED).",
             f"At 16:1 {R(16,1,0,2)} brings a voice and a command, AUDITION in rev_device_inventory.json (EXTRACTED)."],
        rej=[f"The rival places no seam at 15:8/16:1 and runs the sanctuary scene into the command, since 16:1 names the same source, {R(16,1,4,7)} (INFERRED).",
             "It falls at the parent seam before 16:1 in strategy_plan_Rev.json, and the C grade keeps the question open for review (EXTRACTED)."],
        dev=[f"At 15:7 the DOXOLOGY formula {R(15,7,20,25)} stands inside a phrase about the living God, so it closes nothing here (INFERRED)."],
        refs=[f"rp:Rev.15.5 [WARRANT-onset:near] {G(15,5,0,4)} heads the verse, VISION_META_TAUTA in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.15.4 [WARRANT-onset:far] {G(15,4,23,28)} ends the ode in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.15.8 [WARRANT-close:near] {G(15,8,22,30)} ends the scene in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.1 [WARRANT-close:far] {G(16,1,0,2)} heads a hearing in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.15.7 [DISCLOSURE-device] DOXOLOGY {G(15,7,20,25)} inside a genitive phrase in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.15.1 [DISCLOSURE-note] {G(15,1,20,21)} is the heading's completion verb in Rev_rp.txt (EXTRACTED)"])
add(r07)

def r08():
    return dict(a=(16,1), b=(16,1), parent=PT["P28"], ut="audition", conf="medium_low",
        lit="audition: the charge to the seven bowl angels",
        sig=["AUDITION at 16:1", "address to the seven at 16:1", "RP pilcrow at 16:2", "seam 15:8/16:1 grade C"],
        rat=[f"The row is 16:1 alone, opened by {R(16,1,0,7)}, AUDITION in rev_device_inventory.json (EXTRACTED).",
             f"The voice addresses the seven together, {R(16,1,7,11)}, and charges them {R(16,1,11,17)}, so the verse governs the series rather than one member (INFERRED).",
             "Opening face: a new speech act from the sanctuary follows the closed sanctuary of 15:8 (INFERRED).",
             f"Closing face: at 16:2 {R(16,2,0,4)} begins the executions with an ordinal (INFERRED).",
             "This one-verse row lies outside the candidates that book_strategy_Rev.md names, and both faces are argued here (EXTRACTED)."],
        rej=["The rival joins 16:1 to 16:2 so that the charge and bowl one stand together (INFERRED).",
             "It falls because 16:1 addresses seven agents and 16:2 is one member, and the series register in book_strategy_Rev.md counts 16:2 by itself (EXTRACTED).",
             "Joining 16:1 back to 15:5-15:8 would cross the parent seam before 16:1 in strategy_plan_Rev.json (EXTRACTED)."],
        dev=[],
        refs=[f"rp:Rev.16.1 [WARRANT-onset:near] {G(16,1,0,7)} heads the verse, AUDITION in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.15.8 [WARRANT-onset:far] {G(15,8,22,30)} ends the sanctuary scene in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.1 [WARRANT-close:near] {G(16,1,11,17)} is the charge that ends the verse in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.2 [WARRANT-close:far] {G(16,2,0,4)} begins the executions in Rev_rp.txt (EXTRACTED)"])
add(r08)

def r09():
    return dict(a=(16,2), b=(16,2), parent=PT["P28"], ut="septet_member", conf="medium",
        lit="septet member: bowl one on the land",
        sig=["BOWL at 16:2", "ordinal at 16:2", "RP pilcrows at 16:2 and 16:3"],
        rat=[f"16:2 opens with {R(16,2,0,4)} and the BOWL formula {R(16,2,5,9)}, as rev_device_inventory.json records (EXTRACTED).",
             f"The effect {R(16,2,13,18)} falls on those who bear the beast's brand, and the verse is complete in itself (INFERRED).",
             f"At 16:3 {R(16,3,4,10)} brings bowl two (INFERRED).",
             "book_strategy_Rev.md names 16:2 among its one-verse candidates (EXTRACTED)."],
        rej=[f"The rival joins 16:2 to the charge {R(16,1,11,12)} at 16:1 (INFERRED).",
             "It falls because bowl one has its own ordinal and formula, while 16:1 addresses the seven (INFERRED)."],
        dev=[f"The ordinal {R(16,2,2,4)} gives bowl one its place in the numbered series, per Rev_rp.txt (EXTRACTED)."],
        refs=[f"rp:Rev.16.2 [WARRANT-onset:near] {G(16,2,5,9)} is BOWL in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.16.1 [WARRANT-onset:far] {G(16,1,11,12)} is the charge before the series in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.2 [WARRANT-close:near] {G(16,2,13,18)} completes bowl one in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.3 [WARRANT-close:far] {G(16,3,4,10)} is bowl two in Rev_rp.txt (EXTRACTED)"])
add(r09)

def r10():
    return dict(a=(16,3), b=(16,3), parent=PT["P28"], ut="septet_member", conf="medium",
        lit="septet member: bowl two on the sea",
        sig=["BOWL at 16:3", "ordinal at 16:3", "RP pilcrows at 16:3 and 16:4"],
        rat=[f"16:3 opens with {R(16,3,0,7)}, the BOWL formula with its ordinal in rev_device_inventory.json (EXTRACTED).",
             f"The sea becomes {R(16,3,12,16)}, and the verse ends with the death of sea life (INFERRED).",
             f"At 16:4 {R(16,4,0,3)} brings bowl three (INFERRED).",
             "Bowl two stands alone as one of the one-verse candidates in book_strategy_Rev.md (EXTRACTED)."],
        rej=[f"The rival pairs 16:3 with 16:4, since both turn water to blood with {R(16,3,11,14)} and {R(16,4,16,19)} (INFERRED).",
             "It falls because the ordinal and the BOWL formula at 16:4 start a new member, per rev_device_inventory.json (EXTRACTED)."],
        dev=[],
        refs=[f"rp:Rev.16.3 [WARRANT-onset:near] {G(16,3,0,7)} is BOWL with ordinal in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.16.2 [WARRANT-onset:far] {G(16,2,27,33)} ends bowl one in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.3 [WARRANT-close:near] {G(16,3,12,16)} is the effect of bowl two in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.4 [WARRANT-close:far] {G(16,4,0,3)} brings bowl three in Rev_rp.txt (EXTRACTED)"])
add(r10)

def r11():
    return dict(a=(16,4), b=(16,7), parent=PT["P28"], ut="septet_member", conf="medium",
        lit="septet member: bowl three with the hymn of the waters' angel and the altar's reply",
        sig=["BOWL at 16:4", "AUDITION at 16:5 and 16:7", "PANTOKRATOR_TITLE at 16:7", "RP pilcrows at 16:4 and 16:8", "WEB departure at 16:4"],
        rat=[f"The row opens at 16:4 with {R(16,4,0,7)}, BOWL with its ordinal in rev_device_inventory.json (EXTRACTED).",
             f"Two hearings follow, {R(16,5,0,7)} at 16:5 and {R(16,7,0,5)} at 16:7, AUDITION both times in rev_device_inventory.json (EXTRACTED).",
             f"The angel's words {R(16,5,16,19)} and {R(16,6,7,11)} answer the blood of 16:4, so the hymn belongs to bowl three (INFERRED).",
             f"The altar's reply {R(16,7,5,11)} ends the exchange at 16:7, and at 16:8 the narrative resumes with a new ordinal (INFERRED)."],
        rej=[f"The rival parts 16:4 from 16:5-16:7 and gives the hymn its own row, headed by the speech form {R(16,5,6,7)} (INFERRED).",
             "It falls because the hymn names the judgement of 16:4 as its theme and so cannot stand apart from it (INFERRED)."],
        dev=["pmarks_Rev.json lists 16:5 among the SBLGNT sign verses but not among the RP and SBLGNT differences (EXTRACTED)."],
        refs=[f"rp:Rev.16.4 [WARRANT-onset:near] {G(16,4,0,7)} is BOWL with ordinal in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.16.3 [WARRANT-onset:far] {G(16,3,12,16)} ends bowl two in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.7 [WARRANT-close:near] {G(16,7,5,11)} ends the exchange in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.8 [WARRANT-close:far] {G(16,8,0,3)} brings bowl four in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.5 [DISCLOSURE-device] AUDITION {G(16,5,0,7)} in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.7 [DISCLOSURE-device] AUDITION and PANTOKRATOR_TITLE {G(16,7,0,11)} in Rev_rp.txt (EXTRACTED)"])
add(r11)

def r12():
    return dict(a=(16,8), b=(16,9), parent=PT["P28"], ut="septet_member", conf="medium",
        lit="septet member: bowl four on the sun, with the refusal to repent",
        sig=["BOWL and KAI_EDOTHE at 16:8", "refusal refrain at 16:9", "RP pilcrows at 16:8 and 16:10"],
        rat=[f"The row opens at 16:8 with {R(16,8,0,8)}, which rev_device_inventory.json records as BOWL, with KAI_EDOTHE in {R(16,8,11,14)} (EXTRACTED).",
             f"It closes at 16:9 on the refusal {R(16,9,21,27)}, as Rev_rp.txt reads (EXTRACTED).",
             f"At 16:10 {R(16,10,0,3)} brings bowl five (INFERRED)."],
        rej=[f"The rival groups 16:8-16:11, since {R(16,9,6,8)} and the refusal recur at 16:9 and again at 16:11 (INFERRED).",
             "It falls because bowl five has its own ordinal and formula at 16:10, per rev_device_inventory.json (EXTRACTED)."],
        dev=[],
        refs=[f"rp:Rev.16.8 [WARRANT-onset:near] {G(16,8,0,8)} is BOWL in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.16.7 [WARRANT-onset:far] {G(16,7,5,11)} ends bowl three's exchange in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.9 [WARRANT-close:near] {G(16,9,21,27)} is the refusal in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.10 [WARRANT-close:far] {G(16,10,0,3)} brings bowl five in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.11 [DISCLOSURE-note] {G(16,11,15,22)} repeats the refusal that the rival would join, per Rev_rp.txt (EXTRACTED)"])
add(r12)

def r13():
    return dict(a=(16,10), b=(16,11), parent=PT["P28"], ut="septet_member", conf="medium",
        lit="septet member: bowl five on the beast's throne, with the refusal to repent",
        sig=["BOWL at 16:10", "refusal refrain at 16:11", "RP pilcrows at 16:10 and 16:12"],
        rat=[f"The row opens at 16:10 with {R(16,10,0,7)}, the BOWL formula of rev_device_inventory.json (EXTRACTED).",
             f"The beast's realm is darkened, {R(16,10,13,18)}, and at 16:11 the row closes on {R(16,11,15,22)}, as Rev_rp.txt reads (EXTRACTED).",
             f"At 16:12 {R(16,12,0,3)} brings bowl six (INFERRED)."],
        rej=[f"The rival groups 16:8-16:11 under the shared refusal, since {R(16,11,1,6)} echoes the blasphemy of 16:9 (INFERRED).",
             "It falls because bowl five opens with its own ordinal and formula, so the refrain links members without merging them (INFERRED)."],
        dev=[f"Bowl five is counted by {R(16,10,1,3)}, and Rev_rp.txt shows the refrain of 16:9 again at 16:11 (EXTRACTED)."],
        refs=[f"rp:Rev.16.10 [WARRANT-onset:near] {G(16,10,0,7)} is BOWL in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.16.9 [WARRANT-onset:far] {G(16,9,21,27)} ends bowl four in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.11 [WARRANT-close:near] {G(16,11,15,22)} ends bowl five in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.12 [WARRANT-close:far] {G(16,12,0,3)} brings bowl six in Rev_rp.txt (EXTRACTED)"])
add(r13)

def r14():
    return dict(a=(16,12), b=(16,16), parent=PT["P28"], ut="septet_member", conf="medium_low", wj=True,
        lit="septet member: bowl six, the unclean spirits, an interjected saying, and the gathering",
        sig=["BOWL at 16:12", "VISION at 16:13", "BEATITUDE at 16:15", "interjected coming saying at 16:15", "gathering verb at 16:14 and 16:16", "RP pilcrows at 16:12 and 16:17"],
        rat=[f"The row opens at 16:12 with {R(16,12,0,7)}, BOWL in rev_device_inventory.json, aimed {R(16,12,7,13)} (EXTRACTED).",
             f"At 16:13 {R(16,13,0,2)} adds what the dried river prepares, and at 16:14 the spirits go out {R(16,14,14,19)} (INFERRED).",
             f"The saying at 16:15 breaks in, and 16:16 resumes the gathering with {R(16,16,0,2)}, so the verb of 16:14 frames the interjection, as Rev_rp.txt reads (EXTRACTED).",
             f"The row closes at 16:16 with the place name {R(16,16,7,10)} (INFERRED).",
             f"At 16:17 {R(16,17,0,3)} brings bowl seven (INFERRED).",
             "16:15 is held inside the row, since a row at 16:15 would part 16:14 from 16:16 (INFERRED)."],
        rej=[f"The rival cuts at 16:12/16:13, where {R(16,13,0,2)} is a VISION site listed in strategy_plan_Rev.json as an onset site (EXTRACTED).",
             "There is no RP pilcrow at 16:13 per pmarks_Rev.json (EXTRACTED).",
             "It falls because the spirits gather the rulers for the war that the dried river makes ready, so 16:13-16:16 completes bowl six (INFERRED)."],
        dev=["Speaker: contested (Jesus or God) (INFERRED).",
             f"Signal: {R(16,15,0,4)}, a coming saying in the speaker's own voice with a thief simile and no speech formula before it (INFERRED).",
             f"The BEATITUDE {R(16,15,4,7)} follows the saying inside 16:15 and starts no row (INFERRED).",
             "The red-letter question was considered at 16:15 because the speaker is contested (INFERRED)."],
        refs=[f"rp:Rev.16.12 [WARRANT-onset:near] {G(16,12,0,7)} is BOWL in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.16.11 [WARRANT-onset:far] {G(16,11,15,22)} ends bowl five in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.16 [WARRANT-close:near] {G(16,16,0,2)} and {G(16,16,7,10)} end the gathering in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.17 [WARRANT-close:far] {G(16,17,0,3)} brings bowl seven in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.13 [DISCLOSURE-device] VISION {G(16,13,0,2)} inside the row in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.15 [DISCLOSURE-device] BEATITUDE {G(16,15,4,7)} after the saying {G(16,15,0,4)} in Rev_rp.txt (EXTRACTED)"])
add(r14)

def r15():
    return dict(a=(16,17), b=(16,21), parent=PT["P28"], ut="septet_member", conf="medium",
        lit="septet member: bowl seven, the cry from the throne, and the cosmic aftermath",
        sig=["BOWL at 16:17", "THEOPHANY_CATALOGUE at 16:18", "DEURO_DEIXO at 17:1", "RP pilcrow at 16:17", "seam 16:21/17:1 grade B"],
        rat=[f"The row opens at 16:17 with {R(16,17,0,7)}, BOWL in rev_device_inventory.json, and the cry {R(16,17,22,24)} (EXTRACTED).",
             f"At 16:18 the THEOPHANY_CATALOGUE {R(16,18,2,7)} follows on the closing side, and 16:19-16:21 give the effects on the city and the earth (INFERRED).",
             f"The row closes at 16:21 on {R(16,21,23,30)} (INFERRED).",
             f"At 17:1 {R(17,1,0,12)} brings one of the bowl angels back, and rev_device_inventory.json records DEURO_DEIXO in {R(17,1,17,20)} (EXTRACTED)."],
        rej=[f"The rival ends bowl seven at 16:17 with {R(16,17,23,24)} and gives 16:18-16:21 a row of its own as the aftermath (INFERRED).",
             "It falls because 16:18 lacks any new speech or vision formula and THEOPHANY_CATALOGUE is evidence for a close, per rev_device_inventory.json (EXTRACTED)."],
        dev=[],
        refs=[f"rp:Rev.16.17 [WARRANT-onset:near] {G(16,17,0,7)} is BOWL in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.16.16 [WARRANT-onset:far] {G(16,16,7,10)} ends bowl six in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.16.21 [WARRANT-close:near] {G(16,21,23,30)} ends the aftermath in Rev_rp.txt (EXTRACTED)",
              f"rp:Rev.17.1 [WARRANT-close:far] {G(17,1,17,20)} is DEURO_DEIXO in rev_device_inventory.json (EXTRACTED)",
              f"rp:Rev.16.18 [DISCLOSURE-device] THEOPHANY_CATALOGUE {G(16,18,2,7)} in Rev_rp.txt (EXTRACTED)"])
add(r15)
