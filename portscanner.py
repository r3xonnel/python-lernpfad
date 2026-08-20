import socket
from concurrent.futures import ThreadPoolExecutor

port_liste = range(1, 10001)




def port_pruefen(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    ergebnis = s.connect_ex(("127.0.0.1", port))
    if ergebnis == 0:
        s.close()
        return(f"port {port} ist offen")
    s.close()

with ThreadPoolExecutor(max_workers=100) as pool:
    endergebnis = pool.map(port_pruefen, port_liste)
    for antwort in endergebnis:
        if antwort is not None:
            print(antwort)