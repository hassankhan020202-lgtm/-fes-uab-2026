###
# EXERCICIS - Fitxers TXT
# Treballa amb rutes rebudes per paràmetre i encoding="utf-8".
# Fes les proves dins de TemporaryDirectory per conservar les dades existents.
###


from pathlib import Path
from tempfile import TemporaryDirectory



# Exercici 1 - Bàsic - Desar un missatge
# Implementa desar_missatge(ruta, missatge) i llegir_missatge(ruta).
# Escriu tot el missatge amb mode w i recupera'l amb read().
# Entrada de prova, "Sensor de tensió actiu\n".
# llegir_missatge ha de retornar el mateix text amb el salt final.
# Cas límit, el missatge "" es recupera com "".




missatge_inicial = "Sensor de tensió actiu\n"


def desar_missatge(ruta,missatge):
    with open(ruta, "w", encoding="utf-8") as fitxer:  #escriu missatge
        fitxer.write(missatge)

def llegir_missatge(ruta):
    with open(ruta,"r", encoding="utf-8") as fitxer:  #retorna el contingut
        return fitxer.read()

# Exercici 2 - Bàsic - Comptar lectures
# Implementa comptar_lectures(ruta). Compta les línies que no queden buides
# després d'aplicar strip(), sense convertir-les a nombres.
# Contingut inicial, "20.0\n\n21.5\n   \n". Resultat esperat, 2.
# Un fitxer buit ha de donar 0. Si falta, propaga FileNotFoundError.



contingut_registre = "20.0\n\n21.5\n   \n"

def comptar_lectures(ruta):
    comptador=0
    with open(ruta, "r", encoding="utf-8") as fitxer:
        for linia in fitxer:
            if linia.strip():
                comptador +=1
    return comptador



# Exercici 3 - Intermedi - Recuperar valors vàlids
# Implementa llegir_valides(ruta). Converteix cada línia no buida amb float.
# Si una línia genera ValueError, ignora-la i continua amb la següent.
# El contracte d'aquest exercici només inclou decimals finits o text invàlid.
# Entrada, "20.0\nerror\n\n22.0\n". Sortida, [20.0, 22.0].
# Cas límit, totes les línies invàlides o buides han de retornar [].

contingut_amb_error = "20.0\nerror\n\n22.0\n"

def llegir_valides(ruta):
    valides=[]
    with open(ruta, "r", encoding="utf-8") as fitxer:
        for linia in fitxer:
            if not linia.strip():
                continue
            try:
                valor=float(linia)
            except ValueError:
                continue
            else:
                valides.append(valor)
    return valides




# Exercici 4 - Repte opcional - Registre acumulatiu
# Implementa afegir_esdeveniment(ruta, missatge) amb mode a.
# Cada crida afegeix el missatge i un salt de línia.
# Precondició, el missatge rebut no conté salts de línia.
# Amb un fitxer inicialment absent i les crides amb "Inici" i "Aturada",
# la lectura completa ha de donar "Inici\nAturada\n".
# Repetir "Inici" ha d'afegir una tercera línia, conservant les dues anteriors.

esdeveniments = ["Inici", "Aturada"]

def afegir_esdeveniment(ruta, missatge):
    with open(ruta, "a", encoding="utf-8") as fitxer:
        fitxer.write(missatge + "\n")

# Exercici 5 - Intermedi - Filtrar temperatures
# Implementa filtrar_temperatures(ruta_origen, ruta_desti, llindar).
# Llegeix les temperatures de ruta_origen i desa a ruta_desti només les que
# siguin iguals o superiors al llindar, una per línia i amb un decimal.
# Entrada, "18.5\n25.7\n27.3\n20.5\n" i llindar 25.0.
# La lectura del fitxer de destí ha de donar [25.7, 27.3].
# Si cap temperatura supera el llindar, el fitxer de destí ha d'existir buit.

temperatures_per_filtrar = "18.5\n25.7\n27.3\n20.5\n"
llindar_temperatures = 25.0

def filtrar_temperatures(ruta_origen, ruta_desti, llindar):
    with open(ruta_origen, "r", encoding="utf-8") as origen:
        with open(ruta_desti, "w", encoding="utf-8") as desti:
            for linia in origen:
                temperatura = float(linia)

                if temperatura >= llindar:
                    desti.write(f"{temperatura:.1f}\n")


