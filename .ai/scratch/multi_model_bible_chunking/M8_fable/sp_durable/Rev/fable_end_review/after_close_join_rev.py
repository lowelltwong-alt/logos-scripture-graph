#!/usr/bin/env python3
"""Revelation's end-review list after the close (ruling R250): the settings its end packet is built from, and the proof of the join.

The close pinned the list of 298 questions in close/close_params.v1.json. Those settings are part of the closed record and stay as they
are, so the packet builder is given its own small file instead: every value it reads, copied from the closed settings, except the list's
digest and count, which are measured from the joined list.

usage: after_close_join_rev.py --params [--write | --check] [--sp DIR] [--fer DIR]     packet_params.after_close.v1.json
       after_close_join_rev.py --prove [--sp DIR] [--fer DIR]                          exit 0 only if nothing is lost, repeated, changed or added
--fer is the folder that holds the list, the addenda and the packet (default: this script's). To build the packet:
  campaign/gen_fable_end_packet.py --book Rev --params <this folder>/packet_params.after_close.v1.json (--write | --check)"""
import collections, hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
opt = lambda k, d: Path(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
HERE = Path(__file__).resolve().parent; SP = opt("--sp", HERE.parents[1]); FER = opt("--fer", HERE)
sha = lambda b: hashlib.sha256(b).hexdigest(); PARAMS = "packet_params.after_close.v1.json"
OLD, NEW, ADD = "routed_items.v1.jsonl.pre_53ece9587047", "routed_items.v1.jsonl", ("routed_items.addendum_1.jsonl", "routed_items.addendum_2.jsonl")
PINS = {OLD: "53ece9587047bcea31c945449a9c967453788e76402391fea4435894fda24c9f", ADD[0]: "f5e4e5053b7dedda4a7fee71336138e1ee85402d09b5359bbf01510c88df7e49", ADD[1]: "fbfc41f8540125a91e62ee6d663b31fdd0a4536d037ef8f4b6359eb287f1e8e1"}
OLD_PACKET, PACKET = "Rev_fable_end_packet.v1.json.pre_7e3735d4d174", "Rev_fable_end_packet.v1.json"
FEED, FEED_PIN = "Rev/deliverables/atlas_candidate_feed_rows.jsonl", "c3051840a8d2"
KEYS = ("CORPUS", "CORPUS_PIN", "ROUTED_REL", "ROUTED_PIN", "LANDED_REL", "LANDED_PIN", "ROWS", "ROUTED_ITEMS", "HOLD_FIELDS", "SIDECAR", "DECISION_ID_FORM", "PACKET_REL")
lines = lambda b: [l for l in b.split(b"\n") if l]


def params():
    cp = (SP / "Rev/close/close_params.v1.json").read_bytes(); C = json.loads(cp)["constants"]; L = (FER / NEW).read_bytes()
    c = {k: C[k] for k in KEYS}; c.update(ROUTED_PIN=sha(L), ROUTED_ITEMS=len(lines(L)))
    d = {"schema": "m8_close_params.v1", "book": "Rev", "what_this_is": "Not close settings: the values gen_fable_end_packet.py reads, for the packet built again after the close (ruling R250). ROUTED_PIN and ROUTED_ITEMS are measured from the joined list; every other value is copied from the closed settings.",
         "copied_from": {"path": "Rev/close/close_params.v1.json", "sha256": sha(cp)}, "at_the_close": {"ROUTED_PIN": C["ROUTED_PIN"], "ROUTED_ITEMS": C["ROUTED_ITEMS"]}, "constants": c}
    return (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")


def prove():
    bad, say = [], {}
    raw = {n: (FER / n).read_bytes() for n in (OLD, *ADD, NEW)}
    for n, d in PINS.items():
        if sha(raw[n]) != d: bad.append("%s is not the pinned file" % n)
    for n, b in raw.items():
        if b"\r" in b or not b.endswith(b"\n"): bad.append("%s: CR byte or no final line end" % n)
    src = [(l, n) for n in (OLD, *ADD) for l in lines(raw[n])]; want = collections.Counter(l for l, _ in src); got = collections.Counter(lines(raw[NEW]))
    say["rows"] = {**{n: len(lines(raw[n])) for n in (OLD, *ADD)}, "joined": sum(got.values())}
    for what, x in (("missing from the joined list", want - got), ("in the joined list but in no source, or more often than there", got - want)):
        say[what] = sum(x.values()); bad += ["%s: %s" % (what, l[:60].decode("utf-8", "replace")) for l in x]
    twice = [l for l, n in got.items() if n != 1]; say["lines standing more than once"] = len(twice); bad += ["a line stands more than once"] * bool(twice)
    ids = [json.loads(l)["id"] for l in lines(raw[NEW])]; say["different ids"] = len(set(ids)); bad += ["an id stands more than once"] * (len(set(ids)) != len(ids))
    say["order is old list, addendum 1, addendum 2"] = lines(raw[NEW]) == [l for l, _ in src]; bad += [] if say["order is old list, addendum 1, addendum 2"] else ["the order changed"]
    a, b = (json.loads((FER / n).read_bytes()) for n in (OLD_PACKET, PACKET))
    if sha((FER / OLD_PACKET).read_bytes())[:12] != OLD_PACKET[-12:]: bad.append("the kept old packet is not the closed one")
    diff = sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k)); say["packet fields that differ from the closed packet"] = diff
    if set(diff) != {"inputs", "routed_items", "routed_items_count", "routed_item_ids", "routed_items_by_ruling", "routed_items_by_source"}: bad.append("the packet differs elsewhere: %s" % diff)
    if [k for k in a["inputs"].keys() | b["inputs"].keys() if a["inputs"].get(k) != b["inputs"].get(k)] != ["routed_items"] or b["inputs"]["routed_items"]["sha256"] != sha(raw[NEW]): bad.append("the packet's inputs differ in more than the list")
    n = len(lines(raw[OLD])); k = b["routed_items"]
    if k[:n] != a["routed_items"] or [x["item"] for x in k] != [json.loads(l) for l in lines(raw[NEW])] or [x["item_line_sha256"] for x in k] != [sha(l) for l in lines(raw[NEW])] or b["routed_item_ids"] != ids or b["routed_items_count"] != len(ids): bad.append("the packet does not hold the joined list, row for row")
    say["packet questions"] = [a["routed_items_count"], b["routed_items_count"]]; say["packet rows"] = [len(a["rows"]), len(b["rows"])]
    say["new questions without a landed output under their source"] = [x["item"]["id"] for x in k[n:] if isinstance(x["source_landed_outputs"], str)]
    f = sha((SP / FEED).read_bytes())[:12]; say["map-entry feed"] = f; bad += [] if f == FEED_PIN else ["the map-entry feed changed"]
    say["digests"] = {x: sha((FER / x).read_bytes()) for x in (NEW, PACKET, PARAMS)}
    if (FER / PARAMS).read_bytes() != params(): bad.append("the packet settings are not what this script makes")
    say["result"] = "PROVED" if not bad else "FAILED"; say["problems"] = bad[:20]; print(json.dumps(say, ensure_ascii=False, indent=1)); return 1 if bad else 0


if "--prove" in sys.argv: raise SystemExit(prove())
if "--params" in sys.argv:
    b, p = params(), FER / PARAMS
    if "--check" in sys.argv: ok = p.read_bytes() == b; print("MATCH" if ok else "MISMATCH"); raise SystemExit(0 if ok else 1)
    if "--write" in sys.argv:
        with open(p, "xb") as f: f.write(b)
        print(p.name, sha(b)[:12]); raise SystemExit(0)
raise SystemExit(__doc__)
