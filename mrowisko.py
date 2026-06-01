from mrowka import Mrowka

class Mrowisko:
    def __init__(self, swiat, lmr, fer, metoda='ruletka'):
        self.lmr = lmr
        self.swiat = swiat
        self.ants = []
        for _ in range(lmr):
            ant = Mrowka(swiat, metoda)
            ant.feromon = fer
            self.ants.append(ant)

    def reset(self):
        for ant in self.ants:
            ant.polozenie = self.swiat.home
            ant.sciezka = self.swiat.home
            ant.syta = False
            ant.dotarla = False
            ant.dotarla_do = None

    def move(self, wroc_do_domu=False, poziom3=False):
        for ant in self.ants:
            if not ant.syta:
                ant.akcja(wroc_do_domu, poziom3)

    def pokaz(self):
        for ant in self.ants:
            ant.pokaz()

    def ile_sytych(self):
        return sum(1 for ant in self.ants if ant.syta)

    def ile_dotarlo_w_cyklu(self):
        return sum(1 for ant in self.ants if ant.dotarla)

    def ile_dotarlo_do_food(self):
        return sum(1 for ant in self.ants if ant.dotarla and ant.dotarla_do == 'food')

    def ile_dotarlo_do_food2(self):
        return sum(1 for ant in self.ants if ant.dotarla and ant.dotarla_do == 'food2')
