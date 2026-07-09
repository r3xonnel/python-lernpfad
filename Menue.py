print("Hallo und Herzlich willkommen zu diesem Menü")
print("Bitte wählen Sie eine der folgenden Optionen aus:")
print("1. Option 1")
print("2. Option 2")
print("3. Option 3")
print("q. Beenden")
print()

Fehlerzähler = 0 #Zähler darf nicht in der schleife drin stehen!

while True:
    Bestellung = input("Was wählen sie?")
    if Bestellung == "1":
        print("Sie haben Option 1 gewählt.")
    elif Bestellung == "2":
        print("Sie haben Option 2 gewählt.")
    elif Bestellung == "3":
        print("Sie haben Option 3 gewählt.")
    elif Bestellung == "q":
        print("Vielen Dank für die Nutzung des Menüs. Auf Wiedersehen!")
        print("Sie haben insgesamt",Fehlerzähler,"Falsche eingaben gemacht.")
        break
    else:
        print("Ungültige Eingabe. Bitte wählen Sie eine gültige Option aus.")
        Fehlerzähler = Fehlerzähler + 1
        continue
    