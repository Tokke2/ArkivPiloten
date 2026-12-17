# The user's query: "scannar ej igenom exportmappen?"
# "It doesn't scan through the export folder?"
# Is it possible they are talking about the export folder when performing an export?
# "När jag gör en export, scannar den ej igenom exportmappen?"
# No, "När jag gör en export, scannar den ej igenom [min arkivmapp / undermappar]"?
# Ah! "scannar ej igenom exportmappen?" could mean "The archiver isn't scanning the *exported* folder for the files to export?" No.
# If they selected the root of their archive as the output_dir, but the export_year_archive function did not find anything.
# Why wouldn't export_year_archive find anything?
# Wait! In export_year_archive:
# pdfs = sorted(p for p in Path(output_root).rglob("*") if p.is_file() and p.suffix.lower() == ".pdf")
# This DOES scan through subdirectories recursively because `rglob` is used.
# BUT wait! `dest_dir` is where it EXPORTS TO. `output_root` is where it EXPORTS FROM.
# The user's prompt: "scannar ej igenom exportmappen?"
# Does `rglob` skip certain directories? No, not unless we do it explicitly.
# Wait, what if the user expects it to scan their `input_dir` and EXPORT those?
# No, the export function exports the archive (output_dir).
# Wait, what if they meant "It doesn't scan through the export folder [to read them]?" 
# Maybe they placed some PDFs in the export folder and the program ignores them?
