import math

TABELA = [
    ('a', 6, 1), ('b', 13, 1), ('c', 4, 3),
    ('d', 4, 5), ('e', 8, 5), ('f', 6, 8), ('g', 10, 8)
]

class Punkt:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y
        self.ferom = 0.0

class Auxil:
    def __init__(self):
        self.name = ''
        self.ratio = 0.0

class World:
    MAX = 1e6

    def __init__(self, lp, home, food, lpw):
        self.lp = lp
        self.home = home
        self.food = food
        self.lpw = lpw
        self.punkty = []
        self.aux = []
        self.pokarm_ilosc = 100.0
        self.food2 = None
        self.food2_aktywny = False
        self.pokarm2_ilosc = 100.0

    def inicjuj(self):
        self.punkty = []
        self.aux = []
        for i in range(self.lp):
            p = Punkt(TABELA[i][0], TABELA[i][1], TABELA[i][2])
            self.punkty.append(p)
            self.aux.append(Auxil())
        self.pokarm_ilosc = 100.0
        self.food2_aktywny = False
        self.pokarm2_ilosc = 100.0

    def ferom_reset(self):
        for p in self.punkty:
            p.ferom = 0.0

    def evaporuj(self, wspolczynnik):
        for p in self.punkty:
            p.ferom *= (1.0 - wspolczynnik)

    def pokaz(self):
        print()
        for p in self.punkty:
            print(p.name, end='   ')
        print()
        for p in self.punkty:
            print(int(p.ferom), end='   ')
        print()
