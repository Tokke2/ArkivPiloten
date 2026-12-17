import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""Ny funktion: PDF-Saxen ✂️

Du behöver aldrig mer använda externa program för att dela upp en dokumentskanning. 

ArkivPiloten har redan varnat om den anar att en PDF i granskningskön rymmer flera fakturor. Nu kan du markera en fil i granskningskön, högerklicka och välja **"Dela upp filen (PDF-Saxen)..."**. En dialogruta öppnas där du enkelt kan kryssa för exakt efter vilka sidor dokumentet ska klippas av.

Appen känner automatiskt av filens innehåll och **förbockar de klipp-punkter** där den via sin layout- och sidfotsanalys listat ut att ett nytt dokument påbörjas (den s.k. dokument-brytaren). Efter klick på "Klipp isär" ersätts PDF:en direkt av de nya, separata filerna och sorteringen körs om! 

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)
