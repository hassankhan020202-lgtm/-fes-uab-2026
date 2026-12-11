###
# EXERCICIS - JSON
# Fes servir json i fitxers temporals amb codificació UTF-8.
###


import json
from pathlib import Path
from tempfile import TemporaryDirectory


# Exercici 1 - Bàsic - Configuració d'un dispositiu
# Implementa desar_configuracio(ruta, configuracio) i llegir_configuracio(ruta)
# amb json.dump i json.load. Fes servir ensure_ascii=False per als accents.
# El diccionari següent s'ha de recuperar igual, incloent-hi True com a bool.
# Cas límit, {} es recupera com {}.
configuracio = {"dispositiu": "Estació UAB", "actiu": True, "periode_s": 5}

def desar_configuracio(ruta, configuracio):
    # guarda el diccionari en JSON.
    with open(ruta, "w", encoding="utf-8") as fitxer:
        json.dump(configuracio, fitxer, ensure_ascii=False)


def llegir_configuracio(ruta):
    # recupera les dades del fitxer JSON.
    with open(ruta, "r", encoding="utf-8") as fitxer:
        return json.load(fitxer)


# Exercici 2 - Bàsic - Mitjana d'un històric
# Implementa mitjana_historic(ruta). El JSON conté una llista de diccionaris
# vàlids amb sensor, valor i unitat, tots de temperatura i amb valors finits.
# Retorna la mitjana dels camps valor. Amb aquestes lectures s'espera 21.0.
# Amb [] s'espera None. Prepara el fitxer amb json.dump abans de llegir-lo.
historic = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T1", "valor": 22.0, "unitat": "°C"},
]

def mitjana_historic(ruta):
    # llegeix les lectures del fitxer JSON.
    with open(ruta, "r", encoding="utf-8") as fitxer:
        lectures = json.load(fitxer)

    # si la llista esta buida, retorna None.
    if not lectures:
        return None


    # calcula la mitjana
    suma = sum(lectura["valor"] for lectura in lectures)
    return suma / len(lectures)


# Exercici 3 - Intermedi - Detectar JSON malmès
# Implementa carregar_o_informar(ruta). Retorna les dades si json.load té èxit.
# Si el fitxer falta, imprimeix "Fitxer absent" i retorna None.
# Si el JSON és invàlid, imprimeix "JSON invàlid" i retorna None.
# Casos de prova, fitxer absent, text '{"actiu":' i text '{"actiu": true}'.
# L'últim cas retorna {"actiu": True}. Un JSON null retorna None sense avís.
text_incomplet = '{"actiu":'

def carregar_o_informar(ruta):
    try:
        with open(ruta, "r", encoding="utf-8") as fitxer:
            return json.load(fitxer)

    except FileNotFoundError:
        print("Fitxer absent")
        return None

    except json.JSONDecodeError:
        print("JSON invàlid")
        return None



# Exercici 4 - Repte opcional - Històric de sensors
# Implementa afegir_lectura(ruta, lectura). Si el fitxer falta, parteix de [].
# Si existeix, recupera la llista, afegeix-hi la lectura i desa-la de nou.
# Precondició, fitxer existent amb una llista JSON vàlida i lectures vàlides.
# Després de dues crides, el fitxer ha de contenir aquestes dues lectures
# en el mateix ordre. La tercera crida amb la primera lectura ha d'afegir-la
# de nou. Conserva l'històric anterior. json.JSONDecodeError s'ha de propagar.
# Aquest exercici s'executa en un únic procés i sense escriptors simultanis.
lectures_noves = [
    {"sensor": "H1", "valor": 45.0, "unitat": "%"},
    {"sensor": "H1", "valor": 46.0, "unitat": "%"},
]


def afegir_lectura(ruta, lectura):
    try:
        with open(ruta, "r", encoding="utf-8") as fitxer:
            lectures = json.load(fitxer)

    # si el fitxer no existeix, comença amb una llista buida.
    except FileNotFoundError:
        lectures = []

    lectures.append(lectura)

    with open(ruta, "w", encoding="utf-8") as fitxer:
        json.dump(lectures, fitxer, ensure_ascii=False)



# Tots els fitxers es creen dins d'una carpeta temporal.

with TemporaryDirectory() as carpeta:
    carpeta = Path(carpeta)

    # Exercici 1
    ruta_configuracio = carpeta / "configuracio.json"
    desar_configuracio(ruta_configuracio, configuracio)
    assert llegir_configuracio(ruta_configuracio) == configuracio
    desar_configuracio(ruta_configuracio, {})
    assert llegir_configuracio(ruta_configuracio) == {}

    # Exercici 2
    ruta_historic = carpeta / "historic.json"
    with open(ruta_historic, "w", encoding="utf-8") as fitxer:
        json.dump(historic, fitxer, ensure_ascii=False)
    assert mitjana_historic(ruta_historic) == 21.0

    with open(ruta_historic, "w", encoding="utf-8") as fitxer:
        json.dump([], fitxer)
    assert mitjana_historic(ruta_historic) is None

    # Exercici 3
    ruta_absent = carpeta / "absent.json"
    assert carregar_o_informar(ruta_absent) is None

    ruta_incompleta = carpeta / "incomplet.json"
    ruta_incompleta.write_text(text_incomplet, encoding="utf-8")
    assert carregar_o_informar(ruta_incompleta) is None

    ruta_correcta = carpeta / "correcte.json"
    ruta_correcta.write_text('{"actiu": true}', encoding="utf-8")
    assert carregar_o_informar(ruta_correcta) == {"actiu": True}

    ruta_null = carpeta / "null.json"
    ruta_null.write_text("null", encoding="utf-8")
    assert carregar_o_informar(ruta_null) is None

    # Exercici 4
    ruta_lectures = carpeta / "lectures.json"
    afegir_lectura(ruta_lectures, lectures_noves[0])
    afegir_lectura(ruta_lectures, lectures_noves[1])
    assert llegir_configuracio(ruta_lectures) == lectures_noves

    afegir_lectura(ruta_lectures, lectures_noves[0])
    assert llegir_configuracio(ruta_lectures) == [lectures_noves[0], lectures_noves[1], lectures_noves[0]]
