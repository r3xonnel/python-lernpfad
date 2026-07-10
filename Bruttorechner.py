def brutto(netto:float, mwst:float = 0.19) -> float:
    return round((netto * mwst) + netto, 2)

netto = float(input("Wie hoch ist ihr nettobetrag? "))
ergebnis1 = brutto(netto)
ergebnis2 = brutto(netto, float(0.07))
ergebnis3 = brutto(netto, float(0.6789))
print(f"Der Bruttopreis beträgt: {ergebnis1}, {ergebnis2},{ergebnis3}")
