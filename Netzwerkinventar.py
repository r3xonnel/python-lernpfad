class Geraet:
    def __init__(self, name, ip, ports = None):
            self.name = name
            self.ip = ip
            self.ports = [int(x) for x in ports] if ports is not None else []
    def bewertung(self):
            for port in self.ports:
                if port == 21:
                     return True
                elif port == 23:
                      return True
            return False

    def __str__(self):
            
            if self.bewertung():
                variable = "Verdaechtig"
            else:
                variable = "nicht Verdaechtig"
            
            return(f"Name: {self.name}, ip: {self.ip}, ports: {self.ports}, Verdaechtig: {variable}")

class Netzwerk:
        def __init__(self):
            self.geraete_liste = []

        def hinzufuegen(self, a):
            self.geraete_liste.append(a)
        
        def riskante(self):
            riskante_geraete_liste = []
            for geraet in self.geraete_liste:
                    if geraet.bewertung():
                          riskante_geraete_liste.append(geraet)
            return riskante_geraete_liste

        def ports_gesamt(self):
            gesamt_ports = 0
            for port in self.geraete_liste:
                    gesamt_ports = gesamt_ports + len(port.ports)
            return gesamt_ports
        
        def __str__(self):
              return(f"Das netzwerk hat {len(self.geraete_liste)} Geräte mit sich verbunden")
                    
                          
n = Netzwerk()
n.hinzufuegen(Geraet("Router", "192.168.0.1", ["21", "80", "443"]))
n.hinzufuegen(Geraet("Laptop", "192.168.0.22", ["443"]))
n.hinzufuegen(Geraet("NAS", "192.168.0.50", ["23", "80"]))

for geraet in n.riskante():
    print(geraet)
print(n.ports_gesamt())
print(n)






        