import hashlib, json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_C1"
M8 = os.path.dirname(SP)
P = {
 "md": (os.path.join(SP, "Acts", "strategy_candidate", "book_strategy_Acts.a1.md"), "c7cbbd7c96a77aeeab2ae4edb6883b9bbfd8cec031396bf7d281c3856d234c93"),
 "plan": (os.path.join(SP, "Acts", "strategy_candidate", "strategy_plan_Acts.a1.json"), "23e7dd08127025771ea26dbf6173b1b344fd386ad9ac426534fa57dc6dcc7b0e"),
 "validator": (os.path.join(SP, "Acts", "_validate_strategy_acts.py"), "874f3ee8b7104c7978ed8ecbf61a77b23413219565cb120e115abcf2749c9c5d"),
 "devinv": (os.path.join(SP, "Acts", "acts_device_inventory.json"), "ec3f0a6bc749edc2e74d19c2e2e1c66a56080587050d7cc586735ebe240cd852"),
 "rp": (os.path.join(SP, "Acts", "Acts_rp.txt"), "ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82"),
 "sbl": (os.path.join(SP, "Acts", "Acts_sbl.txt"), "8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528"),
 "web": (os.path.join(SP, "Acts", "Acts_web_clean.txt"), "d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d"),
 "pmarks": (os.path.join(SP, "Acts", "pmarks_Acts.json"), "17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3"),
 "offmap": (os.path.join(SP, "Acts", "web_greek_offset_map.json"), "cc2607465e9e523955efee13fa553971f10de4243b906ed52fe32199dbfb7d57"),
 "vinv": (os.path.join(SP, "Acts", "verse_inventory.json"), "5c62c3a6e173893ffd80f24971c292e857f20bbbb89a6945887aecac976d3440"),
 "wgcheck": (os.path.join(SP, "Acts", "web_greek_verse_check.json"), "60936de05e7c3aa46191f787044208ee547a873dda78770746eb0e239453cc2a"),
 "actslib": (os.path.join(SP, "Acts", "tools", "acts_lib.py"), "d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c"),
 "greeklib": (os.path.join(M8, "greek_substrate", "tools", "greek_lib.py"), "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
 "readiness": (os.path.join(SP, "Acts", "acts_start_readiness.v1.json"), "53e07d34e0287001af8ac81c4c942fc7c28b4497ef1a14608e8434ef406dda41"),
 "hardness": (os.path.join(SP, "campaign", "hardness_batch_02.json"), "7d3220fea2c92e6ed1eb533bcc7fb365c2b1276e8ef22ace607d61544995c133"),
 "graders": (os.path.join(SP, "campaign", "grader_models.v1.json"), "cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d"),
 "contract": (os.path.join(SP, "campaign", "REVIEWER_CONTINUATION_CONTRACT.v1.md"), "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
 "ledger": (os.path.join(M8, "ERROR_PATTERN_LEDGER.v1.md"), "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
}
def rb(k):
    with open(P[k][0], "rb") as f:
        return f.read()
def rt(k):
    return rb(k).decode("utf-8")
def rj(k):
    return json.loads(rt(k))
def sha(b):
    return hashlib.sha256(b).hexdigest()
def verify_all():
    bad = []
    for k, (p, d) in P.items():
        got = sha(rb(k))
        if got != d:
            bad.append((k, d, got))
    return bad
def wout(name, text):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text.replace("\r\n", "\n"))
    with open(path, "rb") as f:
        return sha(f.read())
def wjson(name, obj):
    return wout(name, json.dumps(obj, ensure_ascii=False, indent=1) + "\n")
def load_actslib():
    sys.path.insert(0, os.path.join(SP, "Acts", "tools"))
    import acts_lib
    return acts_lib
