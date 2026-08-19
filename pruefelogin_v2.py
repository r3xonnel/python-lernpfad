import hashlib
import os
def hash_pw(pw: str) -> str:
    salt = os.urandom(16) #schütz gegen rainbow hashing da jeder hash individuell und zufällig ist woduch hacker nicht einfach gehashte passwörter probieren können
    hash = pw.encode()
    salted_hash = salt + hash
    return hashlib.sha256(salted_hash).hexdigest() + salt.hex()


def pruefe_login(pw, gesp_hash):
    alter_salt = bytes.fromhex(gesp_hash[-32:])
    if hashlib.sha256(alter_salt + pw.encode()).hexdigest() == gesp_hash[:64]:
        return True
    else:
        return False


h = hash_pw("hallo")
print(pruefe_login("hallo", h))
print(pruefe_login("falschespasswort", h))
