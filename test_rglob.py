from pathlib import Path
import os
os.makedirs("test_rglob/A", exist_ok=True)
with open("test_rglob/A/test.pdf", "w") as f:
    f.write("test")

for p in Path("test_rglob").rglob("*"):
    print(p, p.is_file(), p.suffix.lower())
