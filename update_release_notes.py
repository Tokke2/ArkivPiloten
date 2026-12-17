import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""UX-justering: Hela innehållet i flikarna rullar nu vertikalt 📜

Istället för att bara tabellerna eller listorna inuti varje flik gick att skrolla (medan rubriker låg fast), är nu varenda flik ("Start", "Granska", "Kategorier" m.m.) helt och hållet ombyggd för att rulla upp och ner precis som en vanlig webbsida. Detta gör att ArkivPiloten fungerar ännu bättre och känns rymligare, särskilt om man använder datorer med väldigt små skärmar eller skalar upp gränssnittet kraftigt.

(Observera: Skrollning MELLAN flikarna genom att snurra på mushjulet över själva flikraden stängdes av igen i denna uppdatering, så att ett klick alltid krävs, för att förhindra att man oavsiktligt byter flik.)

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)
