
###
# EXERCICIS - Herència i polimorfisme
# Ampliació opcional. 1 h de pràctica addicional.
# Pots reutilitzar la classe Sensor del fitxer de teoria. Manté les operacions
# registrar, ultima_lectura, mitjana i obtenir_lectures per a tots els tipus.
###

class Sensor:
    def __init__(self, nom, unitat):
        self.nom = nom
        self.unitat = unitat
        self._lectures = []

    def _validar(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError("Lectura invàlida")
        if not math.isfinite(valor):
            raise ValueError("Lectura invàlida")

    def registrar(self, valor):
        self._validar(valor)
        self._lectures.append(valor)

    def ultima_lectura(self):
        if not self._lectures:
            return None
        return self._lectures[-1]

    def mitjana(self):
        if not self._lectures:
            return None
        return sum(self._lectures) / len(self._lectures)

    def obtenir_lectures(self):
        return self._lectures.copy()


import math


# Exercici 1 - Bàsic - Especialitzar la construcció
class SensorTemperatura(Sensor):
    def __init__(self, nom):
        super().__init__(nom, "°C")

    def _validar(self, valor):
        super()._validar(valor)
        if valor < -40 or valor > 85:
            raise ValueError("Lectura rebutjada")


class SensorHumitat(Sensor):
    def __init__(self, nom):
        super().__init__(nom, "%")

    def _validar(self, valor):
        super()._validar(valor)
        if valor < 0 or valor > 100:
            raise ValueError("Lectura rebutjada")


def main():
    # Exercici 1
    T1 = SensorTemperatura("T1")
    H1 = SensorHumitat("H1")

    print(T1.nom, T1.unitat, T1.obtenir_lectures())
    print(H1.nom, H1.unitat, H1.obtenir_lectures())

    # Exercici 2
    T1.registrar(-40)
    T1.registrar(85)
    H1.registrar(0)
    H1.registrar(100)

    print(T1.obtenir_lectures())
    print(H1.obtenir_lectures())

    for sensor, valors in [(T1, [-41, 86]), (H1, [-1, 101])]:
        for valor in valors:
            try:
                sensor.registrar(valor)
            except ValueError:
                print("Lectura rebutjada")

    print(T1.obtenir_lectures())
    print(H1.obtenir_lectures())

    buit = SensorTemperatura("Buit")
    for valor in [True, "25", float("nan"), float("inf")]:
        try:
            buit.registrar(valor)
        except ValueError:
            print("Lectura rebutjada")

    print(buit.obtenir_lectures())

    # Exercici 3
    T1 = SensorTemperatura("T1")
    H1 = SensorHumitat("H1")

    for valor in [20.0, 24.0]:
        T1.registrar(valor)

    for valor in [40.0, 60.0]:
        H1.registrar(valor)

    sensors = [T1, H1]

    for sensor in sensors:
        print(sensor.nom, sensor.ultima_lectura(), sensor.mitjana(), sensor.unitat)

    lectures = T1.obtenir_lectures()
    lectures.append(999.0)
    print(T1.obtenir_lectures())

    buit = SensorTemperatura("Buit")
    print(buit.ultima_lectura(), buit.mitjana())

    # Exercici 4
    class SensorTensio(Sensor):
        def __init__(self, nom):
            super().__init__(nom, "V")

        def _validar(self, valor):
            super()._validar(valor)
            if valor < 0 or valor > 5:
                raise ValueError("Lectura rebutjada")

    V1 = SensorTensio("V1")
    V1.registrar(0.0)
    V1.registrar(5.0)

    try:
        V1.registrar(6.0)
    except ValueError:
        print("Lectura rebutjada")

    sensors.append(V1)

    for sensor in sensors:
        print(sensor.nom, sensor.ultima_lectura(), sensor.mitjana(), sensor.unitat)

    print(V1.obtenir_lectures())


if __name__ == "__main__":
    main()
