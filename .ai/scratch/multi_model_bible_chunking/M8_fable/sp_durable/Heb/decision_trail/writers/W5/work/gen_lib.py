# Shared helpers for the W5 row generator. Every Greek string is sliced from the witnesses by token index.
import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
H = SP + r"\Heb"


def load(f):
    d = {}
    for l in open(H + "\\" + f, encoding="utf-8", newline=""):
        if "\t" in l:
            k, t = l.rstrip("\n").split("\t", 1)
            d[k] = t
    return d


RP, SB = load("Heb_rp.txt"), load("Heb_sbl.txt")
AG = json.load(open(H + r"\heb_device_inventory.json", encoding="utf-8"))["attribution"]["greek"]


def cut(W, v, i, j):
    t = W["Heb." + v]
    s = " ".join(t.split(" ")[i:j]).rstrip(" ,.·;-")
    assert s and s in t, (v, i, j, s)
    return s


def r(v, i, j): return cut(RP, v, i, j)
def s(v, i, j): return cut(SB, v, i, j)
def R(v, i, j): return "rp:Heb.%s %s" % (v, r(v, i, j))
def S(v, i, j): return "sbl:Heb.%s %s" % (v, s(v, i, j))
def D(v, a, b): return "%s, in contrast with the reading of %s" % (R(v, *a), S(v, *b))


P12 = "P12 (The first covenant's tent and its regulations)"
P13 = "P13 (Christ's entry with his own blood; the covenant; once for all)"
P14 = "P14 (Shadow and body: Psalm 40; the new covenant re-quoted)"
rows = []


def row(span, parent, unit, conf, frontier, lit, rationale, refs, rejected, reason, notes, signals, tags, lxx=""):
    n = len(rows) + 1
    rows.append({
        "decision_id": "W5-%03d" % n, "book": "Heb", "model_id": "M8_fable", "chunk_index_in_book": n, "span": span,
        "boundary_rationale": " ".join(rationale), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": " ".join(rejected), "literature_type_guess": lit, "confidence": conf,
        "strong_or_hebrew_tags_used": tags, "wj_or_red_letter_considered": True,
        "frontier_flag_considered": frontier, "non_authorizing": True, "review_status": "pending",
        "parent_collection": parent, "unit_type": unit, "writer_part": "W5", "writer_decision_id": "W5-%d" % n,
        "writer_attempt_id": "heb_writer_W5_a1", "observed_substrate_signals": signals,
        "device_notes": " ".join(notes) + " " + AG, "language": "G", "lxx_vs_mt": lxx,
        "confidence_reason": " ".join(reason)})
