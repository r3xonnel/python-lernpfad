import json

try:
    with open("aufgaben.json", "r") as datei:
        aufgaben = json.load(datei)
except FileNotFoundError:
    aufgaben = []

def aufgabe_hinzufuegen(aufgaben: list, text:str) -> None:
    aufgaben.append({"Aufgabe": text, "Status":"nicht erledigt"})
    with open("aufgaben.json", "w") as datei:
        json.dump(aufgaben, datei)
def aufgaben_anzeigen(aufgaben:list) -> None:
    if not aufgaben:
            print("Die liste ist leer")
    else:
        for i, aufgabe in enumerate(aufgaben):
            print(i + 1,".",aufgabe["Aufgabe"],"---", aufgabe["Status"])

def aufgabe_erledigt(aufgaben: list, index: int) -> None:
    aufgaben[index]["Status"] = "erledigt"
    with open("aufgaben.json", "w") as datei:
        json.dump(aufgaben, datei)

while True:
    print("---Task Manager---")
    print("1) Aufgabe Hinzufügen")
    print("2) Aufgaben anzeigen")
    print("3) beenden")
    print("4) Aufgabe erledigt markieren")

    wahl = input("Deine Wahl? ")
    if wahl == "1":
        aufgabe_hinzufuegen(aufgaben, input("Welche Aufgabe möchten sie hinzufügen? "))
    elif wahl == "2":
       aufgaben_anzeigen(aufgaben)
    elif wahl == "3":
        print("Auf Wiedersehen")
        break
    elif wahl == "4":
        try:
            aufgaben_anzeigen(aufgaben)
            nummer = int(input("Welche Aufgabe haben sie erledigt"))
            aufgabe_erledigt(aufgaben, nummer -1)
        except ValueError:
            print("Du sollst eine nummer eintppen und keine buchstaben")
        except IndexError:
            print("Gib eine Nummer an die auch existiert")
    else:
        print("Ungültige eingabe!")
        print("Wählen sie eine der genannten optionen(1, 2, 3)")
        
