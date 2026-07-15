from pathlib import Path
from datetime import datetime



ordner = Path(".")
sortierte_liste = sorted(ordner.glob("*.py"), reverse=True, key=lambda datei: datei.stat().st_mtime)
gesamt_byte = int(0)

for datei in sortierte_liste:
    zeitpunkt = datetime.fromtimestamp(datei.stat().st_mtime)
    gesamt_byte = gesamt_byte + int(datei.stat().st_size)
    print(datei.name,"---",zeitpunkt.strftime("%d.%m.%Y"))

print(f"Die gesamtgröße aller datein im ordner beträgt {gesamt_byte/1000}kb")
