import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

bad = """            for i in reversed(indices[1:]):
                self.queue.pop(i)
                if i < len(paths):
                    self._queued_paths.discard(str(paths[i]))"""

good = """            for idx in reversed(indices[1:]):
                dec = self.queue.pop(idx)
                self._queued_paths.discard(str(dec.path))"""

code = code.replace(bad, good)
with open("pdfsorter.py", "w", encoding="utf-8") as f:
    f.write(code)
