import os
import hashlib

FISIER = "users.txt"


# hash password
def cripteaza(parola):
    return hashlib.sha256(parola.encode()).hexdigest()


class User:
    def __init__(self, username, admin):
        self.username = username
        self.admin = admin


class Conturi:
    def __init__(self):
        # create file + admin
        if not os.path.exists(FISIER):
            with open(FISIER, "w") as f:
                f.write(f"admin,{cripteaza('admin123')},1\n")

    # read users
    def citeste(self):
        useri = {}
        with open(FISIER, "r") as f:
            for linie in f:
                linie = linie.strip()
                if linie:
                    username, parola, admin = linie.split(",")
                    useri[username] = [parola, admin]
        return useri

    # save users
    def salveaza(self, useri):
        with open(FISIER, "w") as f:
            for username, (parola, admin) in useri.items():
                f.write(f"{username},{parola},{admin}\n")

    # register
    def register(self, username, parola):
        useri = self.citeste()
        if username in useri:
            return False
        with open(FISIER, "a") as f:
            f.write(f"{username},{cripteaza(parola)},0\n")
        return True

    # login
    def login(self, username, parola):
        useri = self.citeste()
        if username in useri and useri[username][0] == cripteaza(parola):
            return User(username, useri[username][1] == "1")
        return None

    # change password
    def schimba_parola(self, username, parola_noua):
        useri = self.citeste()
        useri[username][0] = cripteaza(parola_noua)
        self.salveaza(useri)
