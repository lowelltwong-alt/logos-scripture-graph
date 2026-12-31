# Verse-level co-occurrence sweeps (skeleton) over both editions: growth formula; standing in the midst; land; hear.
import sys, re
from pathlib import Path
SP = Path("C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable")
sys.path.insert(0, str(SP / "Acts/tools"))
import acts_lib as A
w = A.load_witnesses()
P = {"growth: logos + euxanen": (r"\bλογοσ\b", r"\bηυξανεν\b"), "standing + in the midst": (r"\bσταθ\w+", r"\bμεσω\b"),
     "came to him": (r"\b(?:ηκον|εισπορευομεν\w+) προσ αυτον\b",), "bread + broke": (r"\bαρτο\w+", r"\bκλασ\w+"),
     "to italy": (r"εισ την ιταλιαν",), "thus came": (r"\bκαι ουτωσ\b",), "two whole": (r"\bδιετιαν ολην\b",)}
for k, ps in P.items():
    print(k, {f: " ".join("%d:%d" % v for v in sorted(w[f]) if all(re.search(p, A.skeleton(w[f][v])) for p in ps)) for f in ("rp", "sbl")})
