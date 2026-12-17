import os
from pathlib import Path
p1 = Path("test_resolve/AAA/B.txt")
p1.parent.mkdir(parents=True, exist_ok=True)
p1.write_text("hello")

p2 = Path("test_resolve/aaa/b.txt")
print(p1.resolve() == p2.resolve())
