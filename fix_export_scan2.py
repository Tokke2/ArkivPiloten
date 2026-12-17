import re

with open("pdfsorter.py", "r", encoding="utf-8") as f:
    code = f.read()

# Let's ensure that export ignores the input_dirs completely, or checks if the 
# question refers to the export output folder being scanned by the archiver
# Wait, "scannar ej igenom exportmappen?" = "Does not scan through the export folder?"
# Could it be that the archiver scans its own exported output folder and thus creates duplicates if input_dirs or exclude_dirs isn't used properly? Or the export folder is somehow scanned by the main watch loop? 

