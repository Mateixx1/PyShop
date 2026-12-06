import os

from conturi import Conturi
from baza_de_date import BazaDeDate


# clear screen
def clear():
    os.system("cls" if os.name == "nt" else "clear")


# wait for enter
def pauza():
    input("\nApasa Enter pentru a continua...")


# read number
def citeste_numar(mesaj):
    while True:
        text = input(mesaj)
        if text.isdigit():
            return int(text)
        print("Te rog scrie un numar.")


class Cos:
    def __init__(self):
        self.produse = {}  # id -> [produs, cantitate]

    # add item
    def adauga(self, produs, cantitate):
        if produs.id in self.produse:
            self.produse[produs.id][1] += cantitate
        else:
            self.produse[produs.id] = [produs, cantitate]

    # remove item
    def sterge(self, id):
        if id in self.produse:
            del self.produse[id]
            return True
        return False

    # item quantity
    def cantitate(self, id):
        if id in self.produse:
            return self.produse[id][1]
        return 0

    # cart total
    def total(self):
        suma = 0
        for produs, cantitate in self.produse.values():
            suma += produs.pret * cantitate
        return suma

    # empty cart
    def goleste(self):
        self.produse = {}

    def este_gol(self):
        return len(self.produse) == 0


class Magazin:
    def __init__(self):
        self.conturi = Conturi()
        self.db = BazaDeDate()
        self.cos = Cos()
        self.user = None

    # show products
    def arata_produse(self):
        print("--- PRODUSE ---")
        for produs in self.db.get_produse():
            print(produs)

    # show cart
    def arata_cos(self):
        print("--- COSUL TAU ---")
        if self.cos.este_gol():
            print("Cosul este gol.")
            return
        for produs, cantitate in self.cos.produse.values():
            print(f"{produs.id}. {produs.nume} x {cantitate} = {produs.pret * cantitate} lei")
        print(f"TOTAL: {self.cos.total()} lei")

    # show orders
    def arata_comenzi(self, comenzi):
        if len(comenzi) == 0:
            print("Nu exista comenzi.")
        for c in comenzi:
            print(f"Comanda #{c[0]} | {c[1]} | {c[2]} | Total: {c[3]} lei")

    # register
    def register(self):
        clear()
        print("=== REGISTER ===")
        username = input("Username: ")
        parola = input("Parola: ")

        if len(username) < 3 or len(parola) < 4:
            print("Username minim 3 caractere, parola minim 4.")
        elif "," in username:
            print("Username-ul nu poate contine virgula.")
        elif self.conturi.register(username, parola):
            print("Cont creat! Acum te poti loga.")
        else:
            print("Username-ul exista deja.")
        pauza()

    # login
    def login(self):
        clear()
        print("=== LOGIN ===")
        username = input("Username: ")
        parola = input("Parola: ")

        self.user = self.conturi.login(username, parola)
        if self.user is None:
            print("Username sau parola gresita.")
            pauza()
        elif self.user.admin:
            self.meniu_admin()
        else:
            self.meniu_client()

    # change password
    def schimba_parola(self):
        print("--- SCHIMBA PAROLA ---")
        parola_veche = input("Parola actuala: ")
        if self.conturi.login(self.user.username, parola_veche) is None:
            print("Parola actuala este gresita.")
            return

        parola_noua = input("Parola noua: ")
        confirmare = input("Confirma parola noua: ")
        if len(parola_noua) < 4:
            print("Parola trebuie sa aiba minim 4 caractere.")
        elif parola_noua != confirmare:
            print("Parolele nu coincid.")
        else:
            self.conturi.schimba_parola(self.user.username, parola_noua)
            print("Parola a fost schimbata!")

    # add to cart
    def adauga_in_cos(self):
        self.arata_produse()
        produs = self.db.get_produs(citeste_numar("\nID produs: "))
        if produs is None:
            print("Produsul nu exista.")
            return

        cantitate = citeste_numar("Cantitate: ")
        if cantitate == 0 or cantitate + self.cos.cantitate(produs.id) > produs.stoc:
            print(f"Cantitate invalida. Stoc disponibil: {produs.stoc}")
        else:
            self.cos.adauga(produs, cantitate)
            print(f"Ai adaugat {cantitate} x {produs.nume} in cos.")

    # remove from cart
    def scoate_din_cos(self):
        self.arata_cos()
        if self.cos.este_gol():
            return
        if self.cos.sterge(citeste_numar("\nID produs de scos: ")):
            print("Produs scos din cos.")
        else:
            print("Produsul nu este in cos.")

    # checkout
    def finalizeaza(self):
        self.arata_cos()
        if self.cos.este_gol():
            return
        if input("\nConfirmi comanda? (da/nu): ") == "da":
            self.db.plaseaza_comanda(self.user.username, self.cos)
            self.cos.goleste()
            print("Comanda a fost plasata! Multumim!")

    # add product
    def adauga_produs(self):
        nume = input("Nume produs: ")
        if nume == "" or "," in nume:
            print("Numele nu poate fi gol si nu poate contine virgula.")
            return
        pret = citeste_numar("Pret: ")
        stoc = citeste_numar("Stoc: ")
        self.db.adauga_produs(nume, pret, stoc)
        print("Produs adaugat!")

    # client menu
    def meniu_client(self):
        while True:
            clear()
            print(f"=== MAGAZIN - Salut, {self.user.username}! ===")
            print("1. Vezi produse")
            print("2. Adauga in cos")
            print("3. Vezi cosul")
            print("4. Scoate din cos")
            print("5. Finalizeaza comanda")
            print("6. Comenzile mele")
            print("7. Schimba parola")
            print("0. Logout")
            optiune = input("\nAlege: ")
            clear()

            if optiune == "1":
                self.arata_produse()
            elif optiune == "2":
                self.adauga_in_cos()
            elif optiune == "3":
                self.arata_cos()
            elif optiune == "4":
                self.scoate_din_cos()
            elif optiune == "5":
                self.finalizeaza()
            elif optiune == "6":
                self.arata_comenzi(self.db.comenzile_mele(self.user.username))
            elif optiune == "7":
                self.schimba_parola()
            elif optiune == "0":
                self.user = None
                self.cos.goleste()
                return
            else:
                print("Optiune invalida.")
            pauza()

    # admin menu
    def meniu_admin(self):
        while True:
            clear()
            print("=== PANOU ADMIN ===")
            print("1. Vezi produse")
            print("2. Adauga produs")
            print("3. Toate comenzile")
            print("4. Schimba parola")
            print("0. Logout")
            optiune = input("\nAlege: ")
            clear()

            if optiune == "1":
                self.arata_produse()
            elif optiune == "2":
                self.adauga_produs()
            elif optiune == "3":
                self.arata_comenzi(self.db.toate_comenzile())
            elif optiune == "4":
                self.schimba_parola()
            elif optiune == "0":
                self.user = None
                return
            else:
                print("Optiune invalida.")
            pauza()

    # main menu
    def porneste(self):
        while True:
            clear()
            print("=== PyShop ===")
            print("1. Login")
            print("2. Register")
            print("0. Iesire")
            optiune = input("\nAlege: ")

            if optiune == "1":
                self.login()
            elif optiune == "2":
                self.register()
            elif optiune == "0":
                clear()
                print("La revedere!")
                break


# start
magazin = Magazin()
magazin.porneste()
