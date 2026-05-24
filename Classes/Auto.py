class Auto:

    def __init__(self, rendszam, tipus, berleti_dij):
        self._rendszam = rendszam
        self._tipus = tipus
        self._berleti_dij = berleti_dij

    def tostring(self):
        print(f"Rendszám: {self._rendszam}")
        print(f"Típus: {self._tipus}")
        print(f"Bérleti díj: {self._berleti_dij}")

    def __eq__(self, other):

        return isinstance(other, Auto) and self._rendszam == other._rendszam and self._tipus == other._tipus and self._berleti_dij == other._berleti_dij

class Szemelyauto(Auto):

    def __init__(self, rendszam, tipus, berleti_dij, szemelyek_szama, ajtok_szama):
        super().__init__(rendszam, tipus, berleti_dij)
        self._szemelyek_szama = szemelyek_szama
        self._ajtok_szama = ajtok_szama

    def tostring(self):
        super().tostring()
        print(f"Személyek száma: {self._szemelyek_szama}")
        print(f"Ajtók száma: {self._ajtok_szama}")

    def __eq__(self, other):

        return super().__eq__(other) and isinstance(other, Szemelyauto) and self._szemelyek_szama == other._szemelyek_szama and self._ajtok_szama == other._ajtok_szama

class Teherauto(Auto):

    def __init__(self, rendszam, tipus, berleti_dij, terfogat, teherbiras):
        super().__init__(rendszam, tipus, berleti_dij)
        self._terfogat = terfogat
        self._teherbiras = teherbiras

    def tostring(self):
        super().tostring()
        print(f"Terfogat: {self._terfogat}")
        print(f"Teherbiras: {self._teherbiras}")

    def __eq__(self, other):

        return super().__eq__(other) and isinstance(other, Teherauto) and self._terfogat == other._terfogat and self._teherbiras == other._teherbiras