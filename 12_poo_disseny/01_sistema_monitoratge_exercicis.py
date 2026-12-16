
###
# EXERCICIS - Disseny i composició
# Construeix la classe SistemaMonitoratge progressivament als exercicis 1-3.
# Reutilitza o copia la classe Sensor del bloc 11 o del material de teoria.
# Sensor té nom, unitat, registrar(valor) i ultima_lectura().
###

from math import isfinite


class Sensor:
    def __init__(self, nom, unitat):
        self.nom = nom
        self.unitat = unitat
        self.lectures = []

    def registrar(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)) or not isfinite(valor):
            raise ValueError("Lectura rebutjada")
        self.lectures.append(valor)

    def ultima_lectura(self):
        if len(self.lectures) == 0:
            return None
        return self.lectures[-1]


class SistemaMonitoratge:

    # Exercici 1 - Bàsic - Organitzar sensors
    # Dissenya SistemaMonitoratge amb un diccionari sensors inicialment buit.
    # Implementa afegir_sensor(sensor), amb el nom del sensor com a clau.
    # Si el nom ja existeix, llança ValueError i conserva el sensor original.
    # Afegeix Sensor("T1", "°C") i Sensor("H1", "%").
    # Mostra list(sistema.sensors). Sortida esperada. ['T1', 'H1']
    # Intenta afegir un segon T1, captura ValueError i mostra Nom duplicat.
    # Cas límit. El sistema acabat de crear té zero sensors.

    def __init__(self):
        self.sensors = {}

    def afegir_sensor(self, sensor):
        if sensor.nom in self.sensors:
            raise ValueError("Nom duplicat")
        self.sensors[sensor.nom] = sensor

    # Exercici 2 - Bàsic - Delegar el registre
    # Afegeix registrar(nom, valor), que busca el sensor i crida el seu registrar.
    # Si el nom és desconegut, llança ValueError sense crear cap sensor.
    # Registra 20.0 i 24.0 a T1, i 50.0 a H1.
    # Mostra les últimes lectures. Sortides esperades. 24.0 i 50.0
    # Intenta registrar 3.3 a V1 i "error" a T1, captura cada ValueError i
    # mostra Registre rebutjat per cada intent. T1 ha de conservar 24.0.
    # Cas límit. La validació numèrica es delega al Sensor corresponent.

    def registrar(self, nom, valor):
        if nom not in self.sensors:
            raise ValueError("Sensor desconegut")
        self.sensors[nom].registrar(valor)

    # Exercici 3 - Intermedi - Produir un resum
    # Afegeix resum(). Retorna una llista de diccionaris amb les claus sensor,
    # unitat i valor. valor és l'última lectura o None si l'històric és buit.
    # Conserva l'ordre d'incorporació dels sensors.
    # En un sistema nou, afegeix T1 en °C i H1 en %, i registra 22.5 a T1.
    # Sortida esperada
    # [{'sensor': 'T1', 'unitat': '°C', 'valor': 22.5},
    #  {'sensor': 'H1', 'unitat': '%', 'valor': None}]
    # Cas límit. El resum d'un sistema sense sensors és [].
    # Dibuixa també les dues classes i una associació amb 0..* al costat Sensor.
    # Explica que un sistema pot contenir zero o diversos sensors.

    def resum(self):
        resultat = []
        for nom, sensor in self.sensors.items():
            resultat.append({"sensor": nom, "unitat": sensor.unitat, "valor": sensor.ultima_lectura()})
        return resultat

    # Exercici 4 - Repte opcional - Seleccionar alarmes
    # Afegeix alarmes(unitat, llindar). Retorna els noms dels sensors de la unitat
    # indicada amb última lectura estrictament superior al llindar.
    # Ignora els sensors sense lectures i conserva l'ordre d'incorporació.
    # Dades. T1 (°C, 28.0), T2 (°C, 25.0), H1 (%, 70.0) i T3 (°C, sense lectures).
    # alarmes("°C", 25.0) retorna ['T1'].
    # alarmes("V", 3.0) retorna []. En un sistema buit també retorna [].
    # Cas límit. Una lectura igual al llindar no genera alarma.
    # Raona per què comparem només mesures amb la mateixa unitat.

    def alarmes(self, unitat, llindar):
        if isinstance(llindar, bool) or not isinstance(llindar, (int, float)) or not isfinite(llindar):
            raise ValueError("Llindar invàlid")

        resultat = []
        for nom, sensor in self.sensors.items():
            valor = sensor.ultima_lectura()
            if sensor.unitat == unitat and valor is not None and valor > llindar:
                resultat.append(nom)
        return resultat


def main():

    # Exercici 1
    sistema = SistemaMonitoratge()

    t1 = Sensor("T1", "°C")
    h1 = Sensor("H1", "%")

    sistema.afegir_sensor(t1)
    sistema.afegir_sensor(h1)

    print(list(sistema.sensors))

    try:
        sistema.afegir_sensor(Sensor("T1", "°C"))
    except ValueError:
        print("Nom duplicat")

    # Exercici 2
    sistema.registrar("T1", 20.0)
    sistema.registrar("T1", 24.0)
    sistema.registrar("H1", 50.0)

    print(t1.ultima_lectura())
    print(h1.ultima_lectura())

    try:
        sistema.registrar("V1", 3.3)
    except ValueError:
        print("Registre rebutjat")

    try:
        sistema.registrar("T1", "error")
    except ValueError:
        print("Registre rebutjat")

    print(t1.ultima_lectura())

    # Exercici 3
    sistema2 = SistemaMonitoratge()

    t1 = Sensor("T1", "°C")
    h1 = Sensor("H1", "%")

    sistema2.afegir_sensor(t1)
    sistema2.afegir_sensor(h1)
    sistema2.registrar("T1", 22.5)

    print(sistema2.resum())

    # Cas límit: sistema sense sensors.
    sistema_buit = SistemaMonitoratge()
    print(sistema_buit.resum())

    # Exercici 4
    sistema3 = SistemaMonitoratge()

    t1 = Sensor("T1", "°C")
    t2 = Sensor("T2", "°C")
    h1 = Sensor("H1", "%")
    t3 = Sensor("T3", "°C")

    sistema3.afegir_sensor(t1)
    sistema3.afegir_sensor(t2)
    sistema3.afegir_sensor(h1)
    sistema3.afegir_sensor(t3)

    sistema3.registrar("T1", 28.0)
    sistema3.registrar("T2", 25.0)
    sistema3.registrar("H1", 70.0)

    print(sistema3.alarmes("°C", 25.0))
    print(sistema3.alarmes("V", 3.0))

    sistema_buit = SistemaMonitoratge()
    print(sistema_buit.alarmes("°C", 25.0))


if __name__ == "__main__":
    main()
