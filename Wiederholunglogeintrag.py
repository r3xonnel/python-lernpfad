import re


Logzeile = "2026-08-19 08:42:13 user=lennox ip=192.168.1.42 status=FAILED"

class LogEintrag:
    def __init__(self, datum, user, ip, status):
        self.datum = datum
        self.user = user
        self.ip = ip
        self.status = status

    def __str__(self):
        return(f"Datum: {self.datum}, User: {self.user}, IP: {self.ip}, Status: {self.status}")


datum = re.findall(r"\d{4}[-]\d{2}[-]\d{2}", Logzeile)
user = re.findall(r"user=(\w+)", Logzeile)
ip = re.findall(r"\d+[.]\d+[.]\d+[.]\d+", Logzeile)
status = re.findall(r"status=(\w+)", Logzeile)


a = LogEintrag(datum[0], user[0], ip[0], status[0])

print(type(a.datum))
print(a.datum)