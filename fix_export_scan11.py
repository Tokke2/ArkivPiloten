# The user complains: "scannar ej igenom exportmappen?"
# "Does not scan the export folder?"
# What is the "export folder"? The folder created by the export function.
# Wait, maybe they mean the *output* folder (the archive)?
# In Swedish, "exportmappen" usually translates to "the export folder".
# Maybe they placed some PDFs in the folder they selected for "Exportera årsarkiv..." and wondered why the app didn't scan them?
# Or perhaps the function `export_year_archive()` only copies the files but *fails* to scan the output_dir correctly because of symlinks or hidden files?
# Or maybe the watcher avoids the export folder explicitly because it creates an infinite loop if the export folder is inside the watch folder? Wait, the watcher DOES NOT exclude the export folder by default!
# Oh, in my `_start_watch` check:
# if `ArkivPiloten-Export` is created, the watcher will scan it if it's inside `input_dirs`.
# BUT they said it DOES NOT scan it. "scannar ej igenom exportmappen?"
