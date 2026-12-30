"""shortened_word_lists.v2.json: v1 with what each list holds after the fix pass. usage: word_lists_after_fix.py V1 ROWS OUT"""
import hashlib, json, sys
b = open(sys.argv[1], "rb").read(); r = open(sys.argv[2], "rb").read(); J = json.loads(b); R = {x["decision_id"]: x for x in map(json.loads, r.decode("utf-8").splitlines())}; k = [q for q in J if isinstance(J[q], list)]; print(list(J), k)
E = J[k[0]]; n = 0
for e in E:
    now = R[e["row"]][J["field"]]; e["after_fix"] = now; e["all_restored"] = set(e["restore"]) <= set(now); e["added_beyond_the_first_list"] = sorted(set(now) - set(e["restore"])); n += e["all_restored"]
J["schema"] = "m8_mark_shortened_word_lists.v2"; J["v1_sha256"] = hashlib.sha256(b).hexdigest(); J["after_fix_rows_sha256"] = hashlib.sha256(r).hexdigest(); J["after_fix"] = "%d of %d shortened lists hold every number again" % (n, len(E))
open(sys.argv[3], "w", encoding="utf-8", newline="\n").write(json.dumps(J, ensure_ascii=False, indent=1) + "\n"); print(J["after_fix"], [(e["row"], sorted(set(e["restore"]) - set(e["after_fix"]))) for e in E if not e["all_restored"]], sum(len(e["added_beyond_the_first_list"]) for e in E))
