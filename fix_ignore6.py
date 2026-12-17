import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# I need to automatically append `output_dir` to `excludes` inside `_start_watch` and `_manual_rescan` and `_queue_index` anywhere it calls list_pdfs or MultiFolderWatcher.

target = r"""        self.watcher = MultiFolderWatcher\(
            dirs,
            on_file=self._on_watched_file,
            interval=float\(self.settings.get\("watch_interval", 5.0\)\),
            stable_seconds=float\(self.settings.get\("stable_seconds", 3.0\)\),
            recursive=bool\(self.settings.get\("recursive", False\)\),
            excludes=self.settings.get\("exclude_dirs", \[\]\),
        \)"""

new_target = """        out_dir = self.settings.get("output_dir")
        exc = list(self.settings.get("exclude_dirs", []))
        if out_dir:
            exc.append(out_dir)
            
        self.watcher = MultiFolderWatcher(
            dirs,
            on_file=self._on_watched_file,
            interval=float(self.settings.get("watch_interval", 5.0)),
            stable_seconds=float(self.settings.get("stable_seconds", 3.0)),
            recursive=bool(self.settings.get("recursive", False)),
            excludes=exc,
        )"""

code = re.sub(target, new_target, code)

# Fix _manual_rescan
target2 = r"""        exc = self.settings.get\("exclude_dirs", \[\]\)
        for folder in self.input_dirs\(\):
            for f in list_pdfs\(Path\(folder\),
                               self.settings.get\("recursive", False\), exc\):"""

new2 = """        exc = list(self.settings.get("exclude_dirs", []))
        out_dir = self.settings.get("output_dir")
        if out_dir:
            exc.append(out_dir)
        for folder in self.input_dirs():
            for f in list_pdfs(Path(folder),
                               self.settings.get("recursive", False), exc):"""

code = re.sub(target2, new2, code)

# Fix rescan_after_learn
target3 = r"""        exc = self.settings.get\("exclude_dirs", \[\]\)
        for folder in self.input_dirs\(\):
            for f in list_pdfs\(Path\(folder\),
                               self.settings.get\("recursive", False\), exc\):"""

code = re.sub(target3, new2, code)

# Fix command line handling
target4 = r"""    files = list_pdfs\(indir, bool\(settings.get\("recursive", False\)\), excludes\)"""
new4 = """    out_dir = settings.get("output_dir")
    if out_dir:
        excludes = list(excludes or [])
        excludes.append(out_dir)
    files = list_pdfs(indir, bool(settings.get("recursive", False)), excludes)"""
code = re.sub(target4, new4, code)

with open("pdfsorter.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Excludes patched!")

