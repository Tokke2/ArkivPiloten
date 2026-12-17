import sys
import json
import os

with open("dist/BUILD-MANIFEST.json", "r") as f:
    manifest_data = f.read()

notes = f"""Säkerhetsfunktion: Endast administratör kan skanna arkivmappen 🔒

Som en konsekvens av buggfixen för att förhindra oändliga loopar vägrade ArkivPiloten att någonsin skanna filer som låg inuti utmappen (Arkivet). Detta ställde till det för dem som faktiskt ville rensa eller skanna om filer där inne på egen begäran.

Därför har det nu lagts till en dedikerad inställning under fliken **Avancerat (Rådata)** -> **System**. Genom att kryssa i _"Tillåt omskanning av Arkivmappen (Endast Administratör)"_ så låser appen tillfälligt upp utmappen så att filerna inuti återigen kan behandlas av motorn. Utan denna ruta ibockad är arkivmappen annars totalt fredad från all automatisk hantering.

<!-- ARKIVPILOTEN_BUILD_MANIFEST_BEGIN
{manifest_data}
ARKIVPILOTEN_BUILD_MANIFEST_END -->"""

with open("dist/notes.md", "w") as f:
    f.write(notes)
