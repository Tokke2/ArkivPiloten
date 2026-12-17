# The user's input again: "scannar ej igenom exportmappen?"
# Is it possible the user exported an archive, but it did not include PDFs in SUBFOLDERS of their archive?
# In python 3, `Path().rglob("*.pdf")` definitely recursively lists all PDFs in all subdirectories of `Path()`.
# Wait, let's look at `pdfs = sorted(p for p in Path(output_root).rglob("*") if p.is_file() and p.suffix.lower() == ".pdf")` again.
# This scans the FULL tree of `output_root` (the archive). So if their archive is sorted into subfolders, it WILL find them.
# BUT wait! What if the user is asking about the INCOMING folder?
# "När jag klickar på Exportera... så skannas inte exportmappen?"
# "scannar ej igenom exportmappen?"
# Does the user refer to the `exports` folder for RULES?
# There is a button: "Exportera regler..." and "Importera regler..."
# If they put a rule file in the `exports` folder, it does not "scan" it for imports. The import dialog opens.
# Could the user mean: "I put files in the folder I exported to, and the program doesn't scan them?"
# Or: "The export function doesn't scan through the folder I am exporting to?"
# If they export the archive, it takes all PDFs in `output_dir` and copies them to the `dest_dir`.
# If they think the program is supposed to SCAN the export folder (e.g. they put PDFs there they want to sort), they should add it as an input folder.
