
###
# EXERCICIS - Classes i objectes
# Implementa les activitats en aquest fitxer. Treballa amb dades simulades.
# Els exercicis 1-3 construeixen progressivament la mateixa classe Sensor.
###


from math import isfinite


# Exercici 1 - Bàsic - Construcció i instàncies
# Defineix Sensor amb __init__(nom, unitat) i els atributs nom, unitat i
# lectures, una llista buida pròpia de cada instància.
# Crea Sensor("T1", "°C") i Sensor("H1", "%").
# Mostra nom, unitat i lectures de cadascun.
# Sortides esperades amb print(nom, unitat, lectures)
# T1 °C []
# H1 % []
# Cas límit. Dos sensors acabats de crear han de tenir historials independents.

class Sensor:
    def __init__(self, nom, unitat):
        self.nom = nom
        self.unitat = unitat
        self.lectures = []

    # Exercici 2
    def registrar(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)) or not isfinite(valor):
            raise ValueError("Lectura rebutjada")
        self.lectures.append(valor)

    # Exercici 3
    def ultima_lectura(self):
        if len(self.lectures) == 0:
            return None
        return self.lectures[-1]

    def mitjana(self):
        if len(self.lectures) == 0:
            return None
        return sum(self.lectures) / len(self.lectures)

    # Exercici 4
    def comptar_superiors(self, llindar):
        if isinstance(llindar, bool) or not isinstance(llindar, (int, float)) or not isfinite(llindar):
            raise ValueError("Llindar invàlid")

        comptador = 0
        for valor in self.lectures:
            if valor > llindar:
                comptador += 1
        return comptador


def main():

    # Exercici 1
    t1 = Sensor("T1", "°C")
    h1 = Sensor("H1", "%")

    print(t1.nom, t1.unitat, t1.lectures)
    print(h1.nom, h1.unitat, h1.lectures)


    # Exercici 2 - Bàsic - Registrar i validar
    # Afegeix registrar(valor). Accepta int i float finits, rebutja bool, textos,
    # nan i infinits amb ValueError abans de canviar lectures.
    # Per a T1 registra 20.0 i 24.0. Per a H1 registra 55.0.
    # Sortides esperades dels historials
    # [20.0, 24.0]
    # [55.0]
    # Intenta registrar "error", True i float("inf") a T1 i captura cada error.
    # Sortida esperada per cada intent rebutjat. Lectura rebutjada
    # Després dels intents, l'històric de T1 ha de continuar sent [20.0, 24.0].
    # Cas límit. 0 és vàlid i float("nan") ha de provocar ValueError.

    t1.registrar(20.0)
    t1.registrar(24.0)
    h1.registrar(55.0)

    print(t1.lectures)
    print(h1.lectures)

    for valor in ["error", True, float("inf")]:
        try:
            t1.registrar(valor)
        except ValueError:
            print("Lectura rebutjada")

    print(t1.lectures)

    try:
        t1.registrar(float("nan"))
    except ValueError:
        print("Lectura rebutjada")


    # Exercici 3 - Intermedi - Consultar l'estat
    # Afegeix ultima_lectura() i mitjana(). Retornen None si no hi ha lectures.
    # Amb les lectures de T1 de l'exercici 2, les consultes retornen 24.0 i 22.0.
    # Crea V1 amb unitat V. Abans de registrar res, les dues retornen None.
    # Registra 0 a V1. Ara les consultes han de retornar 0 i 0.0.
    # Mostra els sis resultats, cadascun en una línia.
    # Sortida esperada. 24.0, 22.0, None, None, 0, 0.0 en aquest ordre.
    # Cas límit. Una lectura única té com a mitjana el seu propi valor.

    print(t1.ultima_lectura())
    print(t1.mitjana())

    v1 = Sensor("V1", "V")
    print(v1.ultima_lectura())
    print(v1.mitjana())

    v1.registrar(0)
    print(v1.ultima_lectura())
    print(v1.mitjana())


    # Exercici 4 - Repte opcional - Comptar superacions
    # Afegeix comptar_superiors(llindar) a Sensor.
    # Rep un llindar numèric finit i retorna quantes lectures són estrictament
    # superiors al llindar. No modifiquis l'històric.
    # Amb lectures [20.0, 24.0, 24.0, 30.0] i llindar 24.0, retorna 1.
    # Amb el mateix històric i llindar 19.0, retorna 4.
    # Amb un sensor buit retorna 0. Mostra els tres recomptes.
    # Sortida esperada. 1, 4, 0 en aquest ordre.
    # Cas límit. Les lectures iguals al llindar no compten com a superacions.

    t2 = Sensor("T2", "°C")

    for valor in [20.0, 24.0, 24.0, 30.0]:
        t2.registrar(valor)

    print(t2.comptar_superiors(24.0))
    print(t2.comptar_superiors(19.0))

    t3 = Sensor("T3", "°C")
    print(t3.comptar_superiors(24.0))


if __name__ == "__main__":
    main()
