import os

FISIER_PRODUSE = "produse.txt"
FISIER_COMENZI = "comenzi.txt"


class Produs:
    def __init__(self, id, nume, pret, stoc):
        self.id = id
        self.nume = nume
        self.pret = pret
        self.stoc = stoc

    def __str__(self):
        return f"{self.id}. {self.nume} - {self.pret} lei (stoc: {self.stoc})"


class BazaDeDate:
    def __init__(self):
        # create products file
        if not os.path.exists(FISIER_PRODUSE):
            with open(FISIER_PRODUSE, "w") as f:
                f.write("1,Tastatura,250,10\n")
                f.write("2,Mouse,130,15\n")
                f.write("3,Casti,200,8\n")
                f.write("4,Monitor,700,5\n")

        # create orders file
        if not os.path.exists(FISIER_COMENZI):
            open(FISIER_COMENZI, "w").close()

    # read products
    def get_produse(self):
        produse = []
        with open(FISIER_PRODUSE, "r") as f:
            for linie in f:
                linie = linie.strip()
                if linie:
                    id, nume, pret, stoc = linie.split(",")
                    produse.append(Produs(int(id), nume, int(pret), int(stoc)))
        return produse

    # save products
    def salveaza_produse(self, produse):
        with open(FISIER_PRODUSE, "w") as f:
            for p in produse:
                f.write(f"{p.id},{p.nume},{p.pret},{p.stoc}\n")

    # find product
    def get_produs(self, id):
        for produs in self.get_produse():
            if produs.id == id:
                return produs
        return None

    # add product
    def adauga_produs(self, nume, pret, stoc):
        id_nou = len(self.get_produse()) + 1
        with open(FISIER_PRODUSE, "a") as f:
            f.write(f"{id_nou},{nume},{pret},{stoc}\n")

    # read orders
    def get_comenzi(self):
        comenzi = []
        with open(FISIER_COMENZI, "r") as f:
            for linie in f:
                linie = linie.strip()
                if linie:
                    comenzi.append(linie.split(","))
        return comenzi

    # place order
    def plaseaza_comanda(self, username, cos):
        # update stock
        produse = self.get_produse()
        for p in produse:
            p.stoc -= cos.cantitate(p.id)
        self.salveaza_produse(produse)

        # save order
        lista = []
        for produs, cantitate in cos.produse.values():
            lista.append(f"{cantitate} x {produs.nume}")

        id_nou = len(self.get_comenzi()) + 1
        with open(FISIER_COMENZI, "a") as f:
            f.write(f"{id_nou},{username},{' + '.join(lista)},{cos.total()}\n")

    # user orders
    def comenzile_mele(self, username):
        rezultat = []
        for c in self.get_comenzi():
            if c[1] == username:
                rezultat.append(c)
        return rezultat

    # all orders
    def toate_comenzile(self):
        return self.get_comenzi()
