from Classes.Auto import Szemelyauto
from Classes.Auto import Teherauto
from Classes.Autokolcsonzo import Autokolcsonzo
from Classes.Berles import Berles
import datetime

auto1 = Szemelyauto("DGF-436", "BMW", 134000, 5, 4)
auto2 = Szemelyauto("HTQ-107", "Mercedes", 178000, 2, 2)
auto3 = Teherauto("PAU-277", "DAF", 250000, 30, 400)

berles1 = Berles(auto1, datetime.datetime(2026, 5,22).date(), datetime.datetime(2026, 5,23).date())
berles2 = Berles(auto2, datetime.datetime(2026, 5,22).date(), datetime.datetime(2026, 5,23).date())
berles3 = Berles(auto3, datetime.datetime(2026, 5,24).date(), datetime.datetime(2026, 5,25).date())
berles4 = Berles(auto1, datetime.datetime(2026, 5,25).date(), datetime.datetime(2026, 5,26).date())

autok = [auto1, auto2, auto3]
berlesek = [berles1, berles2, berles3, berles4]

autokolcsonzo = Autokolcsonzo("Cars-Go-Wroom", "Autókölcsönző utca 220.", autok, berlesek)

def getnumberinput(mininput, maxinput):

    inputnumber = input()
    parsednumber = int(inputnumber)

    if (parsednumber > maxinput) or (parsednumber < mininput):
        raise ValueError()

    return parsednumber

print("Válassza ki a számot a kért művelethez!")
print()
print("1: Autó bérlése")
print("2: Bérlés lemondása")
print("3: Bérlések listázása")
print("4: Kilépés")
print()

while True:

    try:
        inputnumber = getnumberinput(1, 4)

    except ValueError:
        print("A beírt érték invalid!")
    else:

        match inputnumber:
            case 1:
                print("Válassza ki a kölcsönözni kívánt autó számát a listából!")
                print()
                autokolcsonzo.autoklistazasa()
                print()
                while True:

                    try:
                        maxinput = autokolcsonzo.get_autokszama()
                        inputnumber = getnumberinput(1, maxinput)

                    except ValueError:
                        print("A beírt érték invalid!")
                    else:

                        siker = autokolcsonzo.autoberlese(inputnumber)
                        if siker:
                            print("Autó kibérelve! Visszatért a főmenübe.")
                            break
            case 2:
                print("Válassza ki a lemondani kívánt bérlés számát a listából!")
                print()
                autokolcsonzo.berleseklistazasa()
                print()
                while True:

                    try:
                        maxinput = autokolcsonzo.get_berlesekszama()
                        inputnumber = getnumberinput(1, maxinput)

                    except ValueError:
                        print("A beírt érték invalid!")
                    else:

                        autokolcsonzo.berleslemondasa(inputnumber)
                        print("Bérlés lemondva! Visszatért a főmenübe.")
                        break
            case 3:
                autokolcsonzo.berleseklistazasa()
            case 4:
                break