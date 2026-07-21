import re

def Log_zeile(Logzeile):

    ip = re.findall(r"(\d+[.]\d+[.]\d+[.]\d+)", Logzeile)
    user = re.findall(r"user=(\w+)", Logzeile)
    status = re.findall(r"(FAILED|OK)", Logzeile)
    Datum = re.findall(r"(\d{4}-\d{2}-\d{2})",Logzeile)
    a = ip[0]
    b = user[0]
    c = status[0]
    d = Datum[0] 

    infos = (a, b, c, d)
    return infos

class LogEintrag:
    def __init__(self, ip, user, status, datum):
        self.ip = ip
        self.user = user
        self.status = status
        self.datum = datum
    
    def __str__(self):
            return (f"User: {self.user} , IP: {self.ip} , Status: {self.status} , Datum: {self.datum}")
    

a = LogEintrag(*Log_zeile("2026-07-21 14:32:07 FAILED user=admin ip=192.168.1.50"))
print(a)

