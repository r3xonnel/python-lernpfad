import logging
logging.basicConfig(level=logging.WARNING)

def durchschnitt(zahlen):
    summe = 0
    for z in zahlen:
        summe = summe + z   
        logging.debug(summe) 
    return summe / len(zahlen)

umsaetze = [90, 150, 40, 220]
print("Durchschnitt:", durchschnitt(umsaetze))