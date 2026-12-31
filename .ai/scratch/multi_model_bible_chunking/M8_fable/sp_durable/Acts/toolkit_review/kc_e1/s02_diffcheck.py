import json, os, difflib, hashlib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
T = os.path.join(SP, "Acts", "tools")
pre = open(os.path.join(T, "TOOLKIT.md.pre_725ff6ac99b8"), encoding="utf-8", newline="").read()
post = open(os.path.join(T, "TOOLKIT.md"), encoding="utf-8", newline="").read()
cj = json.load(open(os.path.join(SP, "Acts", "toolkit_review", "toolkit_corrections.v1.json"), encoding="utf-8"))
print("pre chars", len(pre), "post chars", len(post))
cur = pre
for c in cj["corrections"]:
    n_pre = pre.count(c["find"])
    n_cur = cur.count(c["find"])
    if n_cur != 1:
        print("FIND COUNT != 1 at application:", c["id"], n_cur)
    cur = cur.replace(c["find"], c["replace"], 1)
    print(c["id"], "find_in_pre", n_pre, "find_at_apply", n_cur,
          "find_in_post", post.count(c["find"]), "replace_in_post", post.count(c["replace"]),
          "post_line", post[:post.find(c["replace"])].count("\n") + 1 if c["replace"] in post else None)
note = cj["notes"][0]["text"]
print("note_in_post", post.count(note), "note_in_pre", pre.count(note), "note_in_applied", cur.count(note))
# diff applied-pre vs post
sm = difflib.SequenceMatcher(None, cur, post, autojunk=False)
ops = [o for o in sm.get_opcodes() if o[0] != "equal"]
print("non-equal opcodes applied-vs-post:", len(ops))
for tag, i1, i2, j1, j2 in ops:
    print("---", tag, "applied[%d:%d]" % (i1, i2), "post[%d:%d]" % (j1, j2))
    print("  applied:", repr(cur[i1:i2][:300]))
    print("  post   :", repr(post[j1:j2][:600]))
    print("  before :", repr(post[max(0, j1 - 160):j1]))
    print("  after  :", repr(post[j2:j2 + 160]))
# check that inserting the note alone (with exact inserted bytes) reproduces post
if len(ops) == 1 and ops[0][0] == "insert":
    tag, i1, i2, j1, j2 = ops[0]
    ins = post[j1:j2]
    rebuilt = cur[:i1] + ins + cur[i1:]
    print("rebuilt == post:", rebuilt == post, "inserted contains note:", note in ins,
          "inserted minus note:", repr(ins.replace(note, "<NOTE>")))
    print("sha rebuilt", hashlib.sha256(rebuilt.encode("utf-8")).hexdigest())
# also: plain line diff pre vs post count
pl = pre.split("\n"); ql = post.split("\n")
d = [l for l in difflib.unified_diff(pl, ql, lineterm="", n=0) if l.startswith(("+", "-")) and not l.startswith(("+++", "---"))]
print("line-level changed lines (pre->post):", len(d), "minus", sum(1 for l in d if l.startswith("-")), "plus", sum(1 for l in d if l.startswith("+")))
