"""min, mean (integer), max of numbers. usage: stats.py N..."""
import sys
v = [int(x) for x in sys.argv[1:]]; print(min(v), sum(v) // len(v), max(v))