# Exercici 6 - Intermedi - Crear un resum d'un fitxer
# Implementa crear_resum(ruta_origen, ruta_resum).
# Llegeix temperatures i escriu un resum amb aquest format exacte:
# "Nombre de lectures: 4\nMínima: 18.5 °C\nMàxima: 27.3 °C\nMitjana: 23.0 °C\n"
# Entrada, "18.5\n25.7\n27.3\n20.5\n". Arrodoneix la mitjana a un decimal.
# El fitxer buit ha de produir només:
# "Nombre de lectures: 0\nNo hi ha dades per resumir.\n"

def crear_resum(ruta_origen, ruta_resum):
    with open(ruta_origen, "r", encoding="utf-8") as fitxer:
        temperatures = [float(linia) for linia in fitxer if linia.strip()]

    with open(ruta_resum, "w", encoding="utf-8") as resum:
        if not temperatures:
            resum.write("Nombre de lectures: 0\n")
            resum.write("No hi ha dades per resumir.\n")
        else:   #calcula nombre, minim, maxim i mitjana
            nombre= len(temperatures)
            minima= min(temperatures)
            maxima = max(temperatures)
            mitjana = sum(temperatures) / nombre

            #escriu resum amb format demanat
            resum.write(f"Nombre de lectures: {nombre}\n")
            resum.write(f"Mínima: {minima:.1f} °C\n")
            resum.write(f"Màxima: {maxima:.1f} °C\n")
            resum.write(f"Mitjana: {mitjana:.1f} °C\n")



#proves dels exercicis

with TemporaryDirectory() as carpeta:
    carpeta = Path(carpeta)

    # Exercici 1
    ruta_missatge = carpeta / "missatge.txt"
    desar_missatge(ruta_missatge, missatge_inicial)
    assert llegir_missatge(ruta_missatge) == missatge_inicial
    desar_missatge(ruta_missatge, "")
    assert llegir_missatge(ruta_missatge) == ""

    # Exercici 2
    ruta_registre = carpeta / "registre.txt"
    ruta_registre.write_text(contingut_registre, encoding="utf-8")
    assert comptar_lectures(ruta_registre) == 2
    ruta_buit = carpeta / "buit.txt"
    ruta_buit.write_text("", encoding="utf-8")
    assert comptar_lectures(ruta_buit) == 0

    # Exercici 3
    ruta_errors = carpeta / "errors.txt"
    ruta_errors.write_text(contingut_amb_error, encoding="utf-8")
    assert llegir_valides(ruta_errors) == [20.0, 22.0]
    ruta_invalides = carpeta / "invalides.txt"
    ruta_invalides.write_text("error\n\nabc\n", encoding="utf-8")
    assert llegir_valides(ruta_invalides) == []

    # Exercici 4
    ruta_esdeveniments = carpeta / "esdeveniments.txt"
    for esdeveniment in esdeveniments:
        afegir_esdeveniment(ruta_esdeveniments, esdeveniment)
    assert llegir_missatge(ruta_esdeveniments) == "Inici\nAturada\n"
    afegir_esdeveniment(ruta_esdeveniments, "Inici")
    assert llegir_missatge(ruta_esdeveniments) == "Inici\nAturada\nInici\n"

    # Exercici 5
    ruta_temperatures = carpeta / "temperatures.txt"
    ruta_filtrades = carpeta / "filtrades.txt"
    ruta_temperatures.write_text(temperatures_per_filtrar, encoding="utf-8")
    filtrar_temperatures(ruta_temperatures, ruta_filtrades, llindar_temperatures)
    assert llegir_valides(ruta_filtrades) == [25.7, 27.3]
    filtrar_temperatures(ruta_temperatures, ruta_filtrades, 30.0)
    assert llegir_missatge(ruta_filtrades) == ""

    # Exercici 6
    ruta_resum = carpeta / "resum.txt"
    crear_resum(ruta_temperatures, ruta_resum)
    resultat_esperat = "Nombre de lectures: 4\nMínima: 18.5 °C\nMàxima: 27.3 °C\nMitjana: 23.0 °C\n"
    assert llegir_missatge(ruta_resum) == resultat_esperat
    crear_resum(ruta_buit, ruta_resum)
    assert llegir_missatge(ruta_resum) == "Nombre de lectures: 0\nNo hi ha dades per resumir.\n"

