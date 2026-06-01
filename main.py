from world import World
from mrowisko import Mrowisko
import matplotlib.pyplot as plt


# ============================================================
# POZIOM 1 - algorytm bazowy, badania parametrow
# ============================================================

def symulacja_p1(lmr, fer, lpw, cykle, metoda='ruletka'):
    world = World(7, 'a', 'g', lpw)
    world.inicjuj()
    m = Mrowisko(world, lmr, fer, metoda)
    wyniki = []
    for _ in range(cykle):
        m.move()
        wyniki.append(m.ile_sytych())
    return wyniki

def srednia_p1(n, lmr, fer, lpw, cykle, metoda='ruletka'):
    wszystkie = [symulacja_p1(lmr, fer, lpw, cykle, metoda) for _ in range(n)]
    return [sum(r[c] for r in wszystkie) / n for c in range(cykle)]

def badanie_feromonu():
    wartosci = [1, 3, 5, 10]
    cykle = 10
    n = 10
    plt.figure(figsize=(8, 5))
    for fer in wartosci:
        sr = srednia_p1(n, 12, fer, 3, cykle)
        plt.plot(range(1, cykle + 1), sr, marker='s', label=f'F={fer}')
    plt.xlabel('Cykl')
    plt.ylabel('Srednia liczba sytych mrowek')
    plt.title('Wplyw ilosci feromonu na dzialanie algorytmu')
    plt.legend()
    plt.grid(True)
    plt.xticks(range(1, cykle + 1))
    plt.tight_layout()
    plt.savefig('wykres_feromon.png', dpi=150)
    plt.show()

def badanie_liczby_mrowek():
    wartosci = [5, 12, 24]
    cykle = 10
    n = 10
    plt.figure(figsize=(8, 5))
    for lmr in wartosci:
        sr = srednia_p1(n, lmr, 1, 3, cykle)
        sr_proc = [s / lmr * 100 for s in sr]
        plt.plot(range(1, cykle + 1), sr_proc, marker='s', label=f'M={lmr}')
    plt.xlabel('Cykl')
    plt.ylabel('Sredni procent sytych mrowek [%]')
    plt.title('Wplyw liczby mrowek na dzialanie algorytmu')
    plt.legend()
    plt.grid(True)
    plt.xticks(range(1, cykle + 1))
    plt.tight_layout()
    plt.savefig('wykres_mrowki.png', dpi=150)
    plt.show()

def badanie_punktow_wyboru():
    wartosci = [2, 3, 4]
    cykle = 10
    n = 10
    plt.figure(figsize=(8, 5))
    for lpw in wartosci:
        sr = srednia_p1(n, 12, 1, lpw, cykle)
        plt.plot(range(1, cykle + 1), sr, marker='s', label=f'W={lpw}')
    plt.xlabel('Cykl')
    plt.ylabel('Srednia liczba sytych mrowek')
    plt.title('Wplyw liczby punktow wyboru na dzialanie algorytmu')
    plt.legend()
    plt.grid(True)
    plt.xticks(range(1, cykle + 1))
    plt.tight_layout()
    plt.savefig('wykres_punkty.png', dpi=150)
    plt.show()

def badanie_metody_wyboru():
    metody = ['ruletka', 'losowanie']
    cykle = 10
    n = 10
    plt.figure(figsize=(8, 5))
    for metoda in metody:
        sr = srednia_p1(n, 12, 1, 3, cykle, metoda)
        plt.plot(range(1, cykle + 1), sr, marker='s', label=metoda.capitalize())
    plt.xlabel('Cykl')
    plt.ylabel('Srednia liczba sytych mrowek')
    plt.title('Wplyw metody wyboru kolejnego punktu grafu')
    plt.legend()
    plt.grid(True)
    plt.xticks(range(1, cykle + 1))
    plt.tight_layout()
    plt.savefig('wykres_metoda.png', dpi=150)
    plt.show()


# ============================================================
# POZIOM 2 - powrot do mrowiska + zanik feromonu
# ============================================================

def symulacja_p2(lmr, fer, lpw, cykle, metoda='ruletka', evap=0.1):
    world = World(7, 'a', 'g', lpw)
    world.inicjuj()
    m = Mrowisko(world, lmr, fer, metoda)
    wyniki = []
    for _ in range(cykle):
        m.move(wroc_do_domu=True)
        world.evaporuj(evap)
        wyniki.append(m.ile_dotarlo_w_cyklu())
    return wyniki

def srednia_p2(n, lmr, fer, lpw, cykle, metoda='ruletka', evap=0.1):
    wszystkie = [symulacja_p2(lmr, fer, lpw, cykle, metoda, evap) for _ in range(n)]
    return [sum(r[c] for r in wszystkie) / n for c in range(cykle)]

