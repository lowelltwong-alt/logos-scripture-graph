from w7_lib import *
import re
for key in ("scrutiny_targets", "device_review_items", "zone_dispositions", "for_fable_end_review", "lens"):
    v = PLAN[key]
    items = v if isinstance(v, list) else list(v.items()) if isinstance(v, dict) else [v]
    for x in items:
        s = json.dumps(x, ensure_ascii=False)
        if re.search(r"\b1[456]:\d", s) or "W7" in s:
            print(key, s[:600])
