"""Drafts the two joined rows of Romans (9:19-9:29 and 11:16-11:24) and the one neighbour sentence they make false. Reads the final
rows; writes only into this folder. Every sentence is the writer's own unless it is in NEW below. usage: python -B make_joined_rows.py"""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
H = Path(__file__).resolve().parent
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
b = (SP / "Rom/rows_v1_final.jsonl").read_bytes(); assert hashlib.sha256(b).hexdigest().startswith("664aea2cdd20")
R = {r["decision_id"]: r for r in map(json.loads, b.decode("utf-8").splitlines())}
W = "Rom/owner_inputs/owner_words_2026-12-22.md"
ATT = " Greek witnesses: Robinson-Pierpont"
def cut(t, a, z=None):
    """the text from a up to z, each of which must stand once"""
    assert t.count(a) == 1, a; i = t.index(a)
    if z is None: return t[i:]
    assert t.count(z) == 1, z; return t[i:t.index(z)]
def sub(t, x, y): assert t.count(x) == 1, x; return t.replace(x, y)
def item(L, start): m = [x for x in L if x.startswith(start)]; assert len(m) == 1, (start, len(m)); return m[0]

# 9:19-9:29
a, c = R["W5-009"], R["W5-010"]; n = dict(a); A, C = a["boundary_rationale"], c["boundary_rationale"]
n["span"] = "Rom.9.19-Rom.9.29"
n["literature_type_guess"] = "objector's question, apostrophe and potter analogy, running into an unfinished conditional and the scripture catena (Hosea, then Isaiah) that proves its claim"
n["boundary_rationale"] = (A[:A.index("Close 9:24:")]
  + "9:24, inside the row, ends the conditional on a question about those called from Jews and nations, RP \"οὓς καὶ ἐκάλεσεν\" (rp:Rom.9.24) (EXTRACTED). "
  + "9:25 opens no row: its formula, RP \"Ὡς καὶ ἐν τῷ Ὡσηὲ λέγει\" (rp:Rom.9.25) (a sweep citation form, book_strategy_Rom.md section 2, not a CITATION family verse) (EXTRACTED), "
  + "opens on a comparative particle that ties the citation back to 9:24 (INFERRED); the calling stem runs 9:24, 9:25 and 9:26 (w5_sweep.py) (MEASURED); and the catena proves the claim of 9:24, so it stays in the row of the claim it proves (INFERRED). "
  + "The owner decided on 2026-12-22 that 9:19-9:29 is one passage (" + W + ") (EXTRACTED). "
  + cut(C, "9:25-9:29 is held whole", "Inside: Hosea") + "In the catena: " + cut(C, "Hosea (9:25-9:26)", "; no row seam falls inside") + ". "
  + cut(C, "Close 9:29:", ", so C10 caps") + ", so C10 caps this row at medium, and the rival seams inside it, at 9:21/9:22 and 9:24/9:25, hold it at medium_low (INFERRED).")
n["strongest_rejected_alternative"] = (
  "Two rows, 9:19-9:24 and 9:25-9:29, the writer's own division, which the owner replaced on 2026-12-22 (EXTRACTED). For it: a catena with its introducing formula is the row candidate the strategy names at 9:25 (book_strategy_Rom.md section 7) (EXTRACTED), "
  "and Paul's own question gives way at 9:25 to quoted divine speech (INFERRED). Rejected because that seam falls inside an unfinished sentence, before a clause of comparison that depends on 9:24 (INFERRED). "
  "A second rival is 9:19-9:21 and 9:22-9:29: a new sentence begins at 9:22 and the address to one person is not carried on (INFERRED). Rejected because the vessel stem binds 9:21 to 9:22-9:23 (w5_sweep.py) (MEASURED) and 9:21 would end a row on a question left unanswered (INFERRED). "
  + cut(c["strongest_rejected_alternative"], "A seam at 9:26/9:27"))
