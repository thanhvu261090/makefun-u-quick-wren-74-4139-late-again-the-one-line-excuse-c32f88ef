# Late Again: The One-Line Excuse-Off — writes one sentence (115 chars),
# the funniest single excuse for arriving late, to /output/entry.txt.
import os

ENTRY = "I left on time, but my GPS rerouted me through a parade, a funeral and a flash mob, and I stayed for the flash mob."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
