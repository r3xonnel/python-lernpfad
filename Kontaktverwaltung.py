import json
import re

class Kontakt:
    def __init__(self, name, email, tnummer):
        self.name = name
        self.email = email
        self.tnummer = tnummer
    def __str__(self):
        return(f"Name: {self.name} --- E-Mail: {self.email} --- Telefonnummer: {self.tnummer}")

try:
    with open("kontaktliste.json","r") as datei:
        kontakt_liste = json.load(datei)
except FileNotFoundError:
    kontakt_liste = []

def kontakt_hinzufuegen():
    neu_kontakt = {}
    while True:
        name = input("Wie lautet der Name?")
        if re.fullmatch(r"(\w+)", name):
            neu_kontakt["name"] = name
            break
        else:
            print("Das ist kein richtiger name")
            continue

    while True:
        email = input("Wie lautet die E-mail ?")
        if re.fullmatch(r"(\w+[@]\w+[.]\w+)", email):
            neu_kontakt["email"] = email
            break
        else:
            print("Das ist keine richtige Email adresse")
            continue

    while True:
        tnummer = input("Wie lautet die Telefonnummer?")
        if re.fullmatch(r"(\+?\d+)", tnummer):
            neu_kontakt["tnummer"] = tnummer
            break
        else:
            print("Das ist keine richtige telfonnummer")
            continue

    kontakt_liste.append(neu_kontakt)
    with open("kontaktliste.json", "w") as datei:
        json.dump(kontakt_liste, datei)


def kontaktliste_anzeigen():
    try:
        with open("kontaktliste.json","r") as datei:
            kontakt_liste = json.load(datei)
    except FileNotFoundError:
        kontakt_liste = []

    for i, kontakt in enumerate(kontakt_liste):
        a = Kontakt(kontakt["name"], kontakt["email"], kontakt["tnummer"])
        print(f"{i+1}) {a}")

def Menue():
    while True:
        print("Herzlich willkommen zum menue")
        print("1) Kontakt Hinzufügen")
        print("2) Kontakte anzeigen")
        print("3) beenden")
        wahl = input("Welche option wählen sie?")
        if wahl == "1":
            kontakt_hinzufuegen()
        elif wahl == "2":
            kontaktliste_anzeigen()
        elif wahl == "3":
            break
        else:
            print("Wählen sie eine der genannten optionen")

    

Menue()
