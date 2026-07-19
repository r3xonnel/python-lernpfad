class LoginWaechter:
    def __init__(self):
       self.anmeldeversuche = []
       
    def versuch_hinzufuegen(self, benutzername, dauer: int):
        self.anmeldeversuche.append({"Benutzername": benutzername, "Anmeldedauer": int(dauer)})
    
    def gesamtdauer(self):
        dauer_gesamt = 0
        for versuch in self.anmeldeversuche:
            dauer_gesamt = versuch["Anmeldedauer"] + dauer_gesamt
        return dauer_gesamt
    
    def haeufigster_benutzer(self):
        zaehler = {}
        for dic in self.anmeldeversuche:
            zaehler[dic["Benutzername"]] = zaehler.get(dic["Benutzername"], 0) +1
        
        hoester_nutzer = sorted(zaehler.items(), reverse=True, key=lambda paar: paar[1])
        nur_hoester_nutzer = hoester_nutzer[0]
        return nur_hoester_nutzer[0]

    
    def __str__(self):
        return(f"Wächter: {len(self.anmeldeversuche)} Versuche, {self.gesamtdauer()} ms Gesamt")


w = LoginWaechter()
w.versuch_hinzufuegen("root", "120")
w.versuch_hinzufuegen("admin", "45")
w.versuch_hinzufuegen("root", "300")

print(w.gesamtdauer())
print(w.haeufigster_benutzer()) 
print(w)



        

