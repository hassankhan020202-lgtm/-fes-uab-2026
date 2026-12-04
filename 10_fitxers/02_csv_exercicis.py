###
# EXERCICIS - CSV
# Utilitza csv, UTF-8, newline="" i una carpeta temporal per a les proves.
###


import csv
from pathlib import Path
from tempfile import TemporaryDirectory


# Exercici 1 - Bàsic - Taula de tensions
# Implementa desar_tensions(ruta, tensions) amb csv.writer.
# Escriu la capçalera ["sensor", "volts"] i les files rebudes.
# Amb les dades següents, csv.reader ha de recuperar
# [["sensor", "volts"], ["V1", "3.3"], ["V2", "5.0"]].
# Una llista buida ha de produir només la capçalera.


tensions = [("V1", 3.3), ("V2", 5.0)]

def desar_tensions(ruta,tensions):
    with open(ruta, "w", encoding="utf-8", newline="") as fitxer:
        escriptor = csv.writer(fitxer)  
        escriptor.writerow(["sensor", "volts"]) #capçalera
        escriptor.writerows(tensions)  #dades dels sensors.

# Exercici 2 - Bàsic - Selecció per llindar
# Implementa sensors_en_alerta(ruta, llindar) amb csv.DictReader.
# El CSV d'entrada té la capçalera sensor,valor,unitat i valors finits vàlids.
# Retorna els noms amb valor >= llindar, conservant l'ordre del fitxer.
# Amb les lectures següents i llindar 25.0 s'espera ["T2", "T3"].
# Amb només capçalera s'espera []. El valor igual al llindar s'inclou.

lectures = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T2", "valor": 25.0, "unitat": "°C"},
    {"sensor": "T3", "valor": 26.0, "unitat": "°C"},
]

def sensors_en_alerta(ruta, llindar):
    alertes=[]
    with open(ruta, "r", encoding="utf-8", newline="") as fitxer:
        lector = csv.DictReader(fitxer)

        for fila in lector:
            if float(fila["valor"]) >= llindar:
                alertes.append(fila["sensor"])

    return alertes



# Exercici 3 - Intermedi - Anada i tornada
# Implementa desar_lectures(ruta, lectures) i recuperar_lectures(ruta).
# Fes servir DictWriter/DictReader i la capçalera sensor,valor,unitat.
# Les entrades són diccionaris vàlids i els valors recuperats han de ser float.
# La llista següent s'ha de recuperar igual, incloent-hi la coma del nom.
# Una llista buida s'ha de recuperar com [], amb capçalera al fitxer.


lectures_amb_coma = [
    {"sensor": "Sala, nord", "valor": 19.5, "unitat": "°C"},
]


def desar_lectures(ruta, lectures):
    camps = ["sensor", "valor", "unitat"]
    with open(ruta, "w", encoding="utf-8", newline="") as fitxer:
        escriptor = csv.DictWriter(fitxer, fieldnames=camps)

        escriptor.writeheader()
        escriptor.writerows(lectures)

def recuperar_lectures(ruta):
    lectures = []

    with open(ruta, "r", encoding="utf-8", newline="") as fitxer:
        lector = csv.DictReader(fitxer)

        for fila in lector:
            fila["valor"] = float(fila["valor"])
            lectures.append(fila)

    return lectures

# Exercici 4 - Repte opcional - Capçalera incorrecta
# Implementa llegir_amb_capcalera_validada(ruta).
# Exigeix exactament sensor,valor,unitat en aquest ordre.
# Si falta la capçalera o és diferent, genera ValueError.
# Amb capçalera correcta, retorna una llista de diccionaris amb valor float.
# Per simplificar, les files posteriors a la capçalera són completes i vàlides.
# Entrada "nom,valor\nT1,20\n" genera ValueError.
# Entrada "sensor,valor,unitat\n" retorna []. Fitxer buit genera ValueError.

capcalera_incorrecta = "nom,valor\nT1,20\n"


def llegir_amb_capcalera_validada(ruta):
    with open(ruta, "r", encoding="utf-8", newline="") as fitxer:
        lector = csv.DictReader(fitxer)

        if lector.fieldnames != ["sensor", "valor", "unitat"]:
            raise ValueError("capçalera incorrecta")

        lectures = []
        for fila in lector:
            # Converteix el valor a float.
            fila["valor"] = float(fila["valor"])
            lectures.append(fila)

    return lectures



# Tots els fitxers es creen dins d'una carpeta temporal.


with TemporaryDirectory() as carpeta:
    carpeta = Path(carpeta)

    # Exercici 1
    ruta_tensions = carpeta / "tensions.csv"
    desar_tensions(ruta_tensions, tensions)
    with open(ruta_tensions, "r", encoding="utf-8", newline="") as fitxer:
        assert list(csv.reader(fitxer)) == [["sensor", "volts"], ["V1", "3.3"], ["V2", "5.0"]]


    desar_tensions(ruta_tensions, [])
    with open(ruta_tensions, "r", encoding="utf-8", newline="") as fitxer:
        assert list(csv.reader(fitxer)) == [["sensor", "volts"]]

    # Exercici 2
    ruta_lectures = carpeta / "lectures.csv"
    desar_lectures(ruta_lectures, lectures)
    assert sensors_en_alerta(ruta_lectures, 25.0) == ["T2", "T3"]

    ruta_capcalera = carpeta / "capcalera.csv"
    with open(ruta_capcalera, "w", encoding="utf-8", newline="") as fitxer:
        csv.writer(fitxer).writerow(["sensor", "valor", "unitat"])
    assert sensors_en_alerta(ruta_capcalera, 25.0) == []

    # Exercici 3
    ruta_coma = carpeta / "lectures_coma.csv"
    desar_lectures(ruta_coma, lectures_amb_coma)
    assert recuperar_lectures(ruta_coma) == [{"sensor": "Sala, nord", "valor": 19.5, "unitat": "°C"}]

    desar_lectures(ruta_coma, [])
    assert recuperar_lectures(ruta_coma) == []

    # Exercici 4
    ruta_incorrecta = carpeta / "incorrecta.csv"
    ruta_incorrecta.write_text(capcalera_incorrecta, encoding="utf-8")
    try:
        llegir_amb_capcalera_validada(ruta_incorrecta)
    except ValueError:
        pass
    else:
        raise AssertionError("hauria de generar ValueError")

    ruta_correcta = carpeta / "correcta.csv"
    ruta_correcta.write_text("sensor,valor,unitat\n", encoding="utf-8")
    assert llegir_amb_capcalera_validada(ruta_correcta) == []

    ruta_buida = carpeta / "buida.csv"
    ruta_buida.write_text("", encoding="utf-8")
    try:
        llegir_amb_capcalera_validada(ruta_buida)
    except ValueError:
        pass
    else:
        raise AssertionError("hauria de generar ValueError")
