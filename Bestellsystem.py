import json
import csv


class Gericht:
    def __init__(self, name, preis:float ):
        self.name = name
        self.preis = preis

    def __str__(self):
        return(f"Gericht:{self.name} kostet {self.preis}")

class Kasse:
    def __init__(self):
        self.gerichte = []
        self.bestellte_gerichte = []
        try:
            with open("menue.json", "r") as karte:
                rohdaten = json.load(karte)
        except FileNotFoundError:
            rohdaten = []

        for dic in rohdaten:
            self.gerichte.append(Gericht(dic["Essen"], dic["Preis"]))
    
    def menue_anzeigen(self):
        for i, essen in enumerate(self.gerichte):
            print(f"{i})Gericht: {essen.name} --- Preis: {essen.preis} Euro")
    
    def aufnehmen(self):
        while True:
            try:
                zahl = int(input("Wählen sie bitte eine nummer "))
                self.bestellte_gerichte.append(self.gerichte[zahl])
                antwort = input("Wollen sie etwas weiteres bestellen? (Ja/Nein)")
            except (ValueError, IndexError):
                print("Das war keine gültige nummer")
                continue
            if antwort.lower() == "ja":
                continue
            elif antwort.lower() == "nein":
                print("Ihre Bestellung wird verarbeitet")
                break
            else:
                print("Ungültige Eingabe")

class Bestellung:
    def __init__(self, gerichte):
        self.gerichte = gerichte
        self.summe =  0
        for essen in gerichte:
            self.summe = essen.preis + self.summe
    
    def __str__(self):
        namen = [essen.name for essen in self.gerichte]

        return(f"Bestellung: {", ".join(namen)} --- Summe:{self.summe}")

    def bestellung_exportieren(self):
        with open("bestellung.csv","w") as f:
            writer = csv.DictWriter(f, fieldnames=["Gericht", "Preis"])
            writer.writeheader()
            for essen in self.gerichte:
                writer.writerow({"Gericht": essen.name, "Preis": essen.preis})
            writer.writerow({"Gericht": "Insgesamt", "Preis" : self.summe})


a = Kasse()
a.menue_anzeigen()
a.aufnehmen()
b = Bestellung(a.bestellte_gerichte)
print(b)
b.bestellung_exportieren()