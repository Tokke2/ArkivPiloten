import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""Ny funktion: Zooma in i förhandsgranskningen 🔍

Ibland skannas ett finstilt kvitto eller en krånglig faktura, och den normala förhandsgranskningsrutan gör det svårt att tyda texten.

Nu är hela förhandsvisningen i granskningskön interaktiv!
* Du kan klicka på de nya `🔍+` och `🔍-` knapparna under bilden för att zooma in upp till 500% utan att bilden blir onödigt pixlig (vi använder ett högkvalitativt Lanczos-filter för att bibehålla textskärpan).
* Ännu smidigare: Håll nere **Ctrl** på tangentbordet och snurra på **mushjulet** för att zooma in och ut precis som du är van vid från andra program.
* När du zoomar in så att bilden blir större än fönstret dyker rullningslister upp automatiskt, och alla funktioner för att markera egna mallar fungerar självklart precis som förut även när bilden är zoomad.

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)
