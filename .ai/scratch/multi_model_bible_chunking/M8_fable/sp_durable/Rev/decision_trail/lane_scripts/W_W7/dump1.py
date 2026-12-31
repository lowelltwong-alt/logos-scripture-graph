import sys; sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W7\work")
from w7_lib import *
print("pmarks keys:", sorted(PM.keys()))
print("WEBP type:", type(PM.get("web_paragraph_starts")).__name__, "mid offsets sample:", list(PM["rp_paragraph_midverse_offsets"].items())[:2] if isinstance(PM["rp_paragraph_midverse_offsets"], dict) else PM["rp_paragraph_midverse_offsets"][:2])
print("departures keys:", sorted(DEPS.keys()))
print("plan keys:", sorted(PLAN.keys()))
print("attribution:", DINV["attribution"])