E1, E2 = a["boundary_evidence_refs"], c["boundary_evidence_refs"]
n["boundary_evidence_refs"] = [x for x in E1 if not x.startswith(("rp:Rom.9.24", "rp:Rom.9.25"))] + ["rp:Rom.9.24 (the unfinished conditional ends on a question, row-internal) (INFERRED)", "rp:Rom.9.25 (catena formula, a sweep citation form, row-internal) (EXTRACTED)"] + [item(E2, "rp:Rom.9.27"), item(E2, "rp:Rom.9.29"), item(E2, "rp:Rom.9.30")]
S1, S2 = a["observed_substrate_signals"], c["observed_substrate_signals"]
n["observed_substrate_signals"] = [x for x in S1 if not x.startswith(("sweep citation form", "vessel stem"))] + [cut(item(S1, "vessel stem"), "vessel stem", "; calling stem") + " (w5_sweep.py) (MEASURED)"] + S2
D, F = a["device_notes"], c["device_notes"]
n["device_notes"] = D[:D.index(ATT)] + " " + sub(F, "so no edge rests on a difference", "so the close does not rest on a difference")
J1 = n

# 11:16-11:24
a, c = R["W6-009"], R["W6-010"]; n = dict(a); A, C = a["boundary_rationale"], c["boundary_rationale"]
n["span"] = "Rom.11.16-Rom.11.24"
n["literature_type_guess"] = "apostrophe to a grafted wild branch, with an objector's line and its rebuttal, then the conclusion of the olive image with paired conditions and a lesser-to-greater question"
n["boundary_rationale"] = (A[:A.index("Close, near side: 11:21")]
  + "11:21 grounds the command with a threat ending \"μήπως οὐδέ σου φείσεται\" (rp:Rom.11.21), which ends the warning (INFERRED). "
  + "11:22 turns inside the row and opens none: \"Ἴδε οὖν χρηστότητα καὶ ἀποτομίαν θεοῦ\" (rp:Rom.11.22) is an imperative with an inferential particle that concludes 11:17-11:21 and names two terms that this verse and the next apply in turn, "
  + cut(C, "severity to the fallen and kindness", "11:23 answers that condition") + cut(C, "11:23 answers that condition", "Close, near side: 11:24")
  + cut(C, "The graft stem stands", ", so it runs across this row's opening") + ". "
  + "The olive word stands in 11:17 and 11:24 and nowhere between (MEASURED), so the image that opens at 11:17 closes in 11:24, and the singular addressee continues to 11:24 (INFERRED). "
  + "The owner decided on 2026-12-22 that 11:16-11:24 is one passage (" + W + ") (EXTRACTED). "
  + cut(C, "Close, near side: 11:24", "The graft stem stands") + cut(C, "Close, far side: 11:25", "The opening rests only on")
  + "The opening at 11:15/11:16 has its own rival, weighed at W6-008, and the row holds a real turn at 11:22, so it is held at medium_low (INFERRED). " + cut(C, "An RP pilcrow stands at 11:25"))
Q, V = a["strongest_rejected_alternative"], c["strongest_rejected_alternative"]
n["strongest_rejected_alternative"] = (
  "Rival A: two rows, 11:16-11:21 and 11:22-11:24, the writer's own division, which the owner replaced on 2026-12-22 (EXTRACTED). For it: 11:22 sets out two terms that 11:22-11:24 apply in turn to the addressee and to the broken branches, while 11:17-11:21 hold the warning against boasting with its objection and answer (INFERRED), "
  "and the branch noun stops at 11:21 (MEASURED). Rejected because 11:22 concludes 11:17-11:21, the olive word frames 11:17-11:24 and 11:24 still addresses the singular reader (INFERRED). "
  + cut(Q, "Rival B:") + " Rival D: a row opening at 11:23, where the subject turns to the broken branches with \"Καὶ ἐκεῖνοι δέ\" (rp:Rom.11.23) (INFERRED). " + cut(V, "Rejected because the condition of 11:23"))
