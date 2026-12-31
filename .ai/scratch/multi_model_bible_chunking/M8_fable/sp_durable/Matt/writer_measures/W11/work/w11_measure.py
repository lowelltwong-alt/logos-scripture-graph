"""W11 measurements (lane matt_writer_W11_a1#e1). Reads only pinned Matthew inputs through matt_lib; writes only
w11_measure.json beside this script. Every Greek query is SLICED from a witness verse by word index, never typed.

1. Per row of the W11 tiling: RP pilcrows, WEB paragraph starts, WEB mid-verse starts, SBLGNT sign verses, RP/SBLGNT
   difference verses and WEB footnote verses, on the row's first verse, inside its span and on the verse after it.
2. Phrase sweeps: the skeleton of an RP slice searched, word-bounded, over every RP verse and every SBLGNT verse.
"""
import json, os, re, sys
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Matt\tools")
import matt_lib as R

HERE = os.path.dirname(os.path.abspath(__file__))
W = R.load_witnesses()
PM = R.load_pmarks()
ROWS = [((26, 17), (26, 19)), ((26, 20), (26, 25)), ((26, 26), (26, 29)), ((26, 30), (26, 35)),
        ((26, 36), (26, 41)), ((26, 42), (26, 46)), ((26, 47), (26, 50)), ((26, 51), (26, 54)),
        ((26, 55), (26, 56)), ((26, 57), (26, 58)), ((26, 59), (26, 68)), ((26, 69), (26, 75)),
        ((27, 1), (27, 2)), ((27, 3), (27, 10)), ((27, 11), (27, 14)), ((27, 15), (27, 20)),
        ((27, 21), (27, 23)), ((27, 24), (27, 26))]


def k(r):
    _, c, v = r.split(".")
    return (int(c), int(v))


ORDER = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
POS = {x: i for i, x in enumerate(ORDER)}
SETS = {
    "rp_pilcrow": {k(r) for r in PM["rp_paragraph_starts"]},
    "web_para": {k(r) for r in PM["web_paragraph_starts"]},
    "web_mid": {k(r) for r in PM["web_paragraph_midverse"]},
    "sign": {k(r) for r in PM["sbl_variant_sites"]},
    "diff": {k(r) for r in PM["rp_sbl_differences"]},
    "footnote": {k(r) for r in PM["web_footnote_verses"]},
}
cv = lambda x: "%d:%d" % x  # noqa: E731


def rowmarks(s, e):
    span = ORDER[POS[s]:POS[e] + 1]
    nxt = ORDER[POS[e] + 1]
    out = {"span": "%s-%s" % (cv(s), cv(e)), "verses": len(span), "next": cv(nxt)}
    for name, st in SETS.items():
        out[name] = {"first": s in st, "inside": [cv(x) for x in span[1:] if x in st], "next": nxt in st}
    return out


def skel_words(t):
    return R.skeleton(t).split()


def sweep(label, ref, i, j):
    words = W["rp"][ref].split(" ")[i:j]
    q = " ".join(words)
    qs = skel_words(q)
    hits = {"rp": [], "sbl": []}
    for wit in ("rp", "sbl"):
        for x in ORDER:
            t = W[wit].get(x)
            if t is None:
                continue
            sk = skel_words(t)
            if any(sk[n:n + len(qs)] == qs for n in range(len(sk) - len(qs) + 1)):
                hits[wit].append(cv(x))
    return {"label": label, "slice_from": "rp:%s words %d-%d" % (cv(ref), i, j - 1), "query": q, **hits}


SWEEPS = [
    ("eating_participle", (26, 26), 0, 1), ("evening_gen_abs", (26, 20), 0, 3), ("morning_gen_abs", (27, 1), 0, 3),
    ("whom_do_you_want", (27, 17), 7, 9), ("release_to_you", (27, 17), 9, 11),
    ("scriptures_fulfilled", (26, 54), 2, 5), ("while_speaking", (26, 47), 2, 4),
    ("second_time", (26, 42), 1, 3), ("third_time", (26, 44), 6, 8), ("thirty_silver", (26, 15), 13, 15),
    ("field_of_potter", (27, 7), 6, 10), ("you_said_it", (26, 25), 13, 15), ("you_say", (27, 11), 24, 26),
    ("is_it_i", (26, 25), 7, 10), ("deny_me_thrice", (26, 34), 15, 18), ("rooster_crow", (26, 34), 13, 15),
    ("i_know_not_the_man", (26, 72), 6, 10), ("mount_of_olives", (26, 30), 4, 8), ("into_the_mountain", (26, 30), 3, 6),
    ("son_of_man_betrayed", (26, 45), 19, 24), ("is_at_hand", (26, 45), 15, 16), ("let_him_be_crucified", (27, 22), 14, 15),
    ("in_that_hour", (26, 55), 0, 4), ("sat_participle", (26, 69), 4, 5), ("outside", (26, 69), 3, 4), ("led_away", (26, 57), 5, 6),
    ("innocent_blood", (27, 4), 3, 5), ("released_barabbas", (27, 26), 1, 5), ("the_governor_gen", (27, 11), 5, 7),
    ("passover", (26, 17), 18, 19), ("what_do_you_think", (26, 66), 0, 3), ("christ_vocative", (26, 68), 3, 4),
    ("the_christ_63", (26, 63), 23, 25), ("watch_with_me", (26, 38), 15, 18), ("from_now_on", (26, 29), 7, 9),
    ("cup_this", (26, 39), 18, 21), ("then_jesus_says_them", (26, 31), 0, 5),
]


def main():
    out = {"script": "w11_measure.py", "rows": [rowmarks(s, e) for s, e in ROWS],
           "sweeps": [sweep(*a) for a in SWEEPS]}
    with open(os.path.join(HERE, "w11_measure.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    for sw in out["sweeps"]:
        print("%-22s %-26s rp=%s sbl=%s" % (sw["label"], sw["query"], " ".join(sw["rp"]), " ".join(sw["sbl"])))


if __name__ == "__main__":
    main()
