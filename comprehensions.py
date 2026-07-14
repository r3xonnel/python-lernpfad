umsaetze = [90, 150, 40, 220, 175, 60]
monate = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun"]

hohe_umsaetze = [x for x in umsaetze if x > 100]
print("hohe umsatze:", hohe_umsaetze)

umsatz_dict = {i : x for i, x in enumerate(umsaetze)}
print("Umsatz dictonary:", umsatz_dict)

letzte_drei = umsaetze[-3:]
print("letzte drei:", letzte_drei)

bericht = [{"Monat": m, "Umsatz": x} for m, x in zip(monate, umsaetze) ]
print(bericht)