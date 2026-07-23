import hashlib
import os

def hash_pw(pw: str) -> str:
    salt = os.urandom(16)  #schütz gegen rainbow hashing da es immer zufällig neue hashes erstellt keiner gleicht dem anderen!
    a = hashlib.sha256(pw.encode() + salt)
    return a.hexdigest() + salt.hex()

def pruefe_login(pw: str, gespeicherten_hash: str) -> bool:

    hash1 = gespeicherten_hash[0:64]
    salt1 = gespeicherten_hash[-32:]
    salt2 = bytes.fromhex(salt1)
    test = hashlib.sha256(pw.encode() + salt2)

    if test.hexdigest() == hash1:
        return True
    else:
        return False

  
gespeichert = hash_pw("test")
print(gespeichert)
print(pruefe_login("test", gespeichert))
print(pruefe_login("falsch", gespeichert))