
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import csv
import json
from math import isfinite


# Classes i funcions necessàries per a tota la practica

class Sensor:
    def __init__(self, nom, unitat):
        self.nom = nom
        self.unitat = unitat
        self.lectures = []

    def registrar(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)) or not isfinite(valor): raise ValueError("Lectura no vàlida")
        self.lectures.append(valor)

    def ultima_lectura(self):
        return self.lectures[-1] if self.lectures else None

    def mitjana(self):
        return sum(self.lectures) / len(self.lectures) if self.lectures else None


class SistemaMonitoratge:
    def __init__(self):
        self.sensors = {}

    def afegir_sensor(self, sensor):
        if sensor.nom in self.sensors: raise ValueError("Sensor duplicat")
        self.sensors[sensor.nom] = sensor

    def registrar(self, nom, valor):
        if nom not in self.sensors: raise ValueError("Sensor desconegut")
        self.sensors[nom].registrar(valor)

    def resum(self):
        return [{"sensor": nom, "unitat": sensor.unitat, "valor": sensor.ultima_lectura()} for nom, sensor in self.sensors.items()]


def desar_lectures(ruta, lectures):
    with open(ruta, "w", newline="", encoding="utf-8") as fitxer:
        camps = ["sensor", "unitat", "valor"]
        escriptor = csv.DictWriter(fitxer, fieldnames=camps)
        escriptor.writeheader()
        escriptor.writerows(lectures)


def recuperar_lectures(ruta):
    with open(ruta, "r", newline="", encoding="utf-8") as fitxer:
        lector = csv.DictReader(fitxer)
        return [{"sensor": fila["sensor"], "unitat": fila["unitat"], "valor": float(fila["valor"])} for fila in lector]


def desar_configuracio(ruta, configuracio):
    with open(ruta, "w", encoding="utf-8") as fitxer:
        json.dump(configuracio, fitxer, ensure_ascii=False)


def llegir_configuracio(ruta):
    with open(ruta, "r", encoding="utf-8") as fitxer:
        return json.load(fitxer)


###
# EXERCICIS - Proves, depuració i integració
# Objectiu: justificar el comportament amb exemples normals, límits i errors.
# Cada activitat parteix dels components facilitats als blocs 10 i 12.
# Per importar-los, pots reutilitzar l'adaptador de la teoria.
###

# Exercici 1 - Bàsic - Comprovar una conversió
# Implementa volts_a_milivolts(tensio), que multiplica una tensió numèrica
# expressada en volts per 1000. Escriu tres assert amb missatges entenedors.
# Entrades i sortides esperades: 0 → 0, 1.2 → 1200.0, -0.5 → -500.0.
# El valor negatiu representa una tensió amb polaritat inversa.
# Executa el fitxer i imprimeix "Exercici 1 superat" si totes passen.
# TODO: funció i tres comprovacions.

def volts_a_milivolts(tensio):
    return tensio * 1000


assert volts_a_milivolts(0) == 0, "La conversió de 0 V ha de donar 0 mV"
assert volts_a_milivolts(1.2) == 1200.0, "La conversió de 1.2 V ha de donar 1200 mV"
assert volts_a_milivolts(-0.5) == -500.0, "La conversió de -0.5 V ha de donar -500 mV"

print("Exercici 1 superat")


# Exercici 2 - Bàsic - Comportament d'un sensor
# Crea TestSensor, derivada de unittest.TestCase, amb quatre mètodes test_.
# Utilitza el Sensor facilitat al bloc 12, sense modificar-ne el codi.
# 1. T1 acabat de crear: ultima_lectura() i mitjana() retornen None.
# 2. V1 amb 0.1 i 0.2: última lectura 0.2 i mitjana aproximada 0.15.
# 3. T1 i T2 són instàncies diferents: registrar 22.5 a T1 deixa T2 buit.
# 4. T1 conté 22.5: registrar "desconnectat" genera ValueError i conserva 22.5.
# Empra assertEqual, assertAlmostEqual, assertIsNone i assertRaises.
# Sortida esperada del runner per aquesta classe: 4 proves correctes, OK.
# TODO: classe de proves i execució amb unittest.

class TestSensor(unittest.TestCase):

    def test_sensor_buit(self):
        t1 = Sensor("T1", "°C")
        self.assertIsNone(t1.ultima_lectura())
        self.assertIsNone(t1.mitjana())

    def test_lectures(self):
        v1 = Sensor("V1", "V")
        v1.registrar(0.1)
        v1.registrar(0.2)
        self.assertEqual(v1.ultima_lectura(), 0.2)
        self.assertAlmostEqual(v1.mitjana(), 0.15)

    def test_sensors_independents(self):
        t1 = Sensor("T1", "°C")
        t2 = Sensor("T2", "°C")
        t1.registrar(22.5)
        self.assertEqual(t1.ultima_lectura(), 22.5)
        self.assertIsNone(t2.ultima_lectura())

    def test_lectura_invalida(self):
        t1 = Sensor("T1", "°C")
        t1.registrar(22.5)
        with self.assertRaises(ValueError):
            t1.registrar("desconnectat")
        self.assertEqual(t1.ultima_lectura(), 22.5)


