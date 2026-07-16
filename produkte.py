import json 
import csv


produkte = [{"name": "Kaffe", "preis": 5},
            {"name": "Eier", "preis": 4},
            {"name": "Milch", "preis": 1.5},
            {"name": "Zelt", "preis": 35},
            {"name": "Hose", "preis": 15}]



with open("produkte.json", "w") as f:
    json.dump(produkte, f, indent=2)
with open("produkte.json") as f:
    geladen = json.load(f)

with open("produkte.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "preis"])
    writer.writeheader()
    writer.writerows(geladen)

preissumme = 0.0
with open("produkte.csv", "r" ) as f:
    reader = csv.DictReader(f)
    for zeile in reader:
        preissumme = preissumme + float(zeile["preis"])

print(geladen)
print(preissumme)