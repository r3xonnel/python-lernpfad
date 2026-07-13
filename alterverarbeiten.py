class ungueltigesaltererror(Exception):
    pass

def frag_alter():
    alter = int(input("Alter? "))
    if alter < 0:
        raise ungueltigesaltererror("Alter darf nicht negativ sein! ")
    else:
        print(f"Ihr alter ist {alter}")

while True:
    try: 
        frag_alter()
        print("Danke für die eingabe ")
        break
    except ValueError:
        print("Geben sie ein richtiges alter an! ")
        continue
    except ungueltigesaltererror:
        print("Geben sie ein richtiges alter an! ")
        continue
    finally:
        print("Ihre ausgabe wurde verarbeitet ")

