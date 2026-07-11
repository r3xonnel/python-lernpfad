def brutto(netto:float, mwst:float = 0.19) -> float:
    return round((netto * mwst) + netto, 2)

Fehlerzähler = 0

while True:
    if Fehlerzähler >= 3:
        print("Sie haben zu viele falsche angaben gemacht!")
        break
    try:
        netto = float(input("Wie hoch ist ihr nettobetrag? "))
        ergebnis1 = brutto(netto)
        ergebnis2 = brutto(netto, 0.07)
        ergebnis3 = brutto(netto, 0.6789)
        print(f"Der Bruttopreis beträgt: {ergebnis1}, {ergebnis2},{ergebnis3}")
        break
    except ValueError:
        print("Das war keine gültige eingabe")
        Fehlerzähler = Fehlerzähler + 1
        continue

