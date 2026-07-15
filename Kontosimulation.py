class Konto:
    def __init__(self, name, kontostand: float = 0, transaktionen = None):
        self.name = name
        self.kontostand = kontostand
        self.transaktionen = transaktionen if transaktionen is not None else []

    def einzahlen(self, betrag):
        if betrag < 0:
             raise ValueError("Betrag darf nicht negativ sein")
        else:
            self.kontostand += betrag
            self.transaktionen.append(f"Einzahlung: {betrag}")

    def abheben(self, betrag):
            if betrag < 0:
                 raise ValueError("Betrag darf nicht negativ sein")
            elif betrag <= self.kontostand:
                self.kontostand -= betrag
                self.transaktionen.append(f"Auszahlung: -{betrag}")
            else:
                print("Das überziehen eines Kontos ist nicht möglich")

    
a = Konto("Lennox", 2000)

a.einzahlen(200)
a.abheben(300)

print(a.name, a.kontostand, a.transaktionen)

b = Konto("Josi", 10000)

b.einzahlen(5000)
b.abheben(2000)

print(b.name, b.kontostand, b.transaktionen)
