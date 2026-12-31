# Re-projection after K69, K62, K63 (2026-12-22)

- lean_reprojection_r7.v1.json: reproject_r4.py, every measured lane in the rates. K69 is a one-decision re-read of 113 (1,219,947 tokens for 22,782 chars), so its rate per char sets 'high' at 107.3M. The verdict rests on central plus two refused shares: 75.28M, under 81M.
- lean_reprojection_r7b.v1.json: reproject_r5.py run with NO_RATE=K69. K69 still counts in the measured total (55,420,922) but not in the rates or the refused-share mean: central 69.31M, plus two refused 75.21M, high 75.42M, high plus two refused 81.33M. Verdict: go on.
