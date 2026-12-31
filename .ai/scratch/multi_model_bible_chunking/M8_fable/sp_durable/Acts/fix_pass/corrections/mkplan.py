"""Writes PLAN.json for apply_findings.py. usage (SP): mkplan.py OUT.json ROUTED_085.jsonl ENTRY.json [ENTRY.json ...]"""
import hashlib, json, sys
from pathlib import Path
import hashlib as _h, os as _o  # the record all findings are applied to is version 547a80cc4373: its saved copy once the corrected record is in force
BASE = next(p for p in ("Acts/disputes.json.pre_547a80cc4373", "Acts/disputes.json") if _o.path.exists(p)); assert _h.sha256(open(BASE, "rb").read()).hexdigest()[:12] == "547a80cc4373", BASE
L = {}
for later, earlier in {"K4-02": "P1-01", "K4-03": "P1-02", "K4-07": "P1-07", "K8-02": "K6-05", "K8-01": "K6-06", "K8-03": "K6-07", "K8-04": "K6-08", "K8-06": "K6-11", "K8-07": "K6-02", "K8-08": "K6-03",
        "K22-05": "K8-09", "K22-02": "K8-10", "K22-06": "K8-13", "K24-05": "K6-24", "K24-06": "K6-28 K6-29", "K27-05": "K4-18", "K27-06": "K4-19", "K27-07": "K4-20", "K28-04": "K4-22", "K28-01": "K4-24", "K28-10": "K4-23",
        "K30-04": "K5-12", "K30-05": "K6-16", "K32-02": "K6-32", "K32-07": "K6-21"}.items():
    for x in earlier.split(): L[x] = {"later": later}
L["P1-05"] = {"why": "K1-03, by another reader of the same passage in the same round, gives the same two points (the text does not clearly favour either reading; the question whether 1:15-26 is one unit or two) and was followed in its own words; both sets of words would say it twice."}
L["K8-12"] = {"later": "K22-03", "why": "K22-03, which K22 wrote on a later reading, adds both readers' doubt at 20:21/20:22 to the same lines and was followed. That neither blind reader drew the breaks at 20:22 and 20:28, and that both were sent on, is told in the story by K8-11, also followed."}
R212 = "The item is listed under this passage by a ruling of the coordinating session (R212, point 2): an item on a verse at an edge stands under both rows of that edge. Its own words say that it is about M8-Acts-142 and 27:8. The two readers' objection to the listing is itself on the end-review list, in the item Acts-LISTING-I142 (R253, point 5)."
L["K5-10"] = {"why": R212}; L["K30-02"] = {"why": R212}
L["K22-07"] = {"why": "K8-15, by another reader of the same passage, names the same rival, a cut at 20:36/20:37, and why it lost, and gives the Fable reader's rival besides; it was followed in its own words. Both sets of words would say it twice."}
L["K4-21"] = {"later": "K28-03"}
L["K6-27"] = {"later": "K24-07", "why": "The sentence is the judge's own and stays as the judge wrote it. K24-07, which K24 wrote on a later reading, adds the correction after it, that neither full reader's first division cut at 22:5/22:6, and was followed."}
already = {"K3-01": ["RS-08", "RF-07"], "K3-04": ["RF-11", "RS-11"], "K3-06": ["RF-12", "RS-10"], "K3-11": ["RF-16"], "K3-12": ["RF-15", "RS-13"], "P1-06": ["RF-02"]}
E = {e["decision_id"]: e for e in json.loads(Path(BASE).read_text(encoding="utf-8"))["entries"]}
old129 = E["M8-Acts-129"]["positions"][2]["evidence"]; assert old129.startswith("unit_type letter covers")
it = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")); assert it["decision_ids"] == ["M8-Acts-084", "M8-Acts-085"]
plan = {"note": "Each finding of the record readers with its answer. A reader's own words are used word for word wherever they fit. The reports stand unchanged beside this file.",
    "ruled": json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))["changes"],
    "new_entries": sys.argv[4:],
    "place": {"K2-03": {"all": 2}, "K2-04": {"all": 2},
        "K17-02": {"op": "position", "who": "the Sonnet reader"}, "K19-04": {"op": "position", "who": "the Fable reader"},
        "K26-05": {"op": "position", "who": "the Sonnet reader", "instead": True, "text": "Its strongest rival: a start at 23:26, which it rejected because 23:25 announces the letter and the orders would be left without it. Its note: " + old129, "how": "in its words for the rival, set before the reader's note, which is unchanged"},
        "K21-07": {"op": "list_add"}, "K4-08": {"op": "list_add"}, "K4-15": {"op": "list_add"},
        "K5-05": {"op": "item", "staged": sys.argv[2], "item": {"item": it["id"], "words": it["what"], "file": "sp_durable/Acts/fable_end_review/" + Path(sys.argv[2]).name, "sha256": hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()}, "how": "the writer's question, word for word from the row, was put on the end-review list and is shown here"},
        "K4-17": {"op": "replace", "old": "No one asked for a change and no judge was needed, but whether", "new": "The case for ending at 24:23 is that the adjournment and custody order close the hearing they answer; it lost because at 24:22 the narrator and the judge take over from the speaker. No one asked for a change and no judge was needed, but whether", "how": "in its words, set before the sentence K27-03 left, which itself says that the question went to the end review"},
        "K4-13": {"op": "append", "text": "Paul answers the temple charge twice with the words found me, at 24:12 and 24:18.", "how": "in its words, with the full stop it left out"},
        "K6-09": {"op": "append", "how": "in its words, added after the sentence K8-05 left, since K8-05 had already taken out the words it named"},
        "K6-31": {"op": "append", "text": "The edge 22:5/22:6, which this reason calls undisputed, is one the judge had cut though neither blind reader drew it on its own.", "by": "a sentence was added at the end by the orchestrator (claude-opus-5-6), mostly in the words of record reader K6 (claude-sonnet-5-6, finding K6-31)", "how": "mostly in its words, as a sentence after the judge's own, which stays as the judge wrote it"}},
    "joins": {"023": [["The back edge was the doubt.", "The Fable reader had"], ["once the men are fetched.", "Both kept the passage"]], "028": [["accepted the changed fields.", "The passage now stands"]], "072": [["rather than setting it off.", "The question went"]],
        "078": [["had also cut at 15:2/15:3.", "The Fable reader kept"]], "113": [["a like parting as one.", "The Fable reader's rival"]], "119": [["one man addresses another.", "For joining at the front"]], "120": [["to the tribune's scene.", "The question also stays"]],
        "121": [["changed fields without a flag.", "In the fix round"]], "137": [["went on to the end review.", "The fix round rewrote"]], "142": [["no judge was needed.", "The fix round rewrote"]], "152": [["so no judge was needed.", "A question was sent"]],
        "153": [["arguing among themselves.", "At 28:30 the measure"], ["notice of 28:30.", "Both readers noted"]]},
    "not_followed": L, "already": {k: {"items": v, "how": "the item stood in the record already when this answer was written; it was added after the version this reader read"} for k, v in already.items()}}
Path(sys.argv[1]).write_text(json.dumps(plan, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(len(L), "not followed")
