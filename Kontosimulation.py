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

class Sparkonto(Konto):
     def __init__(self, name, kontostand = 0, transaktionen=None):
          super().__init__(name, kontostand, transaktionen)   #ruft hier den Konto-Konstruktor auf, damit name/kontostand/transaktionen gesetzt werden, ohne den Code aus Konto hier zu duplizieren
     def zinsen_gutschreiben(self, zinssatzt:float = 0.07):
          self.kontostand = (self.kontostand * zinssatzt) + self.kontostand
     def __str__(self):
          return(f"Sparkonto von {self.name}: {self.kontostand:.2f} €")
          
          
     
    
#a = Konto("Lennox", 2000)

#a.einzahlen(200)
#a.abheben(300)

#print(a.name, a.kontostand, a.transaktionen)

#b = Konto("Josi", 10000)

#b.einzahlen(5000)
#b.abheben(2000)

#print(b.name, b.kontostand, b.transaktionen)

c = Sparkonto("Lennox", 200)

c.zinsen_gutschreiben()
print(c.name, c.kontostand)
print(c)