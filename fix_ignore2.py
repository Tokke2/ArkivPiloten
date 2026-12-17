import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

target = """                        if entry.is_dir(follow_symlinks=False):
                            if exc and _excluded_str(entry.path):
                                continue
                            stack.append(entry.path)"""

replacement = """                        if entry.is_dir(follow_symlinks=False):
                            if entry.name.startswith("ArkivPiloten-Export-"):
                                continue
                            if exc and _excluded_str(entry.path):
                                continue
                            stack.append(entry.path)"""

code = code.replace(target, replacement)

with open("pdfsorter.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Replaced instances:", code.count('entry.name.startswith("ArkivPiloten-Export-")'))

