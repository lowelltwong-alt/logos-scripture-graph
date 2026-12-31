import hashlib, json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBC\work"
PINS = """Rev\\review\\coverage\\WBC\\C0_reported_1.md cde7ef695634b5b1f177934a5f080a522410b76f221e82a21caf3c10d5c02e0d
Rev\\review\\coverage\\WBC\\C1_labels_1.md 82c6d874cca59e4c3504a267df751f2a80216543968114b57488d69504adf9e3
Rev\\review\\coverage\\WBC\\C1_labels_2.md 216934bc9ee47e054a866cd52ab771511ce13e2ae637fa4f7722869dc47bbf94
Rev\\review\\coverage\\WBC\\C2_function_1.md 3bd849162e756aabcfc3ffa68facc43109cb0e5dfef21881f40c3464221f6425
Rev\\review\\coverage\\WBC\\C2_function_2.md 0e2664cff616aae057fc8aa64e9cbef320950924049194775d52a1e52f762cd9
Rev\\review\\coverage\\WBC\\C3_conclusions_1.md fb7cf358214e4a5a592d4beab7e101d01e6db4230eadb50002f8790ba1fae30f
Rev\\review\\coverage\\WBC\\C4_pilcrows_1.md 56f8d6a63bdf4c254affb3fa051b22298909d9ecd04e4fe4f2d30ecbb6842a82
Rev\\review\\coverage\\WBC\\C4_pilcrows_2.md fbbf8b9410136e73e31acd756003bb05ec5a5b17da925b5b3cd3bcc2b831220c
Rev\\review\\coverage\\WBC\\C5_near_far_1.md f5cb05bd7973d76b854c2ce37a0625cd792e5c22e69049f9d5543766becb464c
Rev\\review\\coverage\\WBC\\C6_denials_1.md 1c93590a84104fc4c5a75c913f83ffbdcd6d6a2443a031ce309f1c28dfa31e6b
Rev\\review\\coverage\\WBC\\C7_repeats_1.md ccb0074d1ea60f24b6d19d49d0800a4f13366c9215929c025e2b3e9a8464f500
Rev\\review\\coverage\\WBC\\C8_one_sentence_1.md 88027a6640a64d98910675b6cffdc1894124b38c49e3104305a59039858ee06b
Rev\\review\\coverage\\WBC\\draft_book.jsonl b0b386fd1e323dccc9a88fffc1e38ad9a5e8b18f10f62f7a1c5fd15edd896fe1
Rev\\review\\coverage\\WBC\\class_ids.v1.json 922d246514ccf57a6102067e8acf0989ca7d64bbffea58173b003d1122519ce9
Rev\\book_strategy_Rev.md 7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf
Rev\\strategy_plan_Rev.json e343203bfd88f202d2e111f44591dea519e5c78054853522db7c5695d0f6934c
Rev\\tools\\TOOLKIT.md 177b4326a404173cf7c56159a65df0746f8f69d693b7bffd7bb6d851e6c26aba
Rev\\Rev_rp.txt fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319
Rev\\Rev_sbl.txt f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473
Rev\\Rev_web_clean.txt da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915
Rev\\pmarks_Rev.json 3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b
Rev\\web_greek_offset_map.json 95dd4263e5e1703489a4514382374a870361de095a6906899d215865225e8ef5
Rev\\verse_inventory.json fba584719e2e7bf6cad22c627a85d2f8a961074df67c24a71c6f88c6916801dc
Rev\\rev_device_inventory.json 639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f
Rev\\rev_web_departures.v1.json 05db336be187e00852f1d40874f7ae4c718dc77388af5e0558b711db373ba6c3
Rev\\tools\\rev_lib.py b1694c0ec9e54a239f1299cdaf09121ecbd5c5f08d604c638ab2baeafc0c2cc7
..\\greek_substrate\\tools\\greek_lib.py a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd
campaign\\REVIEWER_CONTINUATION_CONTRACT.v1.md 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Rev\\tools\\run_validator_suite.py d3c6a7db5e46a0917cd28805b01e1173530781146c1d9bfa98ba4acfdd2ceb62
Rev\\tools\\check_tiling.py 5b602ee2b6e0fe1736a8efce1f692af481afcb089ee68519bee5a6a8eb287fb0
Rev\\tools\\citation_sweep.py 59ab96b7b21ffacedd6d73318b230753cd577ab07c35019199ddfe473e62041b
Rev\\tools\\check_marks.py 7a00a749c010751ebe18b0b679e1e736ba9ebcf541c2fa9949b9df32d542f8be
Rev\\tools\\sweep.py b3cab8e3924f3ead31cefd2a96aa0419b837133a0d1123f6c1b7a7dfe328949c
Rev\\writer_lanes\\_validate_writer_part_rev.py dc3b3004ccb0f15a44ae2c3acf1ca6a574c83ea461f2e4e21ac70349a4b37395
Rev\\phase0_landed\\T1B\\t1_ruling_t1b.json d945457e385f594904dad4b6838f6fd35217e6075334269217cda69648511096
Rev\\phase0_landed\\T3B\\t3_ruling_t3b.json 7c262b4ecd9100e44c8f630527ad2c0267d491127fee4c982df2104ca14aefce
Rev\\phase0_landed\\FXB\\fx_ruling_fxb.json 659596a8e0a7f0c854e8d8e1ec23c5a431eff303a65264cd357aa4f9881b2324"""
ok = 0; bad = []
rec = {}
for line in PINS.splitlines():
    rel, dig = line.split(" ")
    p = os.path.normpath(os.path.join(SP, rel))
    b = open(p, "rb").read()
    h = hashlib.sha256(b).hexdigest()
    rec[rel.replace("\\", "/")] = h
    if h == dig: ok += 1
    else: bad.append((rel, h))
    if rel.endswith("draft_book.jsonl") or rel.endswith("class_ids.v1.json"):
        open(os.path.join(WORK, os.path.basename(rel)), "wb").write(b)
open(os.path.join(WORK, "pins_matched.json"), "w", newline="\n", encoding="utf-8").write(json.dumps(rec, indent=1))
print("matched", ok, "of", len(PINS.splitlines()), "bad", bad)
# shape of the copies
rows = [json.loads(l) for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().splitlines() if l.strip()]
print("rows", len(rows), "keys", sorted(rows[0].keys()))
for k, v in rows[0].items():
    print(" ", k, type(v).__name__, (len(v) if hasattr(v, "__len__") else v))
ci = json.load(open(os.path.join(WORK, "class_ids.v1.json"), encoding="utf-8"))
print("class_ids type", type(ci).__name__, (list(ci.keys())[:20] if isinstance(ci, dict) else len(ci)))
def show(x, d=0):
    if isinstance(x, dict):
        for k, v in list(x.items())[:8]:
            print(" " * d, k, type(v).__name__, (len(v) if hasattr(v, "__len__") else v))
            if d < 2 and isinstance(v, (dict, list)): show(v, d + 2)
    elif isinstance(x, list) and x:
        print(" " * d, "[0]", json.dumps(x[0], ensure_ascii=False)[:400])
show(ci)
