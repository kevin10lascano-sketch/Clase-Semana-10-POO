import json
from pathlib import Path

from modelos.libro import Libro


class ArchivoServicio:
    def __init__(self, ruta_libros: str = "datos/libros.json") -> None:
        self._ruta_libros = Path(ruta_libros)

    def cargar_libros(self) -> list[Libro]:
        try:
            with open(self._ruta_libros, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            print("El archivo de libros no tiene un formato JSON valido.")
            return []
        except PermissionError:
            print("No hay permisos suficientes para leer el archivo de libros.")
            return []

        if not isinstance(datos, list):
            print("El archivo de libros debe contener una lista de registros.")
            return []

        libros: list[Libro] = []
        for item in datos:
            if not isinstance(item, dict):
                print("Se encontro un registro de libro con formato invalido y fue omitido.")
                continue

            try:
                libro = Libro(
                    item["codigo"],
                    item["titulo"],
                    item["autor"],
                    item["categoria"],
                )
                libros.append(libro)
            except KeyError:
                print("Se encontro un registro de libro incompleto y fue omitido.")
            except ValueError as error:
                print(f"Se encontro un libro con datos invalidos: {error}")

        return libros

    def guardar_libros(self, libros: list[Libro]) -> bool:
        datos = []
        for libro in libros:
            datos.append(libro.convertir_a_diccionario())

        try:
            self._ruta_libros.parent.mkdir(parents=True, exist_ok=True)
            with open(self._ruta_libros, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, indent=4, ensure_ascii=False)
            return True
        except PermissionError:
            print("No hay permisos suficientes para guardar el archivo de libros.")
            return False
