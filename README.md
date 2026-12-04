# Python-Lernpfad

Hier landen alle Programme aus meinem Python-Selbststudium seit Juli 2026. Ich bereite mich damit auf ein duales Studium der Wirtschaftsinformatik ab Oktober 2027 vor. Es sind sowohl die ersten kleinen Übungen drin als auch ein paar größere Skripte, bei denen ich versucht habe, echte Probleme aus meinem Alltag oder rund um IT-Sicherheit umzusetzen.

## Größere Projekte

**Bestellsystem (`Bestellsystem.py`)**
Ein kleines Kassen- und Bestellsystem für die Gastronomie. Das Programm liest die Speisekarte aus `menue.json`, zeigt die Gerichte an, nimmt eine Bestellung auf und schreibt am Ende die Rechnung mit Gesamtsumme in eine `bestellung.csv`. Gebaut mit drei Klassen (`Gericht`, `Kasse`, `Bestellung`) und Fehlerabfragen, damit falsche Eingaben das Programm nicht abschießen.

**Kleine Security-Tools**
Gegen Ende habe ich mich vor allem mit Themen rund um IT-Sicherheit beschäftigt:
- `portscanner.py`: Prüft die Ports 1 bis 10.000 mit `ThreadPoolExecutor` – läuft nur gegen `127.0.0.1`, also mein eigenes Testsystem.
- `Labsetup.py`: Kleiner Flask-Server auf zwei Ports als lokales Ziel für den Port-Scanner.
- `pruefelogin_v2.py`: Passwort-Hashing mit SHA-256 und zufälligem Salt (`os.urandom`) plus Login-Prüfung.
- `loganalyse.py`, `trefferfinden.py`, `bruteforcewaechter.py`: Wertet Log-Einträge mit regulären Ausdrücken und Klassen aus, um auffällige IP-Adressen und wiederholte Fehlversuche zu finden.
- `Netzwerkinventar.py`: Verwaltet Geräte und prüft auf unsichere offene Ports wie FTP oder Telnet.

**Task-Manager (`taskmanager.py`)**
Mein erstes größeres Skript aus der ersten Woche: einfaches Terminal-Menü, um Aufgaben anzulegen, abzuhaken und persistent in `aufgaben.json` zu speichern.

## Restliche Übungen

Die übrigen Dateien im Repo sind kleinere Übungsaufgaben aus dem Lernpfad – von Schleifen, Funktionen und Fehlerbehandlung (`Bruttorechner_tryexcept.py`, `alterverarbeiten.py`) über OOP (`Kontosimulation.py`, `Kontaktverwaltung.py`, `produktkatalog.py`) bis zu DNS-Abfragen (`ipauflösen.py`).

## Ausprobieren

Läuft mit Python 3.12+. Zum Beispiel das Bestellsystem:

```bash
git clone https://github.com/r3xonnel/python-lernpfad.git
cd python-lernpfad
python Bestellsystem.py
```

Für `Labsetup.py` braucht man zusätzlich Flask (`pip install flask`).
