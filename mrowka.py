import random
import math

class Mrowka:
    MAX = 1e6

    def __init__(self, swiat, metoda='ruletka'):
        self.swiat = swiat
        self.polozenie = swiat.home
        self.feromon = 1.0
        self.syta = False
        self.sciezka = swiat.home
        self.metoda = metoda
        self.dotarla = False
        self.dotarla_do = None

    def policz_odleglosci(self):
        index = ord(self.polozenie) - ord('a')
        for i in range(self.swiat.lp):
            if i == index or i == (ord(self.swiat.home) - ord('a')):
                self.swiat.aux[i].ratio = self.MAX
            else:
                dx = self.swiat.punkty[index].x - self.swiat.punkty[i].x
                dy = self.swiat.punkty[index].y - self.swiat.punkty[i].y
                self.swiat.aux[i].ratio = math.sqrt(dx * dx + dy * dy)

    def sortuj_tablice_pomocnicza(self):
        for i in range(self.swiat.lp):
            self.swiat.aux[i].ratio = (
                (self.swiat.punkty[i].ferom + 1) / self.swiat.aux[i].ratio
            )
        for i in range(self.swiat.lp - 1, 0, -1):
            for j in range(1, i + 1):
                if self.swiat.aux[j].ratio >= self.swiat.aux[j - 1].ratio:
                    self.swiat.aux[j].name, self.swiat.aux[j - 1].name = (
                        self.swiat.aux[j - 1].name, self.swiat.aux[j].name
                    )
                    self.swiat.aux[j].ratio, self.swiat.aux[j - 1].ratio = (
                        self.swiat.aux[j - 1].ratio, self.swiat.aux[j].ratio
                    )

    def sprawdz_sciezke(self, znak):
        return znak in self.sciezka

    def losuj(self):
        return int(random.random() * 10 / self.swiat.lpw)

    def ruletka(self):
        help_arr = [0.0] * self.swiat.lpw
        suma = sum(self.swiat.aux[i].ratio for i in range(self.swiat.lpw))
        losowa = 0.0
        for i in range(self.swiat.lpw):
            help_arr[i] = self.swiat.aux[i].ratio / suma
            losowa = random.random()
        i = 0
        suma = help_arr[i]
        while losowa > suma and i < self.swiat.lpw - 1:
            i += 1
            suma += help_arr[i]
        return i

    def wybierz_punkt(self):
        for i in range(self.swiat.lp):
            self.swiat.aux[i].name = self.swiat.punkty[i].name
        self.policz_odleglosci()
        self.sortuj_tablice_pomocnicza()
        for _ in range(100):
            if self.metoda == 'ruletka':
                wybor = self.ruletka()
            else:
                wybor = self.losuj()
                wybor = min(wybor, self.swiat.lp - 1)
            if not self.sprawdz_sciezke(self.swiat.aux[wybor].name):
                return wybor
        # fallback - pierwsza nieodwiedzona z całej tablicy
        for i in range(self.swiat.lp):
            if not self.sprawdz_sciezke(self.swiat.aux[i].name):
                return i
        return 0

    def polej_sciezke(self, mnoznik=1.0):
        for znak in self.sciezka:
            if znak != self.swiat.home:
                self.swiat.punkty[ord(znak) - ord('a')].ferom += self.feromon * mnoznik

    def akcja(self, wroc_do_domu=False, poziom3=False):
        self.dotarla = False
        self.dotarla_do = None
        index = self.wybierz_punkt()
        wybrany = self.swiat.aux[index].name

        jest_food1 = (wybrany == self.swiat.food)
        jest_food2 = (
            poziom3 and
            self.swiat.food2_aktywny and
            self.swiat.food2 is not None and
            wybrany == self.swiat.food2
        )

        if not jest_food1 and not jest_food2:
            self.polozenie = wybrany
            self.sciezka += self.polozenie
        else:
            self.polozenie = wybrany
            self.sciezka += self.polozenie
            self.dotarla = True

            if poziom3:
                if jest_food1:
                    self.swiat.pokarm_ilosc = max(0.0, self.swiat.pokarm_ilosc - 2.0)
                    znaleziony = self.swiat.pokarm_ilosc
                    self.dotarla_do = 'food'
                    if self.swiat.pokarm_ilosc < 50.0 and not self.swiat.food2_aktywny:
                        self.swiat.food2_aktywny = True
                else:
                    self.swiat.pokarm2_ilosc = max(0.0, self.swiat.pokarm2_ilosc - 2.0)
                    znaleziony = self.swiat.pokarm2_ilosc
                    self.dotarla_do = 'food2'
                mnoznik = znaleziony / 100.0
                self.polej_sciezke(mnoznik)
            else:
                self.dotarla_do = 'food'
                self.polej_sciezke()

            if wroc_do_domu:
                self.sciezka = self.swiat.home
                self.polozenie = self.swiat.home
            else:
                self.syta = True

    def pokaz(self):
        status = 'syta ' if self.syta else '     '
        print(f'{status}{self.sciezka:>7} {len(self.sciezka):>2}')
