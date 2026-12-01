import os

LINE = "Leave my door open and go on holiday — I'll defrost myself for free: the ice melts, the floor mops itself, and the neighbours will think you planned the indoor pool."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
assert 1 <= len(LINE) <= 280, len(LINE)
assert LINE.count("\n") == 0
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
