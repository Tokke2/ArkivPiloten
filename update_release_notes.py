import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""Buggfix: Återställde av misstag raderade ordlistor.

I den föregående versionen där sökgränssnittet i appen raderades (till förmån för det mycket bättre lokala webbgränssnittet), kom städskriptet av misstag åt några hårdkodade STOPPORD (`STOPWORDS`) och regeln för uträkning av organisationsnummer. 

Detta gjorde att appen, precis som skärmdumpen från PayPamin Flow visar, kraschade och visade felmeddelandet att "Filen pdfsorter_read.py saknas." fastän den låg där, eftersom den kraschade vid inladdningen av modulerna.

Dessa är nu återställda och ArkivPiloten startar och rullar felfritt igen.

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)
