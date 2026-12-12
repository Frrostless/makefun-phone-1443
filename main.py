import os

# Phone Dies at 1% entry (v1, final pick): writes one joke line to entry.txt.

ENTRY = "At 1% I screenshotted the map, watched it die, then confidently led my daughter past the same bakery three times."

assert 1 <= len(ENTRY) <= 140, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