E1, E2 = a["boundary_evidence_refs"], c["boundary_evidence_refs"]
n["boundary_evidence_refs"] = [x for x in E1 if not x.startswith("rp:Rom.11.22")] + [sub(item(E2, "rp:Rom.11.22"), ", onset)", ", an inner turn)")] + [x for x in E2 if not x.startswith("rp:Rom.11.22")]
S1, S2 = a["observed_substrate_signals"], c["observed_substrate_signals"]
n["observed_substrate_signals"] = S1 + ["graft stem at 11:17, 11:19, 11:23 and 11:24, in both Greek editions (MEASURED)", "olive word at 11:17 and 11:24 only (MEASURED)"] + [x for x in S2 if not x.startswith(("graft stem", "olive word"))]
D, F = a["device_notes"], c["device_notes"]
D = sub(D[:D.index(ATT)], "The close rests on the threat clause, which both witnesses print apart from that particle", "The threat clause that ends the warning stands in both witnesses apart from that particle")
i = F.index("Low confidence is held deliberately"); n["device_notes"] = D + " " + F[:i] + F[F.index(ATT) + 1:]
J2 = n

g = dict(R["W6-008"]); g["strongest_rejected_alternative"] = sub(g["strongest_rejected_alternative"], "that W6-009 and W6-010 unfold", "that W6-009 unfolds")
P = {"rp": (SP / "Rom/Rom_rp.txt").read_text(encoding="utf-8"), "sbl": (SP / "Rom/Rom_sbl.txt").read_text(encoding="utf-8")}
for x in (J1, J2, g):
    assert list(x) == list(R[x["decision_id"]]); t = json.dumps(x, ensure_ascii=False)
    assert x["decision_id"] == "W6-008" or not re.search(r"W5-010|W6-010", t); assert "  " not in t
    k = 0
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for m in re.finditer(r'"([^"]+)" \((rp|sbl):Rom\.(\d+)\.(\d+)\)', x[f]):
            k += 1
            if m[1] not in P[m[2]]: print("NOT FOUND", x["decision_id"], f, m[0])
    print(x["decision_id"], x["span"], x["unit_type"], x["confidence"], "Greek strings found:", k, {f: len(x[f]) for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes")})
(H / "joined_rows.draft.jsonl").write_bytes(("\n".join(json.dumps(x, ensure_ascii=False) for x in (J1, J2, g)) + "\n").encode("utf-8"))
F = ["literature_type_guess", "unit_type", "confidence", "boundary_rationale", "strongest_rejected_alternative", "boundary_evidence_refs", "observed_substrate_signals", "device_notes"]
o = ["# Romans: the two joined passages, old wording and new\n\nMade by make_joined_rows.py from the final rows 664aea2cdd20. Nothing is installed.\n"]
sh = lambda v: "\n".join("- " + x for x in v) if isinstance(v, list) else str(v)
for new, olds in ((J1, ("W5-009", "W5-010")), (J2, ("W6-009", "W6-010"))):
    o.append("\n## %s (%s)\n" % (new["span"], new["decision_id"]))
    for f in F: o.append("\n### %s\n" % f + "".join("\n**Old, %s %s:**\n\n%s\n" % (q, R[q]["span"], sh(R[q][f])) for q in olds) + "\n**New:**\n\n%s\n" % sh(new[f]))
o.append("\n## Neighbour W6-008 (11:11-11:15), strongest_rejected_alternative\n\nOld: \"that W6-009 and W6-010 unfold\". New: \"that W6-009 unfolds\".\n")
(H / "OLD_AND_NEW.md").write_bytes("".join(o).encode("utf-8"))
print(J1["boundary_rationale"], "\n\n", J2["boundary_rationale"], "\n\n", J2["strongest_rejected_alternative"])
