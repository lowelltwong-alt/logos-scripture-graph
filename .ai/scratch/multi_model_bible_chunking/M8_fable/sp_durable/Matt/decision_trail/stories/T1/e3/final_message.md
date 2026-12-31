```json
{"attempt_id": "matt_trail_T1_a1", "decisions": 71, "written": 71, "missing": [],
 "files": {"s1.json": "9e1b74516e6502fc5f81bffe29091f95f86f5cf5b577fc1056fc945f6afc574f", "s2.json": "aa126788c5341ef36df4ea2fc741fc2bd5e0f03218ea3918896896b959b66955", "s3.json": "6a4be69f9ac83fdf3a7f0c5f18cdd093f1fee63ca2dc582c93905a06a3ab0c19", "s4.json": "9d58c3ecc04a1813b57583ad18ac89dc9390f6ba59a631db28b15693653f3b4b", "s5.json": "26baa08bbc3a6e0534250744374371c78b4c1da75da694f57b285045aaeced92", "s6.json": "109530856c7543a21e571ad2f62de8dae94aa8798cdcbb403daee184c999751f", "s7.json": "35f05982d457e57afd39b2bb796881688dbb3072581e1f0869782109af20a5f6"},
 "form_check": "GREEN",
 "sentences_listed_and_left": 133,
 "points": {"followed": 0, "in part": 0, "not followed": 0},
 "points_sha256": "ca3d163bab055381827226140568f3bef7eaac187cebd76878e0b63e9e442356",
 "changed": {"decisions": 65, "fields": 98},
 "changed_sha256": "8d620832ec1459a7f07f913dbf16d1be83aa78fbe5f87fc697ca94c4e2198b24",
 "facts_that_seem_wrong_or_unclear": [
  {"decision": "006, 021, 043, 054, 069, 076", "what": "The check flags 'no confirm reader is named in the facts' on kept story sentences that cite C1 (confirm-reader marks such as no start at 2:9 or a close start at 5:14). This packet withholds C1 for decisions without points, so I could not check those sentences. I kept them unchanged, as the brief requires when nothing contradicts them."},
  {"decision": "017", "what": "Q item W0-F2 ('C1's exception for 4:17 and 16:21 can never be reached, since both open plan parents; and the lane's readings of the ASSUMED arm') is internal and hard to read. The story keeps its earlier wording: an exception in the writers' own rules for 4:17 cannot be reached."},
  {"decision": "040", "what": "F3's question on whether the narrator's frame is treated alike was in effect met when the 7:27/7:28 split was made, but no Q0 marks it settled. The story says exactly that and leaves it open."},
  {"decision": "all", "what": "On the full run, check_stories.py reports 'LISTED for reading: 133' but prints only the first 80 items, which stop at 046. I read the rest by running the check on s5-s7 alone. That run printed 56 items, all of which I read and left."},
  {"decision": "all", "what": "No decision in the facts file carries points (0 point markers found), so points.json is {}."}
 ],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "a summary of results, not independent proof"}
```
