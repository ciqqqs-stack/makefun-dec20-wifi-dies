import os

ENTRY = 'Plan B is to stand in the one corner where my phone gets one bar, hold it toward the ceiling like a divining rod, and conduct all business from what is now legally my office.'

assert "\n" not in ENTRY and ENTRY.count(".") == 1, "exactly one sentence"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
print(f"backup plan ready: {len(ENTRY)} chars written to {path}")