# Exercici 3 - Intermedi - Persistència del resum
# Crea TestIntegracio amb sis proves, tres per CSV i tres per JSON.
# A la prova de dades completes crea un SistemaMonitoratge nou, afegeix T1
# (°C) i H1 (%), registra 22.5 a T1 i 48.0 a H1, i desa el resum temporalment.
# Recupera les dades amb les funcions facilitades al bloc 10 i compara-les.
# Ordre esperat: primer T1, després H1.
# Resultat esperat en tots dos formats:
# [{"sensor": "T1", "unitat": "°C", "valor": 22.5},
#  {"sensor": "H1", "unitat": "%", "valor": 48.0}]
# Afegeix lectures_disponibles(sistema), que exclou del resum els sensors
# sense lectures. Les files amb valor 0 s'han de conservar.
# Verifica també aquests dos casos en cadascun dels formats:
# - Sistema sense sensors: recuperes [].
# - T1 (°C) sense lectures i V1 (V) amb 0: recuperes només
#   [{"sensor": "V1", "unitat": "V", "valor": 0.0}].
# Usa TemporaryDirectory, Path i els components de la teoria.
# Sortida esperada per aquesta classe: 6 proves correctes, OK.
# TODO: el filtre i sis proves sense fitxers permanents al repositori.

def lectures_disponibles(sistema):
    return [element for element in sistema.resum() if element["valor"] is not None]


class TestIntegracio(unittest.TestCase):

    def crear_sistema_complet(self):
        sistema = SistemaMonitoratge()
        sistema.afegir_sensor(Sensor("T1", "°C"))
        sistema.afegir_sensor(Sensor("H1", "%"))
        sistema.registrar("T1", 22.5)
        sistema.registrar("H1", 48.0)
        return sistema

    def crear_sistema_amb_zero(self):
        sistema = SistemaMonitoratge()
        sistema.afegir_sensor(Sensor("T1", "°C"))
        sistema.afegir_sensor(Sensor("V1", "V"))
        sistema.registrar("V1", 0)
        return sistema

    def test_csv_complet(self):
        sistema = self.crear_sistema_complet()
        esperat = [{"sensor": "T1", "unitat": "°C", "valor": 22.5}, {"sensor": "H1", "unitat": "%", "valor": 48.0}]
        with TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "resum.csv"
            desar_lectures(ruta, lectures_disponibles(sistema))
            resultat = recuperar_lectures(ruta)
        self.assertEqual(resultat, esperat)

    def test_csv_buit(self):
        sistema = SistemaMonitoratge()
        with TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "resum.csv"
            desar_lectures(ruta, lectures_disponibles(sistema))
            resultat = recuperar_lectures(ruta)
        self.assertEqual(resultat, [])

    def test_csv_zero(self):
        sistema = self.crear_sistema_amb_zero()
        esperat = [{"sensor": "V1", "unitat": "V", "valor": 0.0}]
        with TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "resum.csv"
            desar_lectures(ruta, lectures_disponibles(sistema))
            resultat = recuperar_lectures(ruta)
        self.assertEqual(resultat, esperat)

    def test_json_complet(self):
        sistema = self.crear_sistema_complet()
        esperat = [{"sensor": "T1", "unitat": "°C", "valor": 22.5}, {"sensor": "H1", "unitat": "%", "valor": 48.0}]
        with TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "resum.json"
            desar_configuracio(ruta, lectures_disponibles(sistema))
            resultat = llegir_configuracio(ruta)
        self.assertEqual(resultat, esperat)

    def test_json_buit(self):
        sistema = SistemaMonitoratge()
        with TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "resum.json"
            desar_configuracio(ruta, lectures_disponibles(sistema))
            resultat = llegir_configuracio(ruta)
        self.assertEqual(resultat, [])

    def test_json_zero(self):
        sistema = self.crear_sistema_amb_zero()
        esperat = [{"sensor": "V1", "unitat": "V", "valor": 0.0}]
        with TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "resum.json"
            desar_configuracio(ruta, lectures_disponibles(sistema))
            resultat = llegir_configuracio(ruta)
        self.assertEqual(resultat, esperat)


# Exercici 4 - Repte opcional - Reproduir i corregir una errada
# Una funció de mitjana usa el divisor len(lectures) + 1 i retorna 0 per [].
# Reprodueix l'error per a [20, 24] abans de corregir-lo.
# Escriu mitjana_corregida(lectures) i quatre proves independents.
# Entrades i sortides esperades:
# [] → None, [0] → 0.0, [20, 24] → 22.0, [-2, 2] → 0.0.
# El domini d'entrada és una llista de nombres finits.
# Documenta en un comentari la causa de l'error del divisor i el cas buit.
# Sortida esperada per aquesta classe: 4 proves correctes, OK.
# TODO: reproducció, correcció i proves de regressió.

def mitjana_erronia(lectures):
    if len(lectures) == 0: return 0
    return sum(lectures) / (len(lectures) + 1)


def mitjana_corregida(lectures):
    # L'error era sumar 1 al divisor: cal dividir pel nombre real de lectures.
    # Si la llista és buida, no es pot calcular una mitjana i retornem None.
    if len(lectures) == 0: return None
    return sum(lectures) / len(lectures)


class TestMitjana(unittest.TestCase):

    def test_llista_buida(self):
        self.assertIsNone(mitjana_corregida([]))

    def test_zero(self):
        self.assertEqual(mitjana_corregida([0]), 0.0)

    def test_dos_valors(self):
        self.assertEqual(mitjana_corregida([20, 24]), 22.0)

    def test_valors_oposats(self):
        self.assertEqual(mitjana_corregida([-2, 2]), 0.0)


if __name__ == "__main__":
    print("Resultat de la mitjana errònia:", mitjana_erronia([20, 24]))
    unittest.main()
