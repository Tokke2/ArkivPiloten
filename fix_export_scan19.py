# If the user asks: "scannar ej igenom exportmappen?"
# "Does it not scan through the export folder?"
# Is there a known issue with `MultiFolderWatcher` watching `output_root`?
# Wait! I found `output_dir` in `input_dirs` logic? No.
# If they say "exportmappen", maybe they literally mean they expect the `export_year_archive` function to scan their archive for PDF files to export, but it doesn't?
# It *does* use `pdfs = sorted(p for p in Path(output_root).rglob("*") if p.is_file() and p.suffix.lower() == ".pdf")` which works perfectly.
# Is it possible that the exported archive itself is NOT scanned by the regular system? Yes, it shouldn't be.
# What if the user exported, then looked at the exported folder, and expected it to be "scanned" in some other way?

# Let's write a small script that tests `export_year_archive` on their machine just in case.
# If the user complains about "scannar ej igenom exportmappen", let's ask for a clarification but first double check the export code:
# `pdfs = sorted(p for p in Path(output_root).rglob("*") if p.is_file() and p.suffix.lower() == ".pdf")`
# That works perfectly on Windows and Linux.
# Oh! Wait! Did the user try to use the "Exportera årsarkiv..." and it didn't find any files?
# What if `output_root` points to a path like `D:\Arkiv` but the files are in `D:\Arkiv\2026\Faktura`?
# `rglob("*")` WILL find them because it's recursive.

# Wait, the user might mean "Does it not scan through the export folder [to find files to sort]?"
# "Ah, it doesn't scan the export folder?"
# Yes! `MultiFolderWatcher` watches the `input_dirs`. The `output_dir` (which some users might call the "export folder" if they think they are "exporting" to it) is NOT watched by the watcher!
# Wait, if they call the `output_dir` the "exportmapp", and they placed files manually into it, ArkivPiloten will NOT scan them to sort them, because ArkivPiloten only sorts files in the IN-mapp (`input_dir`).
# Is that what they mean? "Does it not scan through the export folder?"
# Yes, "export folder" = `output_dir` = the sorted archive.
# If they placed files directly into the sorted archive (output_dir), it will not scan them. It only scans the `input_dirs`.
