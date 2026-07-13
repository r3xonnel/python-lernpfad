artikel = {"name": "Kaffe", "preis": 5, "vorrat": 30}

print(f" Der Artikel {artikel['name']} kostet {artikel['preis']} Euro und es sind noch {artikel['vorrat']} stück auflager")

artikel["preis"] = float(input("Wie hoch ist der preis von Kaffe jetzt "))
print(f"Der neue preis vom artikel {artikel['name']} beträgt nun {artikel['preis']}")

artikel["kategorie"] = input("Welche Kategorienklasse hat das produkt ")
print(artikel)
