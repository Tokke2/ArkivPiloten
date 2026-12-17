import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Add a check to exclude folders named ArkivPiloten-Export-* completely from recursive descent
target_list_pdfs = r"""                        if entry.is_dir\(follow_symlinks=False\):
                            if exc and _excluded_str\(entry.path\):
                                continue
                            stack.append\(entry.path\)"""

new_list_pdfs = """                        if entry.is_dir(follow_symlinks=False):
                            if entry.name.startswith("ArkivPiloten-Export-"):
                                continue
                            if exc and _excluded_str(entry.path):
                                continue
                            stack.append(entry.path)"""

code = re.sub(target_list_pdfs, new_list_pdfs, code)


# Let's also update FolderWatcher recursive scanning
target_watcher = r"""                        if entry.is_dir\(follow_symlinks=False\):
                            if exc and _excluded_str\(entry.path\):
                                continue
                            stack.append\(entry.path\)"""

new_watcher = """                        if entry.is_dir(follow_symlinks=False):
                            if entry.name.startswith("ArkivPiloten-Export-"):
                                continue
                            if exc and _excluded_str(entry.path):
                                continue
                            stack.append(entry.path)"""

# In case `list_pdfs` and `FolderWatcher` have the exact same snippet, the first replace might have hit both or just one.
# Let's do it manually just in case:
# Let's reset code and read again.
