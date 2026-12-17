import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""Ny funktion: Dra-och-släpp (Drag & Drop) 📂

För att minska antalet klick när du laddar ner fakturor från mailen eller webben har vi nu adderat systemstöd för "Drag & Drop".
Du kan nu markera en eller flera PDF-filer varsomhelst på datorn (Skrivbordet, i mejlklienten, i en nedladdningsmapp) och dra dem direkt in i ArkivPilotens fönster.

Appen kopierar då automatiskt filerna till din inställda "Inmapp" och påbörjar sorteringen och scanningen omedelbart, utan att du behöver navigera runt i Windows Utforskaren.

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)
