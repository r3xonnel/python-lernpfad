import re


log_text = """
2026-07-17 08:12:03 login attempt from 192.168.1.42 by lennox@example.com
2026-07-17 08:12:07 login attempt from 10.0.0.5 by admin@firma.de
2026-07-17 08:13:19 login attempt from 192.168.1.42 by lennox@example.com
2026-07-17 08:14:55 failed login from 203.0.113.99 by unknown@evil.net
2026-07-17 08:15:02 login attempt from 192.168.1.42 by lennox@example.com
"""

email_liste = re.findall(r"(?P<email>\w+@\w+[.]\w+)", log_text)
ip_liste = re.findall(r"(?P<ip>\d+[.]\d+[.]\d+[.]\d+)", log_text)

zaehler = {}
for ip in ip_liste:
    zaehler[ip] = zaehler.get(ip, 0) +1

hoeste_ip = sorted(zaehler.items(), reverse=True, key=lambda paar: paar[1])
nur_hoeste_ip = hoeste_ip[0]

print(f"Verdächtigste ip: {nur_hoeste_ip[0]}({nur_hoeste_ip[1]}x)")    
