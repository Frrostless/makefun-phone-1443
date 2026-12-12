import os

# Phone Dies at 1% entry (v1, final pick): writes one joke line to entry.txt.

ENTRY = "My phone died at 1% right after my boss typed \"quick question,\" which is the most merciful timing technology has ever shown me."

assert 1 <= len(ENTRY) <= 140, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
