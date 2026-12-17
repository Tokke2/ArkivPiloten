import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""Djupsökning direkt i din export!

När du exporterar ditt arkiv via fliken **Start -> Exportera årsarkiv...** så bygger nu ArkivPiloten in en blixtsnabb, helt lokal sökmotor direkt i den skapade `index.html`-filen (Offline Mini-Google). Du kan nu dubbelklicka på filen och söka igenom innehållet i tusentals fakturor och kvitton på bråkdelen av en sekund, helt utan att ha ArkivPiloten igång.

Nyheten stödjer även filtreringssyntax!
Prova att skriva: `innehåll:skruvdragare år:2024` eller `namn:telia faktura` för att hitta exakt det du letar efter.

*(Mindre fix: Inställningsfliken kan nu återigen skrollas smidigt med mushjulet även när rullgardinsmenyer ligger under pekaren.)*

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)
