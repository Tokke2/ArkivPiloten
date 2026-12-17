import os
from pathlib import Path
import sys

def test():
    if not sys.platform.startswith("win"):
        return
    # This won't run on Linux properly for Windows simulation unless we just look at what normcase does.
    pass

print(os.path.normcase("C:/PDF") == os.path.normcase("c:/pdf"))
