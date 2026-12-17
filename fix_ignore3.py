import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

target = """                        try:
                            if not entry.is_dir(follow_symlinks=False):
                                continue
                            if exc:
                                pc = os.path.normcase(os.path.abspath(entry.path))
                                if any(pc == e or pc.startswith(e + os.sep)
                                       for e in exc):
                                    continue
                            stack.append(entry.path)"""

replacement = """                        try:
                            if not entry.is_dir(follow_symlinks=False):
                                continue
                            if entry.name.startswith("ArkivPiloten-Export-"):
                                continue
                            if exc:
                                pc = os.path.normcase(os.path.abspath(entry.path))
                                if any(pc == e or pc.startswith(e + os.sep)
                                       for e in exc):
                                    continue
                            stack.append(entry.path)"""

code = code.replace(target, replacement)

target2 = """                        if entry.is_dir(follow_symlinks=False):
                            if exc and _excluded_str(entry.path):
                                continue
                            stack.append(entry.path)"""
replacement2 = """                        if entry.is_dir(follow_symlinks=False):
                            if entry.name.startswith("ArkivPiloten-Export-"):
                                continue
                            if exc and _excluded_str(entry.path):
                                continue
                            stack.append(entry.path)"""
code = code.replace(target2, replacement2)

with open("pdfsorter.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Replaced instances:", code.count('entry.name.startswith("ArkivPiloten-Export-")'))

