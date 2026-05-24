from Classes.Auto import Auto
from Classes.Berles import Berles
import datetime

class Autokolcsonzo:

    def __init__(self, nev, cim, autok, berlesek):
        self._nev = nev
        self._cim = cim
        self._autok = autok
        self._berlesek = berlesek

    def tostring(self):
        print(f"Név: {self._nev}")
        print(f"Cím: {self._cim}")

        self.autoklistazasa()
        self.berleseklistazasa()

    def autoklistazasa(self):

        index: int = 1
        print("Autók:")
        for auto in self._autok:
            print("----------------")
            print(f"Autó száma: {index}")
            print()
            auto.tostring()
            index += 1
        print("----------------")

    def berleseklistazasa(self):

        index:int = 1

        print("Bérlések:")
        for berles in self._berlesek:
            print("----------------")
            print(f"Bérlés száma: {index}")
            print()
            berles.tostring()
            index += 1
        print("----------------")

    def get_autokszama(self):

        return len(self._autok)

    def get_berlesekszama(self):

        return len(self._berlesek)

    def autoberlese(self, index):

        auto = self._autok[index - 1]
        berles_kezdete = datetime.datetime.now().date()
        berles_vege = berles_kezdete + datetime.timedelta(days=1)

        berles = Berles(auto, berles_kezdete, berles_vege)

        i = 0
        while i < len(self._berlesek) and (not self._berlesek[i].__eq__(berles)):
            i += 1

        if i < len(self._berlesek):
            print("Az autó már ki van bérelve! Próbáljon másikat!")
            return False
        else:
            self._berlesek.append(berles)
            return True

    def berleslemondasa(self, index):

        self._berlesek.pop(index - 1)
