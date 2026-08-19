import socket

domain_liste = ["google.com", "bing.com", "jaghs"]
ip_liste = []
for domain in domain_liste:
    try:
        ip = socket.gethostbyname(domain)
        ip_liste.append(ip)
    except socket.gaierror:
        ip = "domain not found"
        ip_liste.append(ip)

domainundip = [{"Domain": d, "IP": i} for d, i in zip(domain_liste, ip_liste)]


neu_domain_liste = []

for ip in ip_liste:
    if ip == "domain not found":
        continue
    try:
        neu_domain = socket.gethostbyaddr(ip)[0]
        neu_domain_liste.append(neu_domain)
    except (socket.herror, socket.gaierror):
        neu_domain = "domain not found"
        neu_domain_liste.append(neu_domain)

print(neu_domain_liste)