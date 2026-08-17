import json
import re

class Kontakt:
    def __init__(self, name, Email, Tnummer):
        self.name = name
        self.Email = Email
        self.Tnummer = Tnummer


kontaktliste = []
try:
    with open("kontaktliste.json", "r") as datei:
            kontaktliste = json.load(datei)
except FileNotFoundError:
        kontaktliste = []

def kontakt_hinzufuegen():
        neu_kontakt = {}
        name = input("Wie ist der name ")
        neu_kontakt({"name": name})
        Tnummer = input("Wie lautet die telefonnummer")
        neu_kontakt({"Tnummer": Tnummer})
        while True:
            Email = input("Wie lautet die Email adresse ")
            if re.fullmatch(r"(\w+[@]\w+[.]\w+)", Email):
                neu_kontakt({"Email": Email})
                kontaktliste.append(Kontakt(neu_kontakt))
            else:
                print("Das ist keine richtige Email")
                continue



kontakt_hinzufuegen()