class BruteForceWaechter:
    def __init__(self):
        self.ip_liste = []
    
    def fehlversuch(self, ip):
        self.ip_liste.append(ip)
    
    def blockieren(self):
        kritische_liste = {}
        for ip in self.ip_liste:
            kritische_liste[ip] = kritische_liste.get(ip, 0) +1
        kritisch = [ip for ip, anzahl in kritische_liste.items() if anzahl >= 3]
        return kritisch
    def unter_angriff(self):
        if len(self.ip_liste) > 5:
            return True
        else:
            return False

    def __str__(self):
        return f"Die anzahl der gesammten Fehlversuche beträgt {len(self.ip_liste)}"


w2 = BruteForceWaechter()
for _ in range(5):
    w2.fehlversuch("10.0.0.9")
print(w2.unter_angriff())