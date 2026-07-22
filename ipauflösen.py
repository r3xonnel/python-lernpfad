import socket

domain_liste = ["google.com", "bing.com", "jkhds<hf", "asus.com"]
ip_liste = []
for domain in domain_liste:
    try:
        ip = socket.gethostbyname(domain)
        ip_liste.append(ip)
    except socket.gaierror:
        print (f"Die Domain {domain} existiert nicht")

print(ip_liste)

for ips in ip_liste:
    try:
        info = socket.gethostbyaddr(ips)
        print(info)
    except socket.herror:
        print(f"reverse lookup fuer {ips} fehlgeschlagen")