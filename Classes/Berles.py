from Classes.Auto import Auto

class Berles:

    def __init__(self, auto, berles_kezdete, berles_vege):
        self._auto = auto
        self._berles_kezdete = berles_kezdete
        self._berles_vege = berles_vege

    def tostring(self):
        self._auto.tostring()
        print(f"Bérlés kezdete: {self._berles_kezdete}")
        print(f"Bérlés vége: {self._berles_vege}")

    def __eq__(self, other):

        return isinstance(other, Berles) and self._auto == other._auto and self._berles_kezdete == other._berles_kezdete and self._berles_vege == other._berles_vege

    def get_auto(self):

        return self._auto

    def get_berles_kezdete(self):

        return self._berles_kezdete

    def get_berles_vege(self):

        return self._berles_vege