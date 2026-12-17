import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

target = r"""        exc = self.settings.get\("exclude_dirs", \[\]\) or \[\]
        total = 0
        for d in self.input_dirs\(\):"""
new = """        exc = list(self.settings.get("exclude_dirs", []) or [])
        out_dir = self.settings.get("output_dir")
        if out_dir:
            exc.append(out_dir)
        total = 0
        for d in self.input_dirs():"""
code = re.sub(target, new, code)

with open("pdfsorter.py", "w", encoding="utf-8") as f:
    f.write(code)

print("More excludes patched!")
