import os

LINE = "Freeze your phone overnight to double its battery. It worked for my ice maker — he hasn't complained once since the thaw, mostly because he can't."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
assert 1 <= len(LINE) <= 280, len(LINE)
assert LINE.count("\n") == 0
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