def badanie_zaniku_feromonu():
    wartosci = [0.05, 0.1, 0.3, 0.5]
    cykle = 20
    n = 10
    plt.figure(figsize=(8, 5))
    for evap in wartosci:
        sr = srednia_p2(n, 12, 1, 3, cykle, evap=evap)
        plt.plot(range(1, cykle + 1), sr, marker='s', label=f'evap={evap}')
    plt.xlabel('Cykl')
    plt.ylabel('Srednia liczba mrowek docierajacych do pokarmu')
    plt.title('Wplyw zaniku feromonu na dzialanie algorytmu (poziom 2)')
    plt.legend()
    plt.grid(True)
    plt.xticks(range(1, cykle + 1))
    plt.tight_layout()
    plt.savefig('wykres_evaporacja.png', dpi=150)
    plt.show()

def badanie_porownanie_poziomow():
    cykle = 10
    n = 10
    sr_p1 = srednia_p1(n, 12, 1, 3, cykle)
    sr_p2 = srednia_p2(n, 12, 1, 3, cykle, evap=0.1)
    plt.figure(figsize=(8, 5))
    plt.plot(range(1, cykle + 1), sr_p1, marker='s', label='Poziom 1 (bez powrotu)')
    plt.plot(range(1, cykle + 1), sr_p2, marker='o', label='Poziom 2 (z powrotem, evap=0.1)')
    plt.xlabel('Cykl')
    plt.ylabel('Srednia liczba mrowek z pokarmem')
    plt.title('Porownanie poziomu 1 i 2')
    plt.legend()
    plt.grid(True)
    plt.xticks(range(1, cykle + 1))
    plt.tight_layout()
    plt.savefig('wykres_porownanie.png', dpi=150)
    plt.show()


# ============================================================
# POZIOM 3 - zjadanie pokarmu, nowe zrodlo pokarmu
# ============================================================

def symulacja_p3(lmr, fer, lpw, cykle, metoda='ruletka', evap=0.1, food2='e'):
    world = World(7, 'a', 'g', lpw)
    world.food2 = food2
    world.inicjuj()
    m = Mrowisko(world, lmr, fer, metoda)
    wyniki_food1 = []
    wyniki_food2 = []
    for _ in range(cykle):
        m.move(wroc_do_domu=True, poziom3=True)
        world.evaporuj(evap)
        wyniki_food1.append(m.ile_dotarlo_do_food())
        wyniki_food2.append(m.ile_dotarlo_do_food2())
    return wyniki_food1, wyniki_food2

def srednia_p3(n, lmr, fer, lpw, cykle, metoda='ruletka', evap=0.1, food2='e'):
    all_f1 = []
    all_f2 = []
    for _ in range(n):
        f1, f2 = symulacja_p3(lmr, fer, lpw, cykle, metoda, evap, food2)
        all_f1.append(f1)
        all_f2.append(f2)
    sr_f1 = [sum(r[c] for r in all_f1) / n for c in range(cykle)]
    sr_f2 = [sum(r[c] for r in all_f2) / n for c in range(cykle)]
    return sr_f1, sr_f2

def badanie_migracji():
    cykle = 50
    n = 10
    sr_f1, sr_f2 = srednia_p3(n, 12, 3, 3, cykle, evap=0.1, food2='e')
    plt.figure(figsize=(10, 5))
    plt.plot(range(1, cykle + 1), sr_f1, marker='s', label='Pokarm glowny (g)')
    plt.plot(range(1, cykle + 1), sr_f2, marker='o', label='Nowe zrodlo pokarmu (e)')
    plt.xlabel('Cykl')
    plt.ylabel('Srednia liczba mrowek docierajacych do pokarmu')
    plt.title('Migracja mrowek do nowego zrodla pokarmu (poziom 3)')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('wykres_migracja.png', dpi=150)
    plt.show()


# ============================================================
# DEMO - pokaz dzialania algorytmu (jak oryginalne Main.java)
# ============================================================

def demo():
    world = World(7, 'a', 'g', 3)
    world.inicjuj()
    m = Mrowisko(world, 15, 1)
    print('---------- stan poczatkowy')
    m.pokaz()
    world.pokaz()
    print()
    for i in range(1, 9):
        print(f'---------- {i} cykl ----------')
        m.move()
        m.pokaz()
        world.pokaz()
        print()


if __name__ == '__main__':
    print('=== DEMO ===')
    demo()

    print('\n=== POZIOM 1 ===')
    print('Badanie wplywu feromonu...')
    badanie_feromonu()
    print('Badanie wplywu liczby mrowek...')
    badanie_liczby_mrowek()
    print('Badanie wplywu liczby punktow wyboru...')
    badanie_punktow_wyboru()
    print('Badanie metody wyboru punktu...')
    badanie_metody_wyboru()

    print('\n=== POZIOM 2 ===')
    print('Badanie zaniku feromonu...')
    badanie_zaniku_feromonu()
    print('Porownanie poziomow 1 i 2...')
    badanie_porownanie_poziomow()

    print('\n=== POZIOM 3 ===')
    print('Badanie migracji do nowego zrodla...')
    badanie_migracji()

    print('\nGotowe. Wykresy zapisane w folderze projektu.')
