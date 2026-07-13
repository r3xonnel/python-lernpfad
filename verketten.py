def brutto(netto:float, mwst:float = 0.19) -> float:
    return round((netto * mwst) + netto, 2)

def rabatt(preis: float, rabatt: float) -> float:
    return round(preis - (preis * rabatt), 2)

preis = float(input("Wie hoch ist ihr Nettopreis? "))
rabatt_prozent = float(input("Wie hoch ist ihr rabatt? "))

rabatt_prozent = rabatt_prozent * 0.01
zwischenwert = rabatt(preis, rabatt_prozent)   # Rabatt zuerst auf den Nettopreis
endpreis = brutto(zwischenwert)    # danach MwSt. auf den rabattierten Preis


print(f"Ihr endpreis ist: {endpreis}")

