import random

class Osoba:
    def __init__(self, jmeno, vek):
        self.jmeno = jmeno
        self.vek = vek

    def predstav_se(self):
        print(f"Ahoj, jmenuji se {self.jmeno} a je mi {self.vek} let.")


class Student(Osoba):
    def __init__(self, jmeno, vek, trida):
        super().__init__(jmeno, vek)
        self.trida = trida

    def studovat(self):
        prisel = random.choice([True, False])
        if prisel:
            print(f"{self.jmeno} ze třídy {self.trida} dnes přišel do školy a pilně studuje.")
        else:
            print(f"{self.jmeno} ze třídy {self.trida} dnes chybí. Zřejmě zaspal...")


class Zamestnanec(Osoba):
    def __init__(self, jmeno, vek, platova_trida):
        super().__init__(jmeno, vek)
        self.platova_trida = platova_trida

    def pracovat(self):
        print(f"{self.jmeno} pracuje ve své platové třídě {self.platova_trida}.")


class Ucitel(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, predmet):
        super().__init__(jmeno, vek, platova_trida)
        self.predmet = predmet

    def vyucovat(self):
        prisny = random.choice([True, False])
        if prisny:
            print(f"Učitel {self.jmeno} dnes učí {self.predmet} a rozhodl se dát TEST!")
        else:
            print(f"Učitel {self.jmeno} dnes učí {self.predmet} a pustil studentům film.")


class Sekretarka(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, oddeleni):
        super().__init__(jmeno, vek, platova_trida)
        self.oddeleni = oddeleni

    def organizovat_schuzky(self):
        pocet = random.randint(1, 5)
        print(f"Sekretářka {self.jmeno} z oddělení {self.oddeleni} dnes zorganizovala {pocet} schůzek.")


class Kuchar(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, kuchyne):
        super().__init__(jmeno, vek, platova_trida)
        self.kuchyne = kuchyne

    def pripravit_menu(self):
        kvalita = random.choice(["vynikající", "průměrné", "nedobré"])
        print(f"Kuchař {self.jmeno} z {self.kuchyne} připravil dnes {kvalita} menu.")


class Uklizecka(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, smena):
        super().__init__(jmeno, vek, platova_trida)
        self.smena = smena

    def naplanovat_uklid(self):
        kvalita = random.choice(["důkladný", "rychlý", "nedbalý"])
        print(f"Uklízečka {self.jmeno} na {self.smena} směně udělala {kvalita} úklid.")


def den_ve_skole(osoby):
    for osoba in osoby:
        osoba.predstav_se()

        if isinstance(osoba, Student):
            osoba.studovat()
        elif isinstance(osoba, Ucitel):
            osoba.vyucovat()
        elif isinstance(osoba, Sekretarka):
            osoba.organizovat_schuzky()
        elif isinstance(osoba, Kuchar):
            osoba.pripravit_menu()
        elif isinstance(osoba, Uklizecka):
            osoba.naplanovat_uklid()
        elif isinstance(osoba, Zamestnanec):
            osoba.pracovat()
        print("-" * 50)


if __name__ == "__main__":
    osoby = [
        Student("Petr", 17, "3.A"),
        Ucitel("Novák", 45, "10", "matematiku"),
        Sekretarka("Marie", 38, "8", "ekonomické oddělení"),
        Kuchar("Josef", 50, "6", "školní jídelna"),
        Uklizecka("Alena", 55, "5", "odpolední")
    ]

    den_ve_skole(osoby)