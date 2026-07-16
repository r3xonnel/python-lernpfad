import json
import csv

class produktkatalog:
    def __init__(self, dateiname="katalog.json", produkte = None):
        self.dateiname = dateiname
        self.produkte = produkte if produkte is not None else []
        try:
            with open("katalog.json", "r") as datei:
                self.produkte = json.load(datei)
        except (FileNotFoundError, json.decoder.JSONDecodeError):
            self.produkte = []

    def produkt_hinzufuegen(self, neues_produkt, preis:float):
        if preis < 0:
            raise ValueError("Preis darf nicht negativ sein")
        else:
            self.produkte.append({"produkt": neues_produkt, "preis": preis})
            with open("katalog.json", "w") as datei:
                json.dump(self.produkte, datei)
    
    def katalog_exportieren(self):
         with open("csv.katalog", "w", newline="") as f:
              writer = csv.DictWriter(f, fieldnames=["produkt", "preis"])
              writer.writeheader()
              writer.writerows(self.produkte)

    def katalog_gesamtwert(self):
        gesamtwert = 0
        for anzahl in self.produkte:
            gesamtwert = gesamtwert + float(anzahl["preis"])
        return(gesamtwert)

    def __str__(self):
        return(f"Katalog mit {len(self.produkte)} Produkten, Gesamtwert {self.katalog_gesamtwert():.2f} €")


katalog = produktkatalog()
katalog.produkt_hinzufuegen("Kaffee", 5)
katalog.produkt_hinzufuegen("Tee", 3.5)
katalog.katalog_exportieren()
print(katalog)

katalog.produkt_hinzufuegen("Fehlerprodukt", -10)
