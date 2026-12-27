import os
TEXT = 'Excuse note: I rang at 7, he snoozed me like a snooze button owes him money, so I let him sleep — blame the hand, not the clock that warned him three times.'
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dest = os.path.join(out_dir, "entry.txt")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(TEXT)
os.chmod(dest, 0o644)
