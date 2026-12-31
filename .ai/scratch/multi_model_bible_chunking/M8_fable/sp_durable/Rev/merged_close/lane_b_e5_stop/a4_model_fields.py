import hashlib, json
D = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\merged_close\lane_b_e4" + "\\"
PINS = {
    "final_message.md": "e9c16ed0b372d930776af57fe671401425c16e5e5dea7edcdc6bcff43f9555e8",
    "postcheck.json": "3fc795c1ca54f8f4079fd5803e07dabe755cb31743028c39ecf37276a9ef9226",
    "final_check.json": "3e6af31d5fef423080223d557abc2f3048caf325787bd4e4f14cdab792e8e357",
    "items_20_23.json": "993d58c0f72509caab9ecd0178eea22259c6be720367db75eb87c621569ed5cb",
    "named_questions.json": "92201694841d2fa9287818410015c116cc30cc6533726ec87651546ddfb1ea58",
    "lane_meta.json": "b0fc47d51d0e8584b42974feb1ef47b806b7519f70e403ed68fb1b1fa260ddee",
}


def walk(o, p, out):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, p + "." + k, out)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, "%s[%d]" % (p, i), out)
    elif isinstance(o, str) and ("claude-opus" in o or p.endswith(".model")):
        out.append((p, o))


for name, pin in PINS.items():
    b = open(D + name, "rb").read()
    ok = hashlib.sha256(b).hexdigest() == pin
    t = b.decode("utf-8")
    print(name, "sha_ok" if ok else "SHA_MISMATCH", len(b),
          "opus-5-5:", t.count("claude-opus-5-5"), "opus-5-6:", t.count("claude-opus-5-6"))
    if name.endswith(".json"):
        out = []
        walk(json.loads(t), "$", out)
        for p, v in out:
            i = max(0, v.find("claude-opus") - 90)
            print("   ", p, "=>", v[i:i + 230].replace("\n", " "))
