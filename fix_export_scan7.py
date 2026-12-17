import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's check `_start_watch` recursively finding subfolders.
# It watches `dirs = [Path(d) for d in self.input_dirs() if Path(d).is_dir()]`
# and exclude_dirs.
# Wait, if output_dir is IN input_dirs, then it gets watched. But usually output_dir is completely separate.
# However, if output_dir is not in exclude_dirs, and output_dir is somewhat a subfolder of an input_dir, it will be watched!
# Or, if they exported the archive to a folder inside the input_dir, then the watcher picks up the exported files!
# Yes! The user exported the archive to a folder, and the application "scans" the export folder because it's inside the watched folder, and starts matching those exported PDFs and moving them into the output directory! Thus recursively eating its own exports or duplicating them.

matches = re.findall(r'def _start_watch(.*?)def _stop_watch', code, re.DOTALL)
print(matches[0])
