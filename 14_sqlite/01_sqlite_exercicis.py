
###
# SOLUCIONS - SQLite
# Tot el bloc és ampliació opcional.
###

import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory


# Exercici 1 - Bàsic - Crear i omplir l'històric

def crear_historic(ruta):
    with closing(sqlite3.connect(ruta)) as connexio:
        connexio.execute("""
            CREATE TABLE IF NOT EXISTS lectures (
                id INTEGER PRIMARY KEY,
                sensor TEXT NOT NULL,
                valor REAL NOT NULL,
                unitat TEXT NOT NULL
            )
        """)
        connexio.commit()


def afegir_lectura(ruta, sensor, valor, unitat):
    with closing(sqlite3.connect(ruta)) as connexio:
        cursor = connexio.execute("INSERT INTO lectures (sensor, valor, unitat) VALUES (?, ?, ?)", (sensor, valor, unitat))
        connexio.commit()
        return cursor.lastrowid


# Exercici 2 - Bàsic - Consultar un sensor

def lectures_sensor(ruta, nom):
    with closing(sqlite3.connect(ruta)) as connexio:
        cursor = connexio.execute("SELECT valor, unitat FROM lectures WHERE sensor = ? ORDER BY id", (nom,))
        return cursor.fetchall()


# Exercici 3 - Intermedi - Corregir i eliminar lectures

def actualitzar_valor(ruta, identificador, valor):
    with closing(sqlite3.connect(ruta)) as connexio:
        cursor = connexio.execute("UPDATE lectures SET valor = ? WHERE id = ?", (valor, identificador))
        connexio.commit()
        return cursor.rowcount


def eliminar_lectura(ruta, identificador):
    with closing(sqlite3.connect(ruta)) as connexio:
        cursor = connexio.execute("DELETE FROM lectures WHERE id = ?", (identificador,))
        connexio.commit()
        return cursor.rowcount


def consultar_tot(ruta):
    with closing(sqlite3.connect(ruta)) as connexio:
        cursor = connexio.execute("SELECT id, sensor, valor, unitat FROM lectures ORDER BY id")
        return cursor.fetchall()


# Exercici 4 - Repte opcional - Un lot indivisible

def afegir_lot(ruta, lectures):
    with closing(sqlite3.connect(ruta)) as connexio:
        try:
            for sensor, valor, unitat in lectures:
                connexio.execute("INSERT INTO lectures (sensor, valor, unitat) VALUES (?, ?, ?)", (sensor, valor, unitat))
            connexio.commit()
        except sqlite3.Error:
            connexio.rollback()
            raise


def main():
    with TemporaryDirectory() as carpeta:

        # Exercici 1
        ruta = Path(carpeta) / "historic.sqlite"
        crear_historic(ruta)
        print("Taula buida:", consultar_tot(ruta))

        print("Primera inserció:", afegir_lectura(ruta, "Sensor d'entrada", 3.3, "V"))
        print("Segona inserció:", afegir_lectura(ruta, "T1", 21.5, "°C"))

        crear_historic(ruta)
        print("Després de crear la taula una altra vegada:", consultar_tot(ruta))

        # Exercici 2
        afegir_lectura(ruta, "Sensor d'entrada", 3.4, "V")
        print("Lectures del sensor:", lectures_sensor(ruta, "Sensor d'entrada"))
        print("Sensor desconegut:", lectures_sensor(ruta, "desconegut"))

        ruta_buida = Path(carpeta) / "buida.sqlite"
        crear_historic(ruta_buida)
        print("Consulta en una taula buida:", lectures_sensor(ruta_buida, "Sensor d'entrada"))

        # Exercici 3
        ruta_correccio = Path(carpeta) / "correccio.sqlite"
        crear_historic(ruta_correccio)
        afegir_lectura(ruta_correccio, "Sensor d'entrada", 3.3, "V")
        afegir_lectura(ruta_correccio, "T1", 21.5, "°C")

        print("Files actualitzades:", actualitzar_valor(ruta_correccio, 1, 3.5))
        print("Files eliminades:", eliminar_lectura(ruta_correccio, 2))
        print("Actualitzar ID inexistent:", actualitzar_valor(ruta_correccio, 999, 4.0))
        print("Eliminar ID inexistent:", eliminar_lectura(ruta_correccio, 999))
        print("Resultat final:", consultar_tot(ruta_correccio))

        # Exercici 4
        ruta_lots = Path(carpeta) / "lots.sqlite"
        crear_historic(ruta_lots)
        afegir_lot(ruta_lots, [("Sensor d'entrada", 3.3, "V"), ("T1", 21.5, "°C")])

        abans = consultar_tot(ruta_lots)
        afegir_lot(ruta_lots, [("H1", 45.0, "%"), ("H1", 46.0, "%")])
        print("Després del lot vàlid:", consultar_tot(ruta_lots))

        abans = consultar_tot(ruta_lots)
        afegir_lot(ruta_lots, [])
        print("Després del lot buit:", consultar_tot(ruta_lots))

        abans = consultar_tot(ruta_lots)
        try:
            afegir_lot(ruta_lots, [("H2", 50.0, "%"), (None, 51.0, "%")])
        except sqlite3.IntegrityError:
            print("Lot rebutjat per error")


        print("Les dades s'han conservat:", consultar_tot(ruta_lots) == abans)

        # Comprovació del lot invàlid sobre una base buida
        ruta_buit_lot = Path(carpeta) / "lot_buit.sqlite"
        crear_historic(ruta_buit_lot)

        try:
            afegir_lot(ruta_buit_lot, [("H2", 50.0, "%"), (None, 51.0, "%")])
        except sqlite3.IntegrityError:
            print("Lot rebutjat en la base buida")

        print("La base continua buida:", consultar_tot(ruta_buit_lot) == [])


if __name__ == "__main__":
    main()
