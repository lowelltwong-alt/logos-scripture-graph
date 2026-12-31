"""Context around the first differing byte of two files. usage: byte_ctx.py A B N"""
import sys
a, b = open(sys.argv[1], "rb").read(), open(sys.argv[2], "rb").read(); n = int(sys.argv[3]); i = next((k for k in range(min(len(a), len(b))) if a[k] != b[k]), min(len(a), len(b)))
print(len(a), len(b), i); print("A:", a[max(0, i - n):i + n].decode("utf-8", "replace")); print("B:", b[max(0, i - n):i + n].decode("utf-8", "replace"))
