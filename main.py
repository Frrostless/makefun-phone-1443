import os

# Phone Dies at 1% entry (v1, final pick): writes one joke line to entry.txt.

ENTRY = "At 1% Dad offered me his charger, then revealed it fits a phone he threw away in 2019 and keeps \"just in case.\""

assert 1 <= len(ENTRY) <= 140, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
