class LogZeile:
    def __init__(self, ip, status, dauer):
        self.ip = ip
        self.status = status
        self.dauer = int(dauer)

    def gefaerlich(self):
        if self.status == "FAIL":
            return True
        if self.status == "OK":
            return False
        else:
            raise ValueError("Unbekannter Status")
    def __str__(self):
        return (f"Die ip adresse: {self.ip} hat eine anmeldedauer von {self.dauer} ms")
    
class LogAnalyse:
    def __init__(self):
        self.zeilen = []

    def hinzufuegen(self, Logzeile):
        self.zeilen.append(Logzeile)

    def verdaechtige_ips(self):
        gefaerliche_ip_liste ={}
        for zeile in self.zeilen:
            if zeile.gefaerlich():
                gefaerliche_ip_liste[zeile.ip] = gefaerliche_ip_liste.get(zeile.ip, 0) +1
        kritisch = [ip for ip, anzahl in gefaerliche_ip_liste.items() if anzahl >= 3]
        return kritisch
    
    def durchschnittsdauer(self):
        gesamtdauer = 0
        for zeile in self.zeilen:
            gesamtdauer = gesamtdauer + zeile.dauer
        
        ddauer = gesamtdauer / len(self.zeilen)
        return ddauer
    
    def __str__(self):
        return (f"Die Loganalyse besagt das von den {len(self.zeilen)} gegebenen  zeilen {len(self.verdaechtige_ips())} eine ip adresse kritisch zu betrachten ist/sind ")

a = LogAnalyse()
a.hinzufuegen(LogZeile("10.0.0.1", "FAIL", "100"))
a.hinzufuegen(LogZeile("10.0.0.1", "FAIL", "200"))
a.hinzufuegen(LogZeile("10.0.0.1", "FAIL", "150"))
a.hinzufuegen(LogZeile("10.0.0.1", "OK", "120"))
a.hinzufuegen(LogZeile("10.0.0.2", "FAIL", "300"))
a.hinzufuegen(LogZeile("10.0.0.2", "FAIL", "50"))
a.hinzufuegen(LogZeile("10.0.0.3", "OK", "80"))
print(a.verdaechtige_ips())
print(a.durchschnittsdauer())
print(a)
print(LogZeile("1.2.3.4", "OK", "99"))
print(LogZeile("1.2.3.4", "WARN", "99").gefaerlich())