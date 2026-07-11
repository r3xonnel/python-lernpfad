def rabatt_anwenden(preis, rabatt_prozent: float):
    rabatt_prozent = (100 - rabatt_prozent) * 0.01
    return preis * rabatt_prozent


Grundpreis = float(input("Wie hoch ist der Originalpreis? "))
Rabatt = float(input("Wie hoch ist ihr Rabatt? "))
Ergebnis = rabatt_anwenden(Grundpreis, Rabatt)

if Rabatt <= 30:
    print(f"Sie zahlen nun nurnoch {Ergebnis} Euro")
else:
    print("Dieser Rabatt steht ihnen nicht zur verfügung")
    print("Bitte versuchen sie einen anderen Rabatt")
    
