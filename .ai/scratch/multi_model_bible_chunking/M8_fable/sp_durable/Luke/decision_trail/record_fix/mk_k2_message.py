"""K2's one follow-up message, from the file of entries. usage: mk_k2_message.py FOLLOWUP.md PATH_FOR_READER OUT"""
import re, sys
t = open(sys.argv[1], encoding="utf-8").read(); I = re.findall(r"(?m)^## (M8-Luke-\d{3}), Luke\.(\d+)\.(\d+)-Luke\.(\d+)\.(\d+)", t); Q = "With the entry as it now stands, how do you grade the reason: real, thin or false? Give your reason."
P = "\n".join("- %s (Luke %s:%s-%s)" % (i, a, b, d if a == c else c + ":" + d) for i, a, b, c, d in I)
m = """This is one more question about the decision record of Luke. It is the only one you will be asked.

After your report, the entries of these %d passages were changed. Your packet had also left out each passage's own notes. The entries as they now stand are in one file, each with its passage's reasons, its notes and what you wrote about it:

`%s`

Read that file whole. You may look at the texts and the other files your brief named. Then answer this question for each passage:

%s

The question: "%s"

Your first grades stay on file as you gave them. Judge the entry as it now stands, and nothing else. The three grades mean what your brief says they mean.

Change no file and write no file. Answer in your reply, one paragraph for each passage, in this form:

M8-Luke-000: GRADE. Your reason, in one to four sentences, with the words of the entry or of the text it rests on.""" % (len(I), sys.argv[2], P, Q)
open(sys.argv[3], "w", encoding="utf-8", newline="\n").write(m); print(len(I), "passages,", len(m), "characters; question word for word:", Q in m)
