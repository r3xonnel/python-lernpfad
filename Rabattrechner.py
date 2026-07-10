def endpreis(preis: float, rabatt: float = 0.10) -> float:
    return round(preis - (preis * rabatt), 2)

Grundpreis = float(input("Wiehoch ist der originalpreis? "))
Reduzierterpreis = endpreis(Grundpreis)
Sale = endpreis(Grundpreis, 0.50)
Verarsche = endpreis(Grundpreis, 0.0)

Preise = [Grundpreis, Reduzierterpreis, Sale, Verarsche]
for Preis in Preise:
    print(Preis)
