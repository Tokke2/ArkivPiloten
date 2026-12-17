# The user's input: "scannar ej igenom exportmappen?"
# Translation: "doesn't it scan through the export folder?" or "why doesn't it scan the export folder?"
# What is the "export folder"?
# In Swedish, "exportmappen" could mean:
# 1. The destination folder we export TO (dest_dir).
# 2. The source folder we export FROM (output_root, the archive folder).
# 3. The rule-export folder (`exports/`).
# 4. In `pdfsorter_system.py`: `export_year_archive`
# If they mean "why doesn't the background watcher scan the export folder?", maybe they configured the watcher to scan `C:/Export` and it ignores it?
# Wait! In `list_pdfs`, do we ignore folders with "Export" in them?
