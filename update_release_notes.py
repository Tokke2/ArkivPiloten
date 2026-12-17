import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""Buggfix: Inläsning av osorterade filer skannar inte felaktigt utmappen

Om administratören har pekat inmappen mot en rotkatalog, kommer nu metoden `all_input_files` (som t.ex. används vid Starta skanning manuellt och vid app-start) att garanterat respektera att Arkivmappen (`output_dir`) ligger i undantagslistan. Utmappen läggs nu dynamiskt till som exkludering oavsett inställning, för att 100% säkert förhindra loopar där sorterade dokument återigen sugs in i systemet.

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)
