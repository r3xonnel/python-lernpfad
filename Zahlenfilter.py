def filter_zahlen(x):
    try:
        return int(x)
    except ValueError:
        return None
    
zahlen = ["3", "hallo", "7", "", "12"]
bereinigt = [n for z in zahlen if (n := filter_zahlen(z)) is not None]
print(bereinigt)